import json, os, re, sys, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
API = json.load(open(os.path.join(HERE, 'api.json'), encoding='utf-8'))
T = API['types']
OUT, GIF_OUT, PLUGIN = sys.argv[1], sys.argv[2], sys.argv[3]

spec = importlib.util.spec_from_file_location('content_qt', os.path.join(HERE, 'content_qt.py'))
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
PAGES = {p['slug']: p for p in C.PAGES}


def norm(s):
    s = re.sub(r'\s*-\s*\*new in [\d.]+\*', '', s)
    return re.sub(r'[^a-z0-9]', '', s.lower())


def parse_nodelist():
    out = {}
    cur = None
    for line in open(os.path.join(PLUGIN, 'nodelist.md'), encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('### '):
            cur = norm(line[4:])
            out[cur] = {'desc': '', 'build': ''}
        elif cur and line.startswith('**Build this:**'):
            out[cur]['build'] = line[len('**Build this:**'):].strip()
        elif cur and line.strip() and not line.startswith('**') and not out[cur]['desc'] and not line.startswith('#'):
            out[cur]['desc'] = line.strip()
    return out


def parse_cpp_examples():
    out = {}
    text = open(os.path.join(PLUGIN, 'cppapi.md'), encoding='utf-8').read()
    for m in re.finditer(r'^### (.+?)\n(.*?)(?=^### |^## |\Z)', text, re.S | re.M):
        ex = re.search(r'\*\*Example:\*\*\s*```cpp\n(.*?)```', m.group(2), re.S)
        if ex:
            out[norm(m.group(1))] = ex.group(1).rstrip()
    return out


NODELIST = parse_nodelist()
CPP = parse_cpp_examples()

NODES = {}
for cls, t in T.items():
    if not cls.startswith('UAsyncAction'):
        continue
    for f in t['funcs']:
        if 'Blueprint' in f['spec']:
            NODES[f['display'] or f['name']] = (cls, f, t)

BP_TYPES = {'float': 'Float', 'double': 'Float', 'int32': 'Integer', 'bool': 'Boolean', 'FVector': 'Vector',
            'FVector2D': 'Vector 2D', 'FRotator': 'Rotator', 'FLinearColor': 'Linear Color', 'FTransform': 'Transform',
            'FName': 'Name', 'FText': 'Text', 'FString': 'String', 'UWidget': 'Widget', 'AActor': 'Actor',
            'USceneComponent': 'Scene Component', 'UCurveFloat': 'Curve Float', 'UTextBlock': 'Text Block',
            'USplineComponent': 'Spline Component', 'UMaterialInstanceDynamic': 'Material Instance Dynamic',
            'ETweenEase': 'Tween Ease', 'ETweenLoopMode': 'Tween Loop Mode', 'ETweenTickMode': 'Tween Tick Mode',
            'ETweenFlipAxis2D': 'Tween Flip Axis 2D', 'FTweenHandle': 'Tween Handle', 'UObject': 'Object',
            'UPrimitiveComponent': 'Primitive Component'}


def ptype(t):
    t = t.replace('const ', '').replace('&', '').replace('*', '').strip()
    t = re.sub(r'TObjectPtr<(\w+)>', r'\1', t)
    return re.sub(r'\b(\w+)\b', lambda m: BP_TYPES.get(m.group(1), m.group(1)), t)


def disp(n):
    n = re.sub(r'^b(?=[A-Z])', '', n)
    n = re.sub(r'(?<=[a-z0-9])(?=[A-Z])', ' ', n)
    n = re.sub(r'(?<=[A-Z])(?=[A-Z][a-z]{2,})', ' ', n)
    return n.replace('2 D', '2D')


def split_args(s):
    out, depth, cur = [], 0, ''
    for ch in s:
        if ch in '(<{':
            depth += 1
        elif ch in ')>}':
            depth -= 1
        if ch == ',' and depth == 0:
            out.append(cur.strip())
            cur = ''
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out


def pdefault(d):
    if not d:
        return ''
    d = re.sub(r'(\d)\.?f\b', r'\1', d.strip())
    d = re.sub(r'^\w+::(\w+)$', r'\1', d)
    d = re.sub(r'^F(Vector2D|Vector|LinearColor|Rotator)\((.*)\)$', r'\2', d)
    d = {'nullptr': '', 'NAME_None': ''}.get(d, d)
    return '`' + d + '`' if d else ''


def pin_rows(f):
    adv = re.search(r'AdvancedDisplay\s*=\s*"([^"]*)"', f['spec'])
    adv = {a.strip() for a in adv.group(1).split(',')} if adv else set()
    rows = []
    for a in split_args(f['args']):
        m = re.match(r'(.*?)\s*\b(\w+)\s*(?:=\s*(.*))?$', a)
        if not m or m.group(2) == 'WorldContextObject':
            continue
        name = m.group(2)
        doc = C.PIN_DOCS.get(name, '')
        if not doc:
            print('NO PIN DOC:', name, file=sys.stderr)
        tag = ' *(advanced)*' if name in adv else ''
        rows.append('| `{}` | {} | {} | {}{} |'.format(disp(name), ptype(m.group(1)), pdefault(m.group(3)), doc, tag))
    return '| Pin | Type | Default | What it does |\n| --- | --- | --- | --- |\n' + '\n'.join(rows) + '\n'


def outputs(t):
    evs = t['events']
    if not evs:
        return ''
    params = ', '.join('{} ({})'.format(disp(p['name']), ptype(p['type'])) for p in evs[0]['params'])
    names = ', '.join('**{}**'.format(disp(e['name'])) for e in evs)
    extra = [C.EVENT_DOCS[e['name']] for e in evs if e['name'] in C.EVENT_DOCS]
    out = 'Outputs: {}. Each one gives you {}.'.format(names, params)
    if extra:
        out += '\n\n' + '\n'.join('* ' + x for x in extra)
    return out + '\n'


def node_slug(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower().replace('&', 'and')).strip('-')


MISSING_NODE_IMAGES = []


def node_image(slug, name, page_title):
    f = 'nodes/' + node_slug(name) + '.png'
    if os.path.exists(os.path.join(OUT, 'docs-assets', f)):
        return ['![{} node]({})'.format(name, rel(slug, 'docs-assets/' + f)), '']
    MISSING_NODE_IMAGES.append((f, page_title, 'CreatorToolkit capture of the **{}** node (advanced pins expanded)'.format(name)))
    return []


def rel(slug, target):
    return '../' * slug.count('/') + target


def node_section(slug, name):
    if name not in NODES:
        raise SystemExit('unknown node ' + name)
    cls, f, t = NODES[name]
    info = NODELIST.get(norm(name), {})
    if not info and 'Component' in name:
        actor = name.replace('Tween Component Relative ', 'Tween Actor ').replace(' Component', ' Actor')
        base = NODELIST.get(norm(actor))
        if base:
            info = {'desc': 'The component version of **{}**. Same pins, but it animates one component relative to its parent instead of the whole actor.'.format(actor),
                    'build': base['build']}
    if not info:
        print('NO NODELIST:', name, file=sys.stderr)
    o = ['### ' + name, ''] + node_image(slug, name, PAGES[slug]['title'])
    if info.get('desc'):
        o += [info['desc'], '']
    if info.get('build'):
        o += ['**Good for:** ' + info['build'], '']
    if name in C.NODE_NOTES:
        o += [C.NODE_NOTES[name], '']
    o += [pin_rows(f), outputs(t)]
    ex = CPP.get(norm(name))
    if ex:
        o += ['<details>', '<summary>C++</summary>', '', '```cpp', ex, '```', '', '</details>', '']
    return o


def control_section():
    t = T['UQuickTweenBlueprintLibrary']
    rows = []
    for f in t['funcs']:
        args = ', '.join('{} {}'.format(ptype(re.match(r'(.*?)\s*\b(\w+)$', a).group(1)), disp(re.match(r'(.*?)\s*\b(\w+)$', a).group(2)))
                         for a in split_args(f['args']) if re.match(r'(.*?)\s*\b(\w+)$', a) and 'WorldContext' not in a)
        ret = ptype(f['ret'])
        rows.append('| **{}**({}) | {} | {} |'.format(f.get('display') or disp(f['name']), args, '' if ret == 'void' else ret,
                                                    C.CONTROL_DOCS.get(f['name'], f['doc'])))
    return '| Function | Returns | What it does |\n| --- | --- | --- |\n' + '\n'.join(rows) + '\n'


def enum_table(name, docs):
    rows = ['| Value | What it does |', '| --- | --- |']
    for v in T[name]['values']:
        rows.append('| `{}` | {} |'.format(v['display'] or v['name'], docs.get(v['name'], '')))
    return '\n'.join(rows) + '\n'


def render(p):
    slug = p['slug']
    o = ['# ' + p['title'], '']
    if p.get('tagline'):
        o += ['**' + p['tagline'] + '**', '']
    for g in p.get('gifs', [])[:1]:
        o += ['![{}]({})'.format(p['title'], rel(slug, 'docs-assets/' + g[0])), '']
    if p.get('intro'):
        o += [p['intro'].strip(), '']
    for g in p.get('gifs', [])[1:]:
        o += ['![{}]({})'.format(g[2] if len(g) > 2 else p['title'], rel(slug, 'docs-assets/' + g[0])), '']
    for title, body in p.get('sections', []):
        if '{CONTROL_TABLE}' in body:
            imgs = []
            for f in T['UQuickTweenBlueprintLibrary']['funcs']:
                imgs += node_image(slug, f.get('display') or disp(f['name']), p['title'])
            body = body.replace('{CONTROL_TABLE}', control_section() + '\n' + '\n'.join(imgs))
        body = body.replace('{EASE_TABLE}', enum_table('ETweenEase', C.EASE_DOCS) if '{EASE_TABLE}' in body else '')
        o += ['## ' + title, '', body.strip(), '']
    for fam in p.get('families', []):
        o += ['## ' + fam['title'], '']
        if fam.get('gif'):
            o += ['![{}]({})'.format(fam['title'], rel(slug, 'docs-assets/' + fam['gif'][0])), '']
        if fam.get('intro'):
            o += [fam['intro'], '']
        for n in fam['nodes']:
            o += node_section(slug, n)
    if p.get('tips'):
        o += ['## Tips & Gotchas', ''] + ['* ' + x for x in p['tips']] + ['']
    if p.get('see'):
        o += ['## See Also', ''] + ['* [{}]({})'.format(PAGES[s]['title'], rel(slug, s + '.md')) for s in p['see']] + ['']
    return '\n'.join(o).rstrip() + '\n'


covered = set()
for p in PAGES.values():
    for fam in p.get('families', []):
        covered.update(fam['nodes'])
missing = set(NODES) - covered
if missing:
    print('NODES NOT ON ANY PAGE:', sorted(missing), file=sys.stderr)

for slug, p in PAGES.items():
    path = os.path.join(OUT, slug + '.md')
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    open(path, 'w', encoding='utf-8', newline='\n').write(render(p))

summary = ['# Table of Contents', '', '* [Introduction](README.md)', '']
for section, slugs in C.SUMMARY:
    summary += ['## ' + section, ''] + ['* [{}]({}.md)'.format(PAGES[s]['title'], s) for s in slugs] + ['']
open(os.path.join(OUT, 'SUMMARY.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(summary))

FREE = {l.strip() for l in open(os.path.join(PLUGIN, 'Lite', 'FreeNodes.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')}
BADGE = '<img src="../docs-assets/badges/{0}.png" height="22" alt="{1}">'
idx = ['# All Nodes', '', 'Every QuickTween node. Right-click in any Blueprint graph and type the name, or browse the **QuickTween** category.', '',
       '{} nodes are in the free **QuickTween Lite**. {} nodes need **QuickTween**. The Control functions (Stop, Pause, Resume...) are in both.'.format(
           BADGE.format('free', 'Free'), BADGE.format('pro', 'Pro')), '',
       '| Node | Edition | Page | What it does |', '| --- | --- | --- | --- |']
for section, slugs in C.SUMMARY:
    for s in slugs:
        for fam in PAGES[s].get('families', []):
            for n in fam['nodes']:
                desc = NODELIST.get(norm(n), {}).get('desc', '')
                ed = BADGE.format('free', 'Free') if NODES[n][0][1:] in FREE else BADGE.format('pro', 'Pro')
                idx.append('| {} | {} | [{}](../{}.md) | {} |'.format(n, ed, PAGES[s]['title'], s, desc))
open(os.path.join(OUT, 'reference', 'all-nodes.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(idx) + '\n')

gif = ['# Media the QuickTween doc pages expect', '',
       'Capture these and drop them in `QTweenDoc/docs-assets/` with these exact names. GIFs: 800-1000 px wide, under 8 MB, 3-8 s loops (tweens are short, keep them tight). Dark neutral background. Show the Blueprint node next to the result where it fits.', '',
       '| File | Used on | What to capture |', '|---|---|---|']
seen = set()
for s in ['README'] + [x for _, sl in C.SUMMARY for x in sl]:
    p = PAGES[s]
    items = list(p.get('gifs', [])) + [fam['gif'] for fam in p.get('families', []) if fam.get('gif')]
    for g in items:
        if g[0] not in seen:
            seen.add(g[0])
            gif.append('| {} | {} | {} |'.format(g[0], p['title'], g[1]))
for f, page, what in MISSING_NODE_IMAGES:
    gif.append('| {} | {} | {} |'.format(f, page, what))
open(GIF_OUT, 'w', encoding='utf-8', newline='\n').write('\n'.join(gif) + '\n')
print('missing node images:', [m[0] for m in MISSING_NODE_IMAGES])
print('pages', len(PAGES), 'nodes', len(NODES), 'covered', len(covered & set(NODES)), 'gifs', len(seen))
