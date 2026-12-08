"""Box builder prototype: turns the two single-box renders into page images and writes their face corner points into index.html.
Run from the repo root:  python3 _lab/box-builder/make.py RENDER_DIR   (folder holding sq.png, sq.json, wide.png, wide.json from _art/blank_boxes.py set to one box)"""
import json, re, sys
from PIL import Image
src = sys.argv[1].rstrip('/') + '/'; here = '_lab/box-builder/'; boxes = {}
for n in ('sq', 'wide'):
    im = Image.open(src + n + '.png').convert('RGBA'); im.save(here + 'img/box-' + n + '.webp', quality=90, method=6)
    q = json.load(open(src + n + '.json'))[n]
    boxes[n] = {'w': im.width, 'h': im.height, 'aspect': {k: round(v, 4) for k, v in q['aspect'].items()}}
    for f in ('front', 'side', 'top'): boxes[n][f] = [[round(x * im.width, 1), round(y * im.height, 1)] for x, y in q[f]]
s = open(here + 'index.html').read()
s = re.sub(r"/\*BOXES\*/.*?/\*END\*/", lambda m: "/*BOXES*/" + json.dumps(boxes) + "/*END*/", s, flags=re.S)
open(here + 'index.html', 'w').write(s); print({k: (v['w'], v['h']) for k, v in boxes.items()})
