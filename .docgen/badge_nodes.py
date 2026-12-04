import json, os, re, sys
from PIL import Image, ImageFilter

CLEAN, OUT, FREE_LIST, API, ICONS, BADGES = sys.argv[1:7]
BADGE_H = 58
SMALL_H = 48


def slug(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower().replace('&', 'and')).strip('-')


def load_icon(name, height):
    im = Image.open(os.path.join(ICONS, name + '.png')).convert('RGBA')
    im = im.crop(im.getbbox())
    return im.resize((round(im.width * height / im.height), height), Image.LANCZOS)


types = json.load(open(API, encoding='utf-8'))['types']
free_classes = {'U' + l.strip() for l in open(FREE_LIST, encoding='utf-8') if l.strip() and not l.startswith('#')}
free = set()
for cls, t in types.items():
    if cls in free_classes or cls == 'UQuickTweenBlueprintLibrary':
        free.update(slug(f.get('display') or f['name']) for f in t['funcs'])
        if cls == 'UQuickTweenBlueprintLibrary':
            free.update(slug(re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', f['name'])) for f in t['funcs'])

icons = {k: load_icon(k, BADGE_H) for k in ('free', 'pro')}
os.makedirs(OUT, exist_ok=True)
os.makedirs(BADGES, exist_ok=True)
for k in icons:
    load_icon(k, SMALL_H).save(os.path.join(BADGES, k + '.png'), optimize=True)

counts = {'free': 0, 'pro': 0}
for f in sorted(os.listdir(CLEAN)):
    if not f.endswith('.png'):
        continue
    kind = 'free' if f[:-4] in free else 'pro'
    node = Image.open(os.path.join(CLEAN, f)).convert('RGBA')
    badge = icons[kind]
    top = BADGE_H - 8
    canvas = Image.new('RGBA', (max(node.width, badge.width + 20), node.height + top), node.getpixel((2, 2)))
    canvas.paste(node, (0, top))
    shadow = Image.new('RGBA', badge.size, (0, 0, 0, 0))
    shadow.putalpha(badge.getchannel('A').point(lambda a: a * 0.6))
    shadow = shadow.filter(ImageFilter.GaussianBlur(4))
    canvas.alpha_composite(shadow, (14, 4))
    canvas.alpha_composite(badge, (12, 2))
    canvas.convert('RGB').save(os.path.join(OUT, f), optimize=True)
    counts[kind] += 1
print('badged', counts)
