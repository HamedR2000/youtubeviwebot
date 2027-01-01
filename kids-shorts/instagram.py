"""Post a day's Doodle Pals Shorts to Instagram as Reels (@doodlepals2027).

Usage: python3 instagram.py [--date YYYY-MM-DD] [--only id1,id2] [--dry-run]
Reads the `shorts-<date>` Release (batch.json, uploaded.json, the mp4s). Only a batch that was already
published to YouTube (it has uploaded.json) is posted: Instagram gets the same reviewed Shorts.
Reels that were posted before are listed in the Release's instagram.json and are never posted twice.

Env: DOODLE_IG_TOKEN (system-user token of the "Doodle Pals Publisher" app), GH_TOKEN, GITHUB_REPOSITORY.
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from zoneinfo import ZoneInfo

IG_USER = '17841445696567390'  # @doodlepals2027 (Doodle Pals business portfolio)
GRAPH = 'https://graph.facebook.com/v21.0/'
# the parents who follow the page: one set of tags for every Reel (Instagram counts at most 30; 5-10 work best)
HASHTAGS = '#doodlepals #kidslearning #toddlerlearning #preschoollearning #kidscartoon #learningisfun #earlylearning #toddleractivities #kidsvideos #parentsofinstagram'

p = argparse.ArgumentParser()
p.add_argument('--date', default='')
p.add_argument('--only', default='')
p.add_argument('--dry-run', action='store_true')
args = p.parse_args()
date = args.date or dt.datetime.now(ZoneInfo('Europe/Berlin')).date().isoformat()
repo = os.environ.get('GITHUB_REPOSITORY', 'HamedR2000/youtubeviwebot')
tag = f'shorts-{date}'
token = os.environ.get('DOODLE_IG_TOKEN', '')


def gh(*a):
    return subprocess.run(['gh', *a], check=True, capture_output=True, text=True).stdout


_assets = None


def release_json(name):
    """A JSON file of the Release (REST only: works in Actions and in Claude sessions alike), or None."""
    global _assets
    if _assets is None:
        try:
            _assets = {a['name']: a['id'] for a in json.loads(gh('api', f'repos/{repo}/releases/tags/{tag}'))['assets']}
        except subprocess.CalledProcessError:
            _assets = {}
    if name not in _assets:
        return None
    return json.loads(gh('api', '-H', 'Accept: application/octet-stream', f'repos/{repo}/releases/assets/{_assets[name]}'))


def graph(method, path, **params):
    params['access_token'] = token
    data = urllib.parse.urlencode(params).encode()
    url = GRAPH + path
    req = urllib.request.Request(url, data=data) if method == 'POST' else urllib.request.Request(url + '?' + data.decode())
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        err = json.loads(e.read() or b'{}').get('error', {})
        raise RuntimeError(f"{err.get('message', e)} (code {err.get('code')}/{err.get('error_subcode')})")


def caption(v):
    title = re.sub(r'\s*#shorts\b', '', v['title']).strip()
    title = re.sub(r'\s*\|\s*Doodle Pals\s*$', '', title)
    more = ('▶️ Watch the full episode on YouTube — link in bio!' if v.get('fullOf')
            else '▶️ New Doodle Pals cartoons every day on YouTube — link in bio!')
    return f"{title}\n\n{more}\n\nFun learning cartoons for kids 2–6 🖍️ Colors • Numbers • ABC • Songs\n\n{HASHTAGS}"


batch = release_json('batch.json')
if not batch:
    sys.exit(f'no Release {tag} (or no batch.json in it)')
if not release_json('uploaded.json'):
    sys.exit(f'{tag} is not published on YouTube yet (no uploaded.json) - Instagram only gets reviewed, published batches')
posted = release_json('instagram.json') or []
done = {d['id'] for d in posted}
only = {s.strip() for s in args.only.split(',') if s.strip()}
shorts = [v for v in batch['videos'] if not v.get('long') and v['id'] not in done and (not only or v['id'] in only)]
print(f'{tag}: {len(shorts)} Reel(s) to post, {len(done)} already on Instagram')

for v in shorts:
    url = f'https://github.com/{repo}/releases/download/{tag}/{v["file"]}'
    cap = caption(v)
    print(f'--- {v["id"]}\n{cap}\n')
    if args.dry_run:
        continue
    if not token:
        sys.exit('DOODLE_IG_TOKEN is not set')
    c = graph('POST', f'{IG_USER}/media', media_type='REELS', video_url=url, caption=cap, share_to_feed='true')['id']
    for _ in range(60):  # Instagram downloads and processes the video; this takes 30 s - a few minutes
        st = graph('GET', c, fields='status_code,status').get('status_code')
        if st == 'FINISHED':
            break
        if st in ('ERROR', 'EXPIRED'):
            raise RuntimeError(f'{v["id"]}: Instagram could not process the video ({st})')
        time.sleep(10)
    else:
        raise RuntimeError(f'{v["id"]}: still processing after 10 minutes')
    media = graph('POST', f'{IG_USER}/media_publish', creation_id=c)['id']
    link = graph('GET', media, fields='permalink').get('permalink', '')
    print(f'+ instagram {v["id"]}: {link}')
    posted.append({'id': v['id'], 'media': media, 'link': link, 'at': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')})
    # save after every Reel, so a failure later never makes one post twice
    with open('instagram.json', 'w') as f:
        json.dump(posted, f, indent=1)
    gh('release', 'upload', tag, 'instagram.json', '--repo', repo, '--clobber')
