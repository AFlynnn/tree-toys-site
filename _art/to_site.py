"""Turns _art/out/blank.png (+ quads.json), ws.png and roo.png into the site images and img/hero-blank.json.
Run from the repo root after blank_boxes.py and pack_groups.py:  python3 _art/to_site.py RENDER_WIDTH RENDER_HEIGHT"""
import json, sys
from PIL import Image, ImageChops
W0, H0 = int(sys.argv[1]), int(sys.argv[2]); TARGET_H = 1260 if H0 >= 1260 else H0
sizes = json.load(open('img/sizes.json'))

def trimx(im, pad):
    l, _, r, _ = im.split()[3].point(lambda v: 255 if v > 6 else 0).getbbox()
    l = max(0, l - pad); r = min(im.width, r + pad); return im.crop((l, 0, r, im.height)), l

def feather(im, px):                             # fade the left and right ends so no shadow stops at a hard edge
    w, h = im.size; ramp = Image.new('L', (w, 1), 255)
    for x in range(px):
        v = int(255 * x / px); ramp.putpixel((x, 0), v); ramp.putpixel((w - 1 - x, 0), v)
    im.putalpha(ImageChops.multiply(im.split()[3], ramp.resize((w, h)))); return im

blank, l = trimx(Image.open('_art/out/blank.png').convert('RGBA'), round(W0 * 0.008))
feather(blank, round(W0 * 0.033)).save('img/hero-blank.webp', quality=90, method=6); sizes['hero-blank.webp'] = list(blank.size)
q = json.load(open('_art/out/quads.json')); out = {'w': blank.width, 'h': blank.height, 'boxes': {}}
for k, v in q.items():
    out['boxes'][k] = {f: [[round(x * W0 - l, 1), round(y * H0, 1)] for x, y in v[f]] for f in ('front', 'side', 'top')}
    out['boxes'][k]['aspect'] = {a: round(b, 4) for a, b in v['aspect'].items()}
json.dump(out, open('img/hero-blank.json', 'w'))
for n in ('ws', 'roo'):
    im, _ = trimx(Image.open(f'_art/out/{n}.png'), 30); feather(im, 60).save(f'img/hero-{n}.webp', quality=88, method=6); sizes[f'hero-{n}.webp'] = list(im.size)
json.dump(sizes, open('img/sizes.json', 'w'))
print({k: sizes[k] for k in sizes if k.startswith('hero-')})
