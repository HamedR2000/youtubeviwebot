"""Bring the hashtag line of an already-published video up to 15 relevant hashtags (same rules as daily.js).

Keeps the video's existing hashtags first (so #shorts and the topic tags stay in front, the first 3 show
above the title), then adds the series/category tags, the learning topics from the description and
generic kids-learning tags, capped at 15 (YouTube drops all hashtags above 60 and flags over-tagging).
"""
import re

MAX = 15
STORY = ['kidscartoon', 'cartoonforkids', 'toddlerlearning', 'preschoollearning', 'learnenglish',
         'kidslearning', 'educationalvideos', 'kidsvideos']
POOL = {
    'home': ['mamaandmilo', 'doodlepals', 'everydaylife', 'firstwords'],
    'town': ['doodletown', 'doodlepals', 'cartoonseries'],
    'trip': ['fieldtrip', 'doodlepals', 'virtualfieldtrip'],
    'song': ['kidssongs', 'doodlepals', 'songsforkids', 'singalong', 'toddlersongs'],
    'episode': ['doodlepals', 'kidsstory', 'storytime'],
    'abc': ['abc', 'alphabet', 'doodlepals', 'phonics', 'learnabc', 'alphabetforkids', 'letters'],
    'count': ['numbers', 'counting', 'doodlepals', 'learnnumbers', 'countingforkids', 'learntocount'],
    'animal': ['animalsounds', 'animals', 'doodlepals', 'animalsforkids', 'farmanimals', 'guesstheanimal'],
    'color': ['colors', 'learncolors', 'doodlepals', 'colorsforkids', 'colours'],
    'colormix': ['colormixing', 'mixingcolors', 'doodlepals', 'learncolors', 'colorsforkids'],
    'shape': ['shapes', 'learnshapes', 'doodlepals', 'shapesforkids', 'drawing'],
    'drawalong': ['drawing', 'easydrawing', 'doodlepals', 'drawingforkids', 'howtodraw', 'drawalong'],
    'shadow': ['guessinggame', 'guesstheshadow', 'doodlepals', 'shadowgame', 'whoisit'],
    'vehicle': ['vehicles', 'vehiclesounds', 'doodlepals', 'carsforkids', 'trucksforkids', 'trains'],
    'feel': ['feelings', 'emotions', 'doodlepals', 'feelingsforkids', 'socialemotionallearning'],
    'body': ['bodyparts', 'mybody', 'doodlepals', 'learnbodyparts', 'headshoulderskneesandtoes'],
    'bedtime': ['lullaby', 'bedtime', 'doodlepals', 'babysleepmusic', 'lullabiesforbabies', 'goodnight',
                'sleepmusic', 'calmmusic', 'babysleep', 'bedtimeroutine', 'relaxingmusic', 'musicbox',
                'toddlers', 'kids', 'babies'],
    'mega': ['learningvideos', 'toddlerlearning', 'doodlepals', 'compilation', 'learnabc', 'learncolors',
             'learnnumbers', 'learnshapes'],
}
POOL['marble'] = ['marblerace', 'whowins', 'doodlepals', 'marblerun', 'satisfying', 'learncolors', 'colorsforkids', 'shapesforkids']
POOL['marblemix'] = POOL['marble']
POOL['mix'] = POOL['mega']
POOL['feelings'] = POOL['feel']
POOL['bodyparts'] = POOL['body']
ONLY_POOL = {'bedtime'}  # calm videos: no "cartoon/learning" generic tags

LINE = re.compile(r'^\s*(#[\w]+\s*)+$')


def tag(w):
    return '#' + re.sub(r'[^a-z0-9]', '', str(w).lower())


def kind_of(batch_id):
    b = batch_id[len('short-'):] if batch_id.startswith('short-') else batch_id
    if b.startswith('mix-'):
        return b.split('-')[1] if b.split('-')[1] in POOL and b.split('-')[1] != 'mix' else 'mix'
    return b.split('-')[0]


def learn_topics(desc):
    m = re.search(r'What your child learns: (.+?)\.?\s*$', desc, re.M)
    if not m:
        return []
    return [x.strip() for x in m.group(1).split(',') if 0 < len(x.strip().split()) <= 2]


def new_description(batch_id, desc):
    lines = desc.split('\n')
    idx = [i for i, l in enumerate(lines) if LINE.match(l)]
    have = lines[idx[-1]].split() if idx else []
    kind = kind_of(batch_id)
    ws = have + POOL.get(kind, ['doodlepals']) + learn_topics(desc) + ([] if kind in ONLY_POOL else STORY)
    out = []
    for w in ws:
        t = tag(w)
        if len(t) > 2 and t not in out:
            out.append(t)
    out = out[:MAX]
    if len(out) <= len(have):
        return desc
    if idx:
        lines[idx[-1]] = ' '.join(out)
    else:
        lines += ['', ' '.join(out)]
    return '\n'.join(lines)[:5000]
