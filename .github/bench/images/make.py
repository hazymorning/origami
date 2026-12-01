"""Makes the README images in images/v3 with the bench, from the example home's states.

  python3 .github/bench/images/make.py [<name> ...]

Without names, it makes every image that has a file here. It needs Python with PyYAML and Pillow,
and the bench set up as .github/bench/bench.mjs says. The other cards and the status bar's font are
downloaded once into .github/bench/.cache, and again when their address changes, such as for a new version.
The sky's and the house's images are Origami Weather's own, from its README, so no file here makes them. weather.yaml
makes the diorama's, with the next days open at night.

home.yaml has the example home: its states, the answers to templates and messages, and the home view,
which stands behind every pop-up. Each <name>.yaml makes images/v3/<name>.webp, with its light and dark mode
side by side, and has:

  kind: panel for a card on its page, card for a card alone, cut at its edges like Origami Weather's own images,
    or phone for a pop-up or the menu on a phone
  cards: the cards, each a card or {file: <path under dashboard/>, replace: {text: text}, with: {key: value}},
    where replace changes the file's text, such as a room's name, and with sets or deletes top-level keys.
  drop: the files of cards to leave out, such as the climate table that another file's cards have
    only: [names] keeps only the bottom sub-buttons with these names, such as two of the favorites
    pick: a name takes only one block of the file: the first stack whose first card has this name, such as a heading,
    or else the first card with this name, such as Speaker, or with this entity, such as sensor.dinner_tonight
    copy: {entity: [entities]} repeats every list entry whose entity is the entity once for each of the others, right after it,
    as a part's README says to add more of something, such as the rows of a speaker for more speakers
  home: true puts the home view behind the cards
  open: the hash of the pop-up to open
  states, entities, templates, messages, words: added to those of home.yaml, as in a bench scenario
  time: the clock, and clock: the time in the status bar. Each image's status bar moves home.yaml's clock by a few minutes and
    has its own battery, Wi-Fi and signal, so no two look the same. An image's own clock, battery, wifi (1 to 3) or cell (1 to 4)
    sets one exactly.
  click, scroll, preview, admin, scale, seed, advance, moon, tools: passed to the bench, as bench.mjs describes
  width: the width of a panel. trim: space in px to cut from a panel's top, such as above a heading
  bottom: a panel shows only this many px from the bottom of a phone-sized page, for a bar at its edge
  cut: a phone shows only this many px from its top, and bottom only this many px from its bottom, flush with the image's edge
  light and dark: any of these keys for one mode only, so the dark image can show another moment than the light one.
    home.yaml has them too, for the whole home.
  mode: light or dark makes an image of that mode alone, such as one room in the room pop-up's README
  from: another image's file, whose keys come first, such as the room pop-up's for one of its rooms. That file can take
    another one with from too. The last file that sets home decides, and open: '' opens no pop-up, such as for one block.

hero.yaml makes images/v3/hero-light.webp and hero-dark.webp, the README's first image. Each of its phones takes another
image's file with from and changes its keys in the same way, and hero.mjs puts the screens on phones in 3D beside the
headline and the line. three.js is downloaded once into .github/bench/.cache too.
"""
import json, os, random, re, shutil, subprocess, sys, urllib.request
import yaml
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
CACHE = os.path.join(HERE, '../.cache')
OUT = os.path.join(REPO, 'images/v3')
# The other cards that the parts use, in the versions the dashboard was built with
CARDS = {
    'origami-notifications.js': 'https://raw.githubusercontent.com/hazymorning/origami_notifications/v1.6.0/dist/origami-notifications.js',
    'origami-header.js': 'https://raw.githubusercontent.com/hazymorning/origami_header/v0.4.3/origami-header.js',
    'navbar-card.js': 'https://github.com/joseluis9595/lovelace-navbar-card/releases/download/v1.8.0/navbar-card.js',
    'status-font.woff2': 'https://fonts.gstatic.com/s/googlesans/v76/4UasrENHsxJlGDuGo1OIlJfC6l_24rlCK1Yo_Iqcsih3SAyH6cAwhX9RPjIUvQ.woff2',
}
# Origami Weather, with the parts and the diorama's pictures that it loads itself from its own folder
WEATHER = 'https://raw.githubusercontent.com/hazymorning/origami_weather/V1.7/dist/'
WEATHER_PARTS = ['chunk-5CNMYL65.js', 'image-assets-birds-Z4ZU72J5.js', 'image-assets-clouds-HYH5R5U7.js', 'image-assets-home-XH2BCB2O.js',
                 'image-assets-mist-VNQVJN3V.js', 'image-assets-planes-H3FJKFTA.js', 'layout-presets-S2LNF6XF.js', 'origami-weather-editor-R5QL4VJW.js']
DIORAMA = ['sunny', 'partlycloudy', 'cloudy', 'fog', 'rainy', 'pouring', 'lightning', 'lightning-rainy', 'hail', 'snowy', 'snowy-rainy',
           'windy', 'windy-variant', 'clear-night', 'exceptional']
CARDS.update({n: WEATHER + n for n in ['origami-weather.js', *WEATHER_PARTS, *(f'diorama/{m}/{w}.webp' for m in ('light', 'dark') for w in DIORAMA)]})
# Parts of a card that the card loads itself
CHUNKS = {*WEATHER_PARTS}
# three.js, which draws the hero's phones
THREE_JS = 'https://raw.githubusercontent.com/mrdoob/three.js/r170/'
THREE = {
    'three/three.module.js': 'build/three.module.js',
    'three/addons/environments/RoomEnvironment.js': 'examples/jsm/environments/RoomEnvironment.js',
    'three/addons/geometries/RoundedBoxGeometry.js': 'examples/jsm/geometries/RoundedBoxGeometry.js',
    'three/addons/utils/BufferGeometryUtils.js': 'examples/jsm/utils/BufferGeometryUtils.js',
}
# A phone's screen below the status bar, which frame.mjs draws
PHONE = {'width': 412, 'height': 915 - 52}


def load(path):
    with open(path) as f:
        return yaml.safe_load(f)


def fetch():
    for name, url in [*CARDS.items(), *((n, THREE_JS + p) for n, p in THREE.items())]:
        path = os.path.join(CACHE, name)
        # Next to each file lies its address, so a file whose address changed is downloaded again
        source = path + '.url'
        if not os.path.exists(path) or not os.path.exists(source) or open(source).read() != url:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            urllib.request.urlretrieve(url, path)
            with open(source, 'w') as f:
                f.write(url)


def card(c):
    if isinstance(c, dict) and 'file' in c:
        with open(os.path.join(REPO, 'dashboard', c['file'])) as f:
            text = f.read()
        for a, b in (c.get('replace') or {}).items():
            text = text.replace(a, b)
        out = yaml.safe_load(text)
        if 'pick' in c:
            out = pick(out, c['pick'])
        if 'copy' in c:
            out = copies(out, c['copy'])
        if 'only' in c:
            # Keep only the bottom sub-buttons with these names, such as two of the favorites
            out['sub_button']['bottom'] = [b for b in out['sub_button']['bottom'] if b.get('name') in c['only']]
        for k, v in (c.get('with') or {}).items():
            if v is None:
                out.pop(k, None)
            else:
                out[k] = v
        return out
    if isinstance(c, dict):
        # Cards inside a stack, a grid or a conditional card can come from files too
        return {k: ([card(x) for x in v] if k == 'cards' and isinstance(v, list) else card(v) if k == 'card' else v) for k, v in c.items()}
    return c


def pick(node, name):
    """The first stack whose first card has this name, such as a block under its heading, or else the first card with this name or entity"""
    def walk(n, test):
        if isinstance(n, dict):
            if test(n):
                return n
            n = list(n.values())
        if isinstance(n, list):
            for x in n:
                found = walk(x, test)
                if found is not None:
                    return found
        return None
    stack = lambda n: n.get('type') == 'vertical-stack' and isinstance(n.get('cards'), list) and n['cards'] and isinstance(n['cards'][0], dict) and n['cards'][0].get('name') == name
    found = walk(node, stack) or walk(node, lambda n: 'type' in n and (n.get('entity') if '.' in name else n.get('name')) == name)
    if found is None:
        sys.exit(f'pick: no block named {name}')
    return found


def copies(node, copy):
    """Repeats each list entry whose entity is in copy once for each of its other entities, such as a speaker's row"""
    if isinstance(node, dict):
        return {k: copies(v, copy) for k, v in node.items()}
    if isinstance(node, list):
        out = []
        for item in node:
            out.append(copies(item, copy))
            if isinstance(item, dict) and item.get('entity') in copy:
                src = item['entity']
                text = yaml.safe_dump(item, allow_unicode=True, sort_keys=False, width=1000)
                out += [yaml.safe_load(re.sub(re.escape(src) + r'\b', dst, text)) for dst in copy[src]]
        return out
    return node


DICTS = ('states', 'entities', 'words', 'messages')


def layer(mode, *files):
    """The keys for one mode: home.yaml, then its mode, then the image's file, then its mode, and so on for each file"""
    out = {}
    for src in (s for f in files for s in (f, f.get(mode) or {})):
        for k, v in src.items():
            if k in ('light', 'dark', 'home'):
                continue
            if k in DICTS:
                out[k] = {**out.get(k, {}), **(v or {})}
            elif k == 'templates':
                out[k] = (v or []) + out.get(k, [])
            else:
                out[k] = v
    return out


def save(im, dest, rgb):
    os.makedirs(OUT, exist_ok=True)
    (im.convert('RGB') if rgb else im).save(dest, 'WEBP', quality=86 if rgb else 90, method=6)
    print(f'{os.path.basename(dest)}: {im.width} × {im.height}, {os.path.getsize(dest) // 1024} KB')


def status(name, mode, spec, keys):
    """The status bar of one image in one mode: the example home's clock a few minutes off, and a battery and a signal of its own"""
    own = {**spec, **(spec.get(mode) or {})}
    r = random.Random(f'{name}-{mode}')
    h, m = map(int, keys.get('clock', '19:30').split(':'))
    t = (h * 60 + m + r.randint(-24, 24)) % 1440
    out = {
        'time': f'{t // 60}:{t % 60:02d}',
        'battery': r.randint(46, 97) if mode == 'light' else r.randint(17, 64),
        'wifi': r.choice([3, 3, 2, 2, 1]),
        'cell': r.choice([4, 3, 3, 2]),
    }
    if 'clock' in own:
        out['time'] = own['clock']
    out.update({k: own[k] for k in ('battery', 'wifi', 'cell') if k in own})
    return out


def alone(im, scale):
    """A card alone, cut at its edges with the theme's round corners, as Origami Weather's own images show its cards.
    The bench's section pads the card by 16 px, and the theme's cards have a radius of 22 px."""
    pad, radius = 16 * scale, 22 * scale
    im = im.crop((pad, pad, im.width - pad, im.height - pad)).convert('RGBA')
    # The corners are drawn four times as large and scaled down, so their edge is smooth
    mask = Image.new('L', (im.width * 4, im.height * 4), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, mask.width - 1, mask.height - 1), radius * 4, fill=255)
    im.putalpha(mask.resize(im.size, Image.LANCZOS))
    return im


def frame(spec, work):
    with open(os.path.join(work, 'frame.json'), 'w') as f:
        json.dump(spec, f)
    subprocess.run(['node', os.path.join(HERE, 'frame.mjs'), os.path.join(work, 'frame.json')], check=True)
    # Corners outside the rounded canvas stay transparent
    return Image.open(spec['out'])


def folder(work):
    """A fresh folder for a scenario, from which the bench serves the cards and the pictures"""
    shutil.rmtree(work, ignore_errors=True)
    os.makedirs(work)
    for n in CARDS:
        os.makedirs(os.path.dirname(os.path.join(work, n)), exist_ok=True)
        os.symlink(os.path.join(CACHE, n), os.path.join(work, n))
    for n in os.listdir(os.path.join(HERE, 'files')):
        os.symlink(os.path.join(HERE, 'files', n), os.path.join(work, n))


def shoot(mode, home, files, work, phone_page):
    """Takes the bench's shot of one mode, with the keys of home.yaml and then of each file, and returns the keys and the shot"""
    keys = layer(mode, home, *files)
    drop = keys.get('drop') or []
    cards = [card(c) for c in keys.get('cards', []) if not (isinstance(c, dict) and c.get('file') in drop)]
    if next((f['home'] for f in reversed(files) if 'home' in f), False):
        cards = [card(c) for c in home['home']] + cards
    scenario = {
        'time': keys['time'],
        **{k: keys.get(k, {}) for k in DICTS},
        'templates': keys.get('templates', []),
        'resources': [n for n in CARDS if n.endswith('.js') and n not in CHUNKS],
        'viewport': PHONE if phone_page else {'width': 1200, 'height': 2400},
        # A phone page is a sections view on a phone, which pads its sides as Home Assistant does
        'sections': [{'id': 'shot', 'width': PHONE['width'] if phone_page else keys.get('width', 396), 'cards': cards, **({'phone': True} if phone_page else {})}],
    }
    for k in ('open', 'click', 'scroll', 'preview', 'admin', 'scale', 'seed', 'advance', 'moon', 'tools'):
        if k in keys:
            scenario[k] = keys[k]
    path = os.path.join(work, f'scenario-{mode}.yaml')
    with open(path, 'w') as f:
        yaml.safe_dump(scenario, f, allow_unicode=True, sort_keys=False, width=1000)
    subprocess.run(['node', os.path.join(HERE, '../bench.mjs'), 'shot', path, work, '--modes', mode], check=True)
    return keys, os.path.join(work, f'{"page" if phone_page else "shot"}-{mode}.png')


def screen(im, out):
    """A phone's status bar has the color of the screen's top edge, and the top row, such as a menu's edge, sits behind it"""
    out['bg'] = '#%02x%02x%02x' % im.getpixel((20, 2))
    im.paste(im.crop((0, 2, im.width, 3)).resize((im.width, 2)), (0, 0))


def hero(name, spec):
    """Each phone's screen in both modes, then hero.mjs puts them on phones in 3D beside the headline"""
    home = load(os.path.join(HERE, 'home.yaml'))
    work = os.path.join(CACHE, 'images', name)
    screens = {'light': [], 'dark': []}
    for i, p in enumerate(spec['phones']):
        files = [load(os.path.join(HERE, p['from'] + '.yaml')), p]
        phone_work = os.path.join(work, str(i))
        folder(phone_work)
        for mode in screens:
            keys, shot = shoot(mode, home, files, phone_work, True)
            im = Image.open(shot).convert('RGB')
            out = {'kind': 'screen', 'mode': mode, 'shot': shot, 'font': os.path.join(CACHE, 'status-font.woff2'), 'out': os.path.join(phone_work, f'screen-{mode}.png')}
            screen(im, out)
            im.save(shot)
            out.update(status(f'{name}-{p["from"]}', mode, p, keys))
            frame(out, phone_work)
            screens[mode].append(out['out'])
    for mode in screens:
        job = {'mode': mode, 'screens': screens[mode], 'headline': spec['headline'], 'line': spec['line'],
               'three': os.path.join(CACHE, 'three'), 'fonts': os.path.join(REPO, 'www/fonts'), 'out': os.path.join(work, f'{name}-{mode}.png')}
        with open(os.path.join(work, f'{name}-{mode}.json'), 'w') as f:
            json.dump(job, f)
        subprocess.run(['node', os.path.join(HERE, 'hero.mjs'), os.path.join(work, f'{name}-{mode}.json')], check=True)
        save(Image.open(job['out']), os.path.join(OUT, f'{name}-{mode}.webp'), False)


def chain(name):
    """The image's file after the file it takes with from, and that file's own from before it"""
    spec = load(os.path.join(HERE, name + '.yaml'))
    return (chain(spec['from']) if 'from' in spec else []) + [spec]


def make(name):
    spec = load(os.path.join(HERE, name + '.yaml'))
    if spec.get('kind') == 'hero':
        return hero(name, spec)
    files = chain(name)
    spec = {k: v for f in files for k, v in f.items()}
    home = load(os.path.join(HERE, 'home.yaml'))
    work = os.path.join(CACHE, 'images', name)
    folder(work)
    font = os.path.join(CACHE, 'status-font.woff2')
    phone = spec['kind'] == 'phone'
    phone_page = phone or 'bottom' in spec
    framed = {}
    for mode in [spec['mode']] if 'mode' in spec else ['light', 'dark']:
        keys, shot = shoot(mode, home, files, work, phone_page)
        im = Image.open(shot).convert('RGB')
        if spec['kind'] == 'card':
            framed[mode] = alone(im, keys.get('scale', 2))
            continue
        out = {'kind': spec['kind'], 'mode': mode, 'shot': shot, 'font': font, 'out': os.path.join(work, f'framed-{mode}.png')}
        if phone:
            screen(im, out)
            out.update(status(name, mode, spec, keys))
            for k in ('cut', 'bottom'):
                if k in keys:
                    out[k] = keys[k]
        else:
            if 'bottom' in keys:
                im = im.crop((0, im.height - keys['bottom'] * 2, im.width, im.height))
            if 'trim' in keys:
                im = im.crop((0, keys['trim'] * 2, im.width, im.height))
            out['width'] = PHONE['width'] if 'bottom' in keys else keys.get('width', 396)
        im.save(shot)
        framed[mode] = frame(out, work).convert('RGBA')
    # Light and dark side by side, with a transparent gap between them, or one mode alone
    gap = 40
    shots = list(framed.values())
    both = Image.new('RGBA', (sum(s.width for s in shots) + gap * (len(shots) - 1), max(s.height for s in shots)), (0, 0, 0, 0))
    x = 0
    for s in shots:
        both.paste(s, (x, 0))
        x += s.width + gap
    save(both, os.path.join(OUT, f'{name}.webp'), False)


if __name__ == '__main__':
    fetch()
    names = sys.argv[1:] or sorted(f[:-5] for f in os.listdir(HERE) if f.endswith('.yaml') and f != 'home.yaml')
    for n in names:
        make(n)
