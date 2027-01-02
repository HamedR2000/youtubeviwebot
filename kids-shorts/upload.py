"""Upload an approved daily batch to YouTube.

Usage: python3 upload.py <batch_dir> [--skip id1,id2] [--privacy public|unlisted|private] [--publish-at 17:00] [--dry-run]
--publish-at HH:MM (Europe/Berlin): public videos are uploaded as scheduled and go public at that time on the batch date
(immediately if that time has passed). English captions (<video>.srt) are added when the token allows it.
Reads <batch_dir>/batch.json (written by daily.js) and uploads each video as Made-for-Kids, Education.

Credentials (env): YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN  (create once with get_token.py)
"""
import argparse
import datetime as dt
import json
import os
import sys
from zoneinfo import ZoneInfo

p = argparse.ArgumentParser()
p.add_argument('batch_dir')
p.add_argument('--skip', default='')
p.add_argument('--privacy', default='public', choices=['public', 'unlisted', 'private'])
p.add_argument('--publish-at', default='', help='HH:MM Europe/Berlin on the batch date, or "YYYY-MM-DD HH:MM" for another day')
p.add_argument('--dry-run', action='store_true')
p.add_argument('--only-playlists', action='store_true', help='just file already-uploaded videos into playlists')
p.add_argument('--only-thumbnails', action='store_true', help='just set custom thumbnails on already-uploaded videos')
p.add_argument('--only-sub-links', action='store_true', help='just add the one-click subscribe link to already-uploaded videos')
p.add_argument('--only-hashtags', action='store_true', help='just raise the hashtags of already-uploaded videos to 15')
p.add_argument('--thumb-dir', default='', help='extra folder with <batch id>.jpg thumbnails (backfill)')
args = p.parse_args()

batch = json.load(open(os.path.join(args.batch_dir, 'batch.json')))
skip = {s.strip() for s in args.skip.split(',') if s.strip()}
# videos already uploaded by an earlier (partial) publish run are never uploaded twice
up_file = os.path.join(args.batch_dir, 'uploaded.json')
done = json.load(open(up_file)) if os.path.exists(up_file) else []
skip |= {d['id'] for d in done}
# long episodes first: if YouTube's daily upload limit is hit, the most valuable video is already up
videos = sorted((v for v in batch['videos'] if v['id'] not in skip), key=lambda v: not v.get('long'))
# metadata fixes for a rendered batch (a Release cannot always be edited): meta_overrides.json {"<date>/<id>": {"title": ...}}
ov_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'meta_overrides.json')
overrides = json.load(open(ov_file)) if os.path.exists(ov_file) else {}
for v in videos:
    v.update(overrides.get(f"{batch['date']}/{v['id']}", {}))
if args.only_playlists or args.only_thumbnails or args.only_sub_links or args.only_hashtags:
    videos = []
# scheduled release: upload as private with publishAt (YouTube flips it to public at that time)
def berlin_today(hhmm):
    """UTC publishAt for HH:MM Berlin on the batch's own date (a batch made the evening before is
    scheduled for its day), or None if that is less than 15 minutes away."""
    # "YYYY-MM-DD HH:MM" schedules a batch for another day (e.g. a batch moved to the next morning)
    day_s, _, hhmm = hhmm.strip().rpartition(' ')
    hh, mm = map(int, hhmm.split(':'))
    day = (dt.date.fromisoformat(day_s) if day_s else dt.date.fromisoformat(batch['date'][:10]) if batch.get('date')
           else dt.datetime.now(ZoneInfo('Europe/Berlin')).date())
    when = dt.datetime(day.year, day.month, day.day, hh, mm, tzinfo=ZoneInfo('Europe/Berlin'))
    if when - dt.datetime.now(dt.timezone.utc) > dt.timedelta(minutes=15):
        return when.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    return None


publish_at = None
if args.publish_at and args.privacy == 'public':
    publish_at = berlin_today(args.publish_at)
    if publish_at:
        print(f'scheduled: videos go public at {args.publish_at} Berlin ({publish_at})')
print(f"{batch['date']}: uploading {len(videos)} video(s), skipping {sorted(skip) or 'none'}")

if args.dry_run:
    for v in videos:
        print('  would upload', v['file'], '-', v['title'])
    sys.exit(0)

from google.oauth2.credentials import Credentials  # noqa: E402
from googleapiclient.discovery import build  # noqa: E402
from googleapiclient.errors import HttpError, ResumableUploadError  # noqa: E402
from googleapiclient.http import MediaFileUpload  # noqa: E402

creds = Credentials(
    token=None,
    refresh_token=os.environ['YT_REFRESH_TOKEN'],
    client_id=os.environ['YT_CLIENT_ID'],
    client_secret=os.environ['YT_CLIENT_SECRET'],
    token_uri='https://oauth2.googleapis.com/token',
)
yt = build('youtube', 'v3', credentials=creds, cache_discovery=False)

# one-click subscribe link (opens the "Subscribe to Doodle Pals?" confirm box) at the top of every description
SUB_TAG = 'sub_confirmation=1'
try:
    _ch = yt.channels().list(part='id', mine=True).execute()['items'][0]['id']
    SUB_LINE = f'🔔 Grown-ups: subscribe for a new Doodle Pals video every day 👉 https://www.youtube.com/channel/{_ch}?{SUB_TAG}'
except Exception as e:  # never block an upload over the link
    print(f'  (subscribe link skipped: {e})')
    SUB_LINE = ''


def with_sub_link(desc):
    if not SUB_LINE or SUB_TAG in desc:
        return desc
    return f'{SUB_LINE}\n\n{desc}'[:5000]


def add_sub_link(entry):
    """Put the subscribe link on a video that was uploaded before the link existed."""
    try:
        items = yt.videos().list(part='snippet', id=entry['youtube_id']).execute().get('items', [])
        if not items:
            return
        sn = items[0]['snippet']
        new = with_sub_link(sn.get('description', ''))
        if new == sn.get('description', ''):
            return
        body = {'id': entry['youtube_id'], 'snippet': {k: sn[k] for k in
                ('title', 'description', 'tags', 'categoryId', 'defaultLanguage', 'defaultAudioLanguage') if k in sn}}
        body['snippet']['description'] = new
        yt.videos().update(part='snippet', body=body).execute()
        print(f"  subscribe link added: {entry['id']}")
    except HttpError as e:
        print(f"  (subscribe link error for {entry['id']}: {e})")



def raise_hashtags(entry):
    """Bring an already-published video's hashtag line up to 15 (hashtags.py). Exits 3 when the quota is used up."""
    from hashtags import new_description
    try:
        items = yt.videos().list(part='snippet', id=entry['youtube_id']).execute().get('items', [])
        if not items:
            return
        sn = items[0]['snippet']
        new = new_description(entry['id'], sn.get('description', ''))
        if new == sn.get('description', ''):
            return
        body = {'id': entry['youtube_id'], 'snippet': {k: sn[k] for k in
                ('title', 'description', 'tags', 'categoryId', 'defaultLanguage', 'defaultAudioLanguage') if k in sn}}
        body['snippet']['description'] = new
        yt.videos().update(part='snippet', body=body).execute()
        print(f"  hashtags: {entry['id']} -> {new.splitlines()[-1]}")
    except HttpError as e:
        if 'quota' in str(e).lower():
            print('  YouTube quota used up for today: run mode=hashtags again tomorrow (done videos are skipped).')
            sys.exit(3)
        print(f"  (hashtag error for {entry['id']}: {e})")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playlists import Playlists  # noqa: E402
pl = Playlists(yt)
pl_ok = True


def file_in_playlists(batch_id, youtube_id):
    global pl_ok
    if not pl_ok:
        return
    try:
        added = pl.file(batch_id, youtube_id)
        if added:
            print(f'    + playlists: {", ".join(added)}')
    except HttpError as e:
        if e.resp.status in (401, 403):
            pl_ok = False
            print('  (playlists skipped: the YouTube token has no playlist permission yet; re-run get_token.py)')
        else:
            print(f'  (playlist error for {batch_id}: {e})')

cap_ok = True


def add_captions(entry):
    """Upload the English .srt for one uploaded video (once). Needs the youtube.force-ssl scope."""
    global cap_ok
    v = next((x for x in batch['videos'] if x['id'] == entry['id']), None)
    srt = v and v.get('captions') and os.path.join(args.batch_dir, v['captions'])
    if not cap_ok or entry.get('captions') or not srt or not os.path.exists(srt):
        return
    try:
        yt.captions().insert(part='snippet', body={'snippet': {'videoId': entry['youtube_id'], 'language': 'en', 'name': 'English', 'isDraft': False}},
                             media_body=MediaFileUpload(srt, mimetype='application/octet-stream')).execute()
        entry['captions'] = True
        print(f"    + English captions")
    except HttpError as e:
        if e.resp.status in (401, 403):
            cap_ok = False
            print(f'  (captions skipped: {"quota used up for today" if "quota" in str(e) else "token has no caption permission yet; re-run get_token.py"})')
        else:
            print(f"  (caption error for {entry['id']}: {e})")


thumb_ok = True
THUMB_VERSION = 2  # 2: topic thumbnails (the episode's own drawings); videos with an older one get the new one


def set_thumbnail(entry):
    """Custom thumbnail for one uploaded video (needs a phone-verified channel)."""
    global thumb_ok
    v = next((x for x in batch['videos'] if x['id'] == entry['id']), {})
    cands = [os.path.join(args.thumb_dir, entry['id'] + '.jpg')] if args.thumb_dir else []  # freshly rendered first
    if v.get('thumbnail'):
        cands.append(os.path.join(args.batch_dir, v['thumbnail']))
    jpg = next((c for c in cands if os.path.exists(c)), None)
    if not thumb_ok or entry.get('thumbnail') == THUMB_VERSION or not jpg:
        return
    try:
        yt.thumbnails().set(videoId=entry['youtube_id'], media_body=MediaFileUpload(jpg, mimetype='image/jpeg')).execute()
        entry['thumbnail'] = THUMB_VERSION
        print(f"    + thumbnail for {entry['id']}")
    except HttpError as e:
        if e.resp.status in (401, 403, 429):  # 429: too many thumbnails lately; the rest go on the next run
            thumb_ok = False
            print(f'  (thumbnails skipped: {e})')
        else:
            print(f"  (thumbnail error for {entry['id']}: {e})")


results = list(done)
pending = []
SCHEDULED = {v['id'] for v in batch['videos'] if v.get('schedule')}  # e.g. the bedtime video: its own evening time
for n, v in enumerate(videos):
    pub = berlin_today(v['schedule']) if v.get('schedule') and args.privacy == 'public' else publish_at
    if pub and pub != publish_at:
        print(f"  {v['id']}: goes public at {v['schedule']} Berlin ({pub})")
    # a Short cut from a long video links to it (the long one is uploaded first, see the sort above)
    full = next((r['url'] for r in results if r['id'] == v.get('fullOf')), None)
    desc = with_sub_link(v['description'].replace('{{FULL_URL}}', full or 'on the Doodle Pals channel'))
    body = {
        'snippet': {
            'title': v['title'][:100],
            'description': desc,
            'tags': v['tags'],
            'categoryId': v.get('categoryId', '27'),
            'defaultLanguage': 'en',
            'defaultAudioLanguage': 'en',
        },
        'status': {
            'privacyStatus': 'private' if pub else args.privacy,
            **({'publishAt': pub} if pub else {}),
            'selfDeclaredMadeForKids': bool(v.get('madeForKids', True)),
            'containsSyntheticMedia': False,
        },
    }
    media = MediaFileUpload(os.path.join(args.batch_dir, v['file']), mimetype='video/mp4', resumable=True)
    req = yt.videos().insert(part='snippet,status', body=body, media_body=media)
    resp = None
    try:
        while resp is None:
            _, resp = req.next_chunk()
    except (HttpError, ResumableUploadError) as e:
        if 'uploadLimitExceeded' not in str(e):
            json.dump(results, open(up_file, 'w'), indent=2)
            raise
        pending = [x['id'] for x in videos[n:]]
        print(f"  YouTube daily upload limit reached — not uploaded yet: {', '.join(pending)}")
        print('  Run publish again for the same date later (about 24 h after the earlier uploads); uploaded videos are skipped.')
        break
    url = f"https://youtube.com/watch?v={resp['id']}" if v.get('long') else f"https://youtube.com/shorts/{resp['id']}"
    print('  uploaded', v['id'], '->', url)
    results.append({'id': v['id'], 'youtube_id': resp['id'], 'url': url, **({'publishAt': pub} if pub else {})})
    file_in_playlists(v['id'], resp['id'])

if args.only_thumbnails:
    for d in results:
        set_thumbnail(d)
elif args.only_sub_links:
    for d in done:
        add_sub_link(d)
elif args.only_hashtags:
    for d in done:
        raise_hashtags(d)
elif args.only_playlists:
    for d in done:
        file_in_playlists(d['id'], d['youtube_id'])
else:
    for r in results:
        set_thumbnail(r)
    # a run without a schedule makes earlier scheduled uploads of this batch public right away
    if args.privacy == 'public' and not publish_at:
        for r in results:
            if r.get('publishAt') and r['id'] not in SCHEDULED:
                yt.videos().update(part='status', body={'id': r['youtube_id'], 'status': {
                    'privacyStatus': 'public', 'selfDeclaredMadeForKids': True, 'containsSyntheticMedia': False}}).execute()
                r.pop('publishAt')
                print(f"  made public now: {r['id']}")
    # captions last (and retried on later runs), so the videos themselves never wait for them
    for r in results:
        add_captions(r)

json.dump(results, open(up_file, 'w'), indent=2)
open(os.path.join(args.batch_dir, 'pending.txt'), 'w').write('\n'.join(pending))
