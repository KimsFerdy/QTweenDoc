import os, re, sys
from PIL import Image

SRC, OUT = sys.argv[1], sys.argv[2]
PAD = 16


def slug(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower().replace('&', 'and')).strip('-')


os.makedirs(OUT, exist_ok=True)
done = 0
for f in sorted(os.listdir(SRC)):
    if not f.lower().endswith('.png') or not f.startswith('CreatorToolkit_'):
        continue
    name = f[len('CreatorToolkit_'):-4]
    img = Image.open(os.path.join(SRC, f)).convert('RGB')
    mask = img.convert('L').point(lambda v: 255 if v > 45 else 0)
    box = mask.getbbox()
    if not box:
        print('nothing found in', f)
        continue
    l, t, r, b = box
    box = (max(l - PAD, 0), max(t - PAD, 0), min(r + PAD, img.width), min(b + PAD, img.height))
    img.crop(box).save(os.path.join(OUT, slug(name) + '.png'), optimize=True)
    done += 1
print('cropped', done)
