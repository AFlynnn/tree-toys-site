"""Builds the two brand pack groups in the home line-up from the brand sites' own pack cut-outs, with soft floor shadows.
Run from the repo root:  python3 _art/pack_groups.py WS_IMG_DIR ROO_IMG_DIR   (the img folders of the two brand site repos)
Writes _art/out/ws.png and roo.png, 810 px tall, floor at the same height as the blank boxes render."""
import sys, pathlib
from PIL import Image, ImageFilter, ImageDraw, ImageChops
WS, ROO = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/'
H = 810; OUT = pathlib.Path('_art/out'); OUT.mkdir(parents=True, exist_ok=True)

def group(name, items, W):
    soft = Image.new('L', (W, H), 0); tight = Image.new('L', (W, H), 0); placed = []
    for path, cx, base, h in items:              # file, centre x and base y as fractions, height in px
        im = Image.open(path).convert('RGBA'); im = im.crop(im.split()[3].getbbox())
        im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
        x = round(cx * W - im.width / 2); b = round(base * H); w = im.width
        ImageDraw.Draw(soft).ellipse([x - 0.02 * w, b - 0.05 * h, x + w * 1.12, b + 0.035 * h], fill=120)
        ImageDraw.Draw(tight).ellipse([x + 0.02 * w, b - 0.022 * h, x + w, b + 0.012 * h], fill=170)
        placed.append((im, x, b - im.height))
    shadow = ImageChops.lighter(soft.filter(ImageFilter.GaussianBlur(26)), tight.filter(ImageFilter.GaussianBlur(7)))
    canvas = Image.merge('RGBA', [Image.new('L', (W, H), 0)] * 3 + [shadow])
    for im, x, y in placed: canvas.alpha_composite(im, (x, y))
    canvas.save(OUT / f'{name}.png')

group('ws', [(WS + 'ws-130xl-box.webp', 0.30, 0.770, 330), (WS + 'ws-213l-box.webp', 0.74, 0.775, 400), (WS + 'ws-95xl-box.webp', 0.47, 0.850, 330)], 1120)
group('roo', [(ROO + 'p-dino-quest.webp', 0.24, 0.775, 400), (ROO + 'p-at-jungle-pack.webp', 0.72, 0.770, 410), (ROO + 'p-who-stole-the-cookie.webp', 0.50, 0.850, 300)], 1120)
