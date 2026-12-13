"""Check all configured palette roles (WCAG sRGB contrast)."""
import re
import yaml
from pathlib import Path

config = yaml.safe_load(Path('_data/theme.yml').read_text())
palettes = config['palettes']
assert config['active_palette'] in palettes, 'Unknown active palette'
assert {'graphite_orange', 'graphite_blue', 'graphite_green', 'legacy_green'} <= palettes.keys()

def rgb(color):
    assert re.fullmatch(r'#[0-9a-fA-F]{6}', color), color
    return [int(color[i:i+2], 16) for i in (1, 3, 5)]

def lum(color):
    vals = [v / 255 for v in rgb(color)]
    return sum(w * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4)
               for w, v in zip((.2126, .7152, .0722), vals))

def contrast(a, b):
    x, y = sorted((lum(a), lum(b)))
    return (y + .05) / (x + .05)

def check(name, a, b, minimum):
    n = contrast(a, b)
    assert n >= minimum, f'{name}: {a} on {b}: {n:.2f} < {minimum}'
    return n

for name, p in palettes.items():
    text = [check(name, p['on_primary'], p[k], 4.5) for k in ('primary', 'hover', 'pressed', 'decorative')]
    nontext = []
    for mode in ('dark', 'light'):
        t = p[mode]
        for role in ('accent', 'accent_hover'):
            assert t[role + '_rgb'] == ', '.join(map(str, rgb(t[role]))), (name, mode, role)
        for bg in ('canvas', 'surface', 'surface_2', 'surface_hover'):
            for fg in ('text', 'muted', 'emphasis', 'accent', 'accent_hover', 'secondary', 'status_live', 'status_beta'):
                text.append(check(f'{name}/{mode}/{fg}', t[fg], t[bg], 4.5))
            for fg in ('focus', 'border'):
                nontext.append(check(f'{name}/{mode}/{fg}', t[fg], t[bg], 3))
    print(f'PASS {name}: {len(text)+len(nontext)} pairs; min text {min(text):.2f}, min nontext {min(nontext):.2f}')
