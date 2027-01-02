"""Post Doodle Pals Shorts to Instagram as Reels (@doodlepals2027), one per run.

Three slots a day (Europe/Berlin): 09:00 "new" = the Short of today's episode (it goes public on YouTube at
09:00 too); 14:00 and 19:00 "archive" = the next Short from the back catalogue, types taken in turn
(episode Shorts, marble races, learning Shorts), newest first. When a slot has nothing of its kind it
takes the other kind. Only Shorts that are published on YouTube (listed in their Release's uploaded.json)
are posted; every Reel ends with a 3 s card "Watch more Doodle Pals on YouTube - link in bio".

Usage: python3 instagram.py [--slot auto|new|archive] [--date YYYY-MM-DD] [--dry-run] [--render-only DIR]
State (what was posted, per slot) lives in posted.json on the `instagram-reels` Release. The rendered Reel
is sent with Meta's resumable upload (rupload.facebook.com).
Env: DOODLE_IG_TOKEN (system user doodlepals-bot, app "Doodle Pals Publisher"), GH_TOKEN, GITHUB_REPOSITORY.
Never IG_ACCESS_TOKEN: that is the gold-signals bot's token (instagram_bot/).
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from zoneinfo import ZoneInfo

IG_USER = '17841445696567390'  # @doodlepals2027 (Doodle Pals business portfolio)
GRAPH = 'https://graph.facebook.com/v21.0/'
STATE_TAG = 'instagram-reels'
HERE = os.path.dirname(os.path.abspath(__file__))
END_CARD = os.path.join(HERE, 'branding', 'ig_endcard.png')
SLOTS = {h: ('09', 'new') for h in range(9, 14)} | {h: ('14', 'archive') for h in range(14, 19)} | {h: ('19', 'archive') for h in range(19, 24)}  # Berlin hour -> slot; GitHub often drops or delays scheduled runs, so any run in the window counts
TYPE_CYCLE = ['episode', 'marble', 'learn']
HASHTAGS = '#doodlepals #kidslearning #toddlerlearning #preschoollearning #kidscartoon #learningisfun #earlylearning #toddleractivities #kidsvideos #parentsofinstagram'

p = argparse.ArgumentParser()
p.add_argument('--slot', default='auto', choices=['auto', 'new', 'archive'])
p.add_argument('--date', default='')
p.add_argument('--dry-run', action='store_true', help='only print what would be posted')
p.add_argument('--mark', default='', help='record these Short ids (comma separated) as posted by hand, post nothing')
p.add_argument('--render-only', default='', help='render the chosen Reel (with end card) into this folder, post nothing')
args = p.parse_args()
repo = os.environ.get('GITHUB_REPOSITORY', 'HamedR2000/youtubeviwebot')
token = os.environ.get('DOODLE_IG_TOKEN', '')
now = dt.datetime.now(ZoneInfo('Europe/Berlin'))
today = args.date or now.date().isoformat()


def gh(*a, text=True):
    return subprocess.run(['gh', *a], check=True, capture_output=True, text=text).stdout


def asset_bytes(asset_id):
    return gh('api', '-H', 'Accept: application/octet-stream', f'repos/{repo}/releases/assets/{asset_id}', text=False)


def graph(method, path, **params):
    params['access_token'] = token
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(GRAPH + path, data=data) if method == 'POST' else urllib.request.Request(GRAPH + path + '?' + data.decode())
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        err = json.loads(e.read() or b'{}').get('error', {})
        raise RuntimeError(f"{err.get('message', e)} (code {err.get('code')}/{err.get('error_subcode')})")


# ---- which slot is this run -------------------------------------------------------------------------
if args.slot != 'auto':
    kind, slot_key = args.slot, f'manual-{now:%H%M%S}'
elif now.hour in SLOTS:
    slot_key, kind = SLOTS[now.hour]
else:
    print(f'{now:%H:%M} Berlin is before the first slot (09:00) - nothing to do')
    sys.exit(0)

# ---- state + catalogue --------------------------------------------------------------------------------
releases = json.loads(gh('api', '--paginate', '--slurp', f'repos/{repo}/releases?per_page=100'))
releases = [r for page in releases for r in page]
state_rel = next((r for r in releases if r['tag_name'] == STATE_TAG), None)
posted = []
if state_rel:
    a = next((a for a in state_rel['assets'] if a['name'] == 'posted.json'), None)
    if a:
        posted = json.loads(asset_bytes(a['id']))
if args.mark:  # Reels the owner posted by hand: never post them again
    for mid in [m.strip() for m in args.mark.split(',') if m.strip()]:
        if mid not in {e['id'] for e in posted}:
            posted.append({'id': mid, 'kind': 'manual', 'slot': 'by-owner', 'date': today, 'media': '', 'link': '',
                           'at': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')})
            print('marked as posted:', mid)
    path = os.path.join(tempfile.mkdtemp(), 'posted.json')
    with open(path, 'w') as f:
        json.dump(posted, f, indent=1)
    if not state_rel:
        gh('release', 'create', STATE_TAG, '--repo', repo, '--prerelease', '--title', 'Instagram Reels (Doodle Pals)',
           '--notes', 'Bookkeeping for kids-shorts/instagram.py: posted.json lists every Reel posted to @doodlepals2027.')
    gh('release', 'upload', STATE_TAG, path, '--repo', repo, '--clobber')
    sys.exit(0)
if any(e.get('date') == today and e.get('slot') == slot_key for e in posted):
    print(f'slot {slot_key} of {today} is already posted - nothing to do')
    sys.exit(0)
done = {e['id'] for e in posted}


def type_of(vid):
    return 'episode' if vid.startswith('short-') else 'marble' if vid.startswith('marble-') else 'learn'


cands = []  # every Short that is live on YouTube and not yet on Instagram
for r in releases:
    m = re.fullmatch(r'shorts-(\d{4}-\d{2}-\d{2})(-.*)?', r['tag_name'])
    if not m:
        continue
    names = {a['name']: a for a in r['assets']}
    if 'batch.json' not in names or 'uploaded.json' not in names:
        continue
    # public on YouTube already: uploaded, and not still waiting for a scheduled publishAt
    utc_now = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    live = {u['id'] for u in json.loads(asset_bytes(names['uploaded.json']['id'])) if (u.get('publishAt') or '') <= utc_now}
    for v in json.loads(asset_bytes(names['batch.json']['id']))['videos']:
        if not v.get('long') and v['id'] in live and v['id'] not in done and v['file'] in names:
            cands.append({**v, 'tag': r['tag_name'], 'day': m.group(1), 'asset': names[v['file']]['id']})
seen = set()
cands = [c for c in sorted(cands, key=lambda c: c['day'], reverse=True) if not (c['id'] in seen or seen.add(c['id']))]
print(f'{len(cands)} Shorts live on YouTube and not yet on Instagram ({len(done)} posted so far)')


newest_ep = next((c for c in cands if type_of(c['id']) == 'episode'), None)  # the latest episode Short live on YouTube


def pick_new():
    return newest_ep or (cands[0] if cands else None)


def pick_archive():
    last = next((type_of(e['id']) for e in reversed(posted) if e.get('kind') == 'archive'), TYPE_CYCLE[-1])
    order = TYPE_CYCLE[TYPE_CYCLE.index(last) + 1:] + TYPE_CYCLE[:TYPE_CYCLE.index(last) + 1]
    for t in order:  # newest first within a type; the newest episode Short is kept for the 09:00 slot
        c = next((c for c in cands if type_of(c['id']) == t and c is not newest_ep), None)
        if c:
            return c
    return None


v = (pick_new() or pick_archive()) if kind == 'new' else (pick_archive() or pick_new())
if not v:
    print('nothing left to post')
    sys.exit(0)


def caption(v):
    title = re.sub(r'\s*#shorts\b', '', v['title']).strip()
    title = re.sub(r'\s*\|\s*Doodle Pals\s*$', '', title)
    more = ('▶️ Watch the full episode on YouTube — link in bio!' if v.get('fullOf')
            else '▶️ More Doodle Pals cartoons on YouTube — link in bio!')
    return f"{title}\n\n{more}\n\nFun learning cartoons for kids 2–6 🖍️ Colors • Numbers • ABC • Songs\n\n{HASHTAGS}"


cap = caption(v)
print(f'slot {slot_key} ({kind}): {v["id"]} from {v["tag"]}\n{cap}\n')
if args.dry_run:
    sys.exit(0)


def render(src, out):
    """The Short + a 3 s end card (silent), 1080x1920 30 fps, for Instagram."""
    has_audio = bool(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', src],
                                    capture_output=True, text=True).stdout.strip())
    a0 = '[0:a]aresample=44100,aformat=channel_layouts=stereo[a0];' if has_audio else '[2:a]atrim=0:0.1[a0];'
    fc = ('[0:v]scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=white,fps=30,setsar=1,format=yuv420p[v0];'
          '[1:v]scale=1080:1920,fps=30,setsar=1,format=yuv420p,fade=t=in:d=0.25[v1];'
          + a0 + '[2:a]atrim=0:3,asetpts=PTS-STARTPTS[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-loop', '1', '-t', '3', '-i', END_CARD,
                    '-f', 'lavfi', '-t', '3', '-i', 'anullsrc=r=44100:cl=stereo', '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-maxrate', '8M', '-bufsize', '16M', '-bf', '0', '-g', '60',
                    '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', '30',
                    '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-ac', '2', '-movflags', '+faststart', out], check=True)


work = args.render_only or tempfile.mkdtemp()
src, reel = os.path.join(work, 'src.mp4'), os.path.join(work, f'ig-{v["id"]}.mp4')
with open(src, 'wb') as f:
    f.write(asset_bytes(v['asset']))
render(src, reel)
print(f'rendered {reel}')
if args.render_only:
    sys.exit(0)
if not token:
    sys.exit('DOODLE_IG_TOKEN is not set')



def container_resumable():
    """Send the bytes straight to Meta (no public URL needed)."""
    made = graph('POST', f'{IG_USER}/media', media_type='REELS', upload_type='resumable', caption=cap, share_to_feed='true')
    with open(reel, 'rb') as f:
        req = urllib.request.Request(made.get('uri') or f'https://rupload.facebook.com/ig-api-upload/v21.0/{made["id"]}', data=f.read(),
                                     method='POST', headers={'Authorization': f'OAuth {token}', 'offset': '0',
                                                             'file_size': str(os.path.getsize(reel)), 'Content-Type': 'application/octet-stream'})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            print('uploaded:', json.load(r))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'upload failed: {e.code} {e.read()[:300]!r}')
    return made['id']


def container_url():
    """Host the Reel on the state Release and let Instagram fetch it."""
    global state_rel
    if not state_rel:
        gh('release', 'create', STATE_TAG, '--repo', repo, '--prerelease', '--title', 'Instagram Reels (Doodle Pals)',
           '--notes', 'Bookkeeping for kids-shorts/instagram.py: posted.json lists every Reel posted to @doodlepals2027.')
        state_rel = {'assets': []}
    gh('release', 'upload', STATE_TAG, reel, '--repo', repo, '--clobber')
    url = f'https://github.com/{repo}/releases/download/{STATE_TAG}/{os.path.basename(reel)}'
    return graph('POST', f'{IG_USER}/media', media_type='REELS', video_url=url, caption=cap, share_to_feed='true')['id']


# both ways are tried: on 2027-01-01 the new account got 'Fatal' 2207085 at media_publish with video_url and
# 'ProcessingFailedError' from the resumable upload (undocumented; other projects fixed it with one or the other)
try:
    c = container_resumable()
except RuntimeError as e:
    print(f'resumable upload refused ({e}); trying a public URL')
    c = container_url()
for _ in range(60):  # Instagram processes the video: 30 s to a few minutes
    st = graph('GET', c, fields='status_code,status')
    if st.get('status_code') == 'FINISHED':
        break
    if st.get('status_code') in ('ERROR', 'EXPIRED'):
        raise RuntimeError(f'{v["id"]}: Instagram could not process the video ({st})')
    time.sleep(10)
else:
    raise RuntimeError(f'{v["id"]}: still processing after 10 minutes')
for attempt in range(3):  # media_publish can fail right after FINISHED: wait a little and retry
    try:
        media = graph('POST', f'{IG_USER}/media_publish', creation_id=c)['id']
        break
    except RuntimeError as e:
        print(f'media_publish attempt {attempt + 1}: {e}')
        if attempt == 2:
            raise
        time.sleep(30)
subprocess.run(['gh', 'release', 'delete-asset', STATE_TAG, os.path.basename(reel), '--repo', repo, '--yes'], capture_output=True)
link = graph('GET', media, fields='permalink').get('permalink', '')
print(f'+ instagram {v["id"]}: {link}')
posted.append({'id': v['id'], 'tag': v['tag'], 'kind': kind, 'slot': slot_key, 'date': today, 'media': media, 'link': link,
               'at': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')})
with open(os.path.join(work, 'posted.json'), 'w') as f:
    json.dump(posted, f, indent=1)
if not state_rel:
    gh('release', 'create', STATE_TAG, '--repo', repo, '--prerelease', '--title', 'Instagram Reels (Doodle Pals)',
       '--notes', 'Bookkeeping for kids-shorts/instagram.py: posted.json lists every Reel posted to @doodlepals2027.')
gh('release', 'upload', STATE_TAG, os.path.join(work, 'posted.json'), '--repo', repo, '--clobber')
