"""Collect real sound recordings for the videos from Wikimedia Commons (run in CI: the build servers have open internet).

For each sound key: search Commons audio files, keep only free licences that allow use in monetised videos
(public domain, CC0, CC BY, CC BY-SA), take the best match by title, convert to a short clean mono WAV
(the loudest ~2.5 s, trimmed, faded, normalised) and record the source and licence in credits.json
(CC BY / BY-SA need the credit in the video description).

Usage: python3 tools/fetch_sounds.py <out_dir>
Sounds already in <out_dir> (with credits.json) are kept; only missing ones are searched. Requests are slow and retried
(Commons answers 429 when asked too fast). Recordings of people imitating animals are rejected.
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
UA = {'User-Agent': 'DoodlePalsSoundFetcher/1.0 (educational kids videos)'}
API = 'https://commons.wikimedia.org/w/api.php'
REJECT = re.compile(r'\b(man|men|woman|human|person|imitat\w*|mimic\w*|impression|voice actor|toy|cartoon|synth\w*|music|song by|pronunciation|thunder|rain|storm|traffic|speech|creepy|scream\w*|horror|scary|weasel|rave|lead|language|word|says)\b|^file:[a-z]{2,3}(-[a-z]{2})?-', re.I)  # also dictionary pronunciations ('En-au-quack...') and mixed scenes
FREE = re.compile(r'^(public domain|pd|cc0|cc[- ]by(-sa)?[- ]?[0-9.]*)', re.I)

# key: (search query, words one of which must be in the file title)
SOUNDS = {
    'lion': ('Panthera leo roar|lion roaring|lion roar', ['lion', 'panthera leo']), 'elephant': ('elephant trumpet', ['elephant']),
    'monkey': ('monkey call', ['monkey', 'chimpanzee', 'macaque']), 'cow': ('cow moo', ['cow', 'bos taurus', 'cattle']),
    'pig': ('pig grunting|domestic pig|Sus scrofa domesticus|piglet', ['pig', 'sus scrofa', 'swine', 'piglet']), 'sheep': ('sheep bleat', ['sheep', 'ovis']),
    'horse': ('horse whinny|horse neigh|Equus caballus', ['horse', 'equus', 'whinny', 'neigh']), 'chicken': ('chicken hen cluck', ['chicken', 'hen', 'gallus']),
    'rooster': ('rooster crowing', ['rooster', 'cock', 'gallus']), 'duck': ('mallard duck quacking|duck quacking|Anas platyrhynchos', ['duck', 'anas', 'mallard']),
    'dog': ('dog bark', ['dog', 'bark']), 'cat': ('cat meow', ['cat', 'meow', 'felis']),
    'frog': ('frog croak', ['frog', 'rana', 'croak']), 'owl': ('owl hoot', ['owl', 'strix', 'bubo']),
    'bee': ('bee buzzing', ['bee', 'apis']), 'goat': ('goat bleat', ['goat', 'capra']),
    'donkey': ('donkey bray', ['donkey', 'equus asinus']), 'wolf': ('wolf howl', ['wolf', 'canis lupus']),
    'bird': ('blackbird song|robin song|bird singing|Turdus merula', ['bird', 'song', 'turdus', 'robin', 'blackbird']), 'bear': ('bear growl', ['bear', 'ursus']),
    'snake': ('snake hissing|snake hiss|hissing', ['snake', 'hiss']), 'penguin': ('penguin call', ['penguin', 'spheniscus', 'aptenodytes']),
    'whale': ('humpback whale song', ['whale']), 'seagull': ('herring gull call|seagull|gull calls', ['gull', 'larus']),
    # effects
    'clap': ('applause clapping', ['applause', 'clap']), 'splash': ('water splash|splashing water|splash', ['splash']),
    'bubbles': ('bubbling water|bubbles underwater|bubbles', ['bubble']), 'whoosh': ('whoosh|swoosh|woosh|swish', ['whoosh', 'swoosh', 'swish']),
    'pop': ('cork pop|bubble pop|pop sound', ['pop', 'cork']), 'bell': ('bicycle bell|small bell ring|bell ding|hand bell', ['bell']), 'car_horn': ('car horn|horn honk|bus horn|klaxon', ['horn']),
    'train': ('train whistle', ['train', 'whistle']), 'knock': ('knocking door', ['knock']),
    'footsteps': ('footsteps|walking footsteps|steps on wood', ['footstep', 'steps', 'walking']), 'crunch': ('eating apple|apple bite|crunching', ['crunch', 'bite', 'apple']),
    'drum': ('drum roll', ['drum']),
    # Doodle Town: things fall, break, get fixed, waves at the beach
    'crash': ('wooden blocks falling|toy blocks falling|wood crash|blocks collapse|crash', ['block', 'crash', 'fall', 'collapse', 'wood']),
    'glass_break': ('glass breaking|glass shatter|breaking glass', ['glass', 'break', 'shatter']),
    'hammer': ('hammering nail|hammer hitting|hammer', ['hammer', 'nail']),
    'squish': ('squelch|squish|slime squish|mud squelch', ['squelch', 'squish', 'slime', 'mud']),
    'paper': ('paper tearing|unwrapping paper|paper rustle|gift unwrapping', ['paper', 'tear', 'unwrap', 'rustle']),
    'waves': ('ocean waves beach|sea waves|waves on beach|surf', ['wave', 'surf', 'beach', 'ocean', 'sea']),
    'boing': ('spring boing|boing|jaw harp twang', ['boing', 'spring', 'twang']), 'kids_cheer': ('children cheering|kids cheering|children laughing', ['children', 'kids', 'cheer']),
}


def fetch(url, timeout=60):
    for attempt in range(6):  # Commons rate-limits: back off and retry
        try:
            time.sleep(1.5)
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 5:
                raise
            time.sleep(10 * (attempt + 1))


def api(params):
    return json.loads(fetch(API + '?' + urllib.parse.urlencode({**params, 'format': 'json'}), 30))


def candidates(queries):
  for query in queries.split('|'):
    d = api({'action': 'query', 'generator': 'search', 'gsrsearch': f'{query} filetype:audio', 'gsrnamespace': 6, 'gsrlimit': 30,
             'prop': 'imageinfo', 'iiprop': 'url|extmetadata|size|mime'})
    for p in sorted((d.get('query') or {}).get('pages', {}).values(), key=lambda p: p.get('index', 99)):
        ii = (p.get('imageinfo') or [{}])[0]
        meta = ii.get('extmetadata') or {}
        lic = (meta.get('LicenseShortName') or {}).get('value', '')
        yield {'title': p['title'], 'url': ii.get('url'), 'page': ii.get('descriptionurl'), 'license': lic, 'duration': ii.get('duration') or 0,
               'artist': re.sub('<[^>]+>', '', (meta.get('Artist') or {}).get('value', '')).strip(), 'size': ii.get('size') or 0, 'index': p.get('index', 99)}


cred_file = os.path.join(OUT, 'credits.json')
credits = json.load(open(cred_file)) if os.path.exists(cred_file) else {}
for k in [k for k, v in credits.items() if REJECT.search(v['title'])]:  # e.g. 'Man grunts like pig'
    print(f"{k}: dropping {credits[k]['title']} (an imitation)"); credits.pop(k)
    if os.path.exists(os.path.join(OUT, k + '.wav')): os.remove(os.path.join(OUT, k + '.wav'))
for key, (query, words) in SOUNDS.items():
    if key in credits and os.path.exists(os.path.join(OUT, key + '.wav')):
        continue
    best = None
    try:
        for c in candidates(query):
            t = c['title'].lower()
            if not c['url'] or not FREE.match(c['license'] or '') or not any(w in t for w in words) or REJECT.search(c['title']):
                continue
            if c['duration'] and not 0.5 <= c['duration'] <= 120:
                continue
            if c['size'] > 25e6:
                continue
            best = c; break
    except Exception as e:  # one failing search must not stop the others
        print(f'{key}: search failed: {e}')
    if not best:
        print(f'{key}: no free recording found'); continue
    raw = os.path.join(OUT, key + '.src')
    try:
        with open(raw, 'wb') as f:
            f.write(fetch(best['url']))
        wav = os.path.join(OUT, key + '.wav')
        # the loudest 2.5 s: ffmpeg finds it via astats per 0.25 s window
        loud = subprocess.run(['ffmpeg', '-hide_banner', '-i', raw, '-af', 'aresample=22050,asetnsamples=5512,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level', '-f', 'null', '-'],
                              capture_output=True, text=True).stderr
        levels = [float(x) for x in re.findall(r'RMS_level=(-?[0-9.]+|-inf)', loud) if x != '-inf']
        start = 0.0
        if levels:
            win = 10  # 10 x 0.25 s = 2.5 s
            sums = [sum(levels[i:i + win]) for i in range(max(1, len(levels) - win + 1))]
            start = max(0, sums.index(max(sums)) * 0.25 - 0.1)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{start:.2f}', '-t', '2.6', '-i', raw, '-ac', '1', '-ar', '44100',
                        '-af', 'highpass=f=60,afade=t=in:d=0.02,afade=t=out:st=2.3:d=0.3,loudnorm=I=-16:TP=-1.5', wav], check=True)
        os.remove(raw)
        credits[key] = {k: best[k] for k in ('title', 'page', 'license', 'artist')}
        print(f"{key}: {best['title']} [{best['license']}] from {start:.1f}s")
    except Exception as e:
        print(f'{key}: download/convert failed: {e}')
json.dump(credits, open(cred_file, 'w'), indent=1)
print(f'{len(credits)}/{len(SOUNDS)} sounds')
