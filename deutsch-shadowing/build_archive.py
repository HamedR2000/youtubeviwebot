"""Collect lessons/NNN.md into lessons.json for the archive page."""
import glob, json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'lessons.json')
items = []
for f in sorted(glob.glob(os.path.join(here, 'lessons', '*.md'))):
    n = int(os.path.basename(f)[:3])
    md = open(f).read()
    head = md.split('\n', 1)[0]
    title = re.sub(r'^#\s*جلسه[‌ ]?ی\s*\S+\s*از\s*\S+:\s*', '', head)
    items.append({'n': n, 'title': title, 'raw': '> این درس پیش از' in md, 'md': md})
json.dump(items, open(out, 'w'), ensure_ascii=False)
print(len(items), 'lessons ->', out)
