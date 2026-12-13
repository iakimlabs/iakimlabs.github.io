"""Build and smoke-test all palettes without altering the checked-in config."""
import subprocess
import os
from pathlib import Path
import yaml

path = Path('_data/theme.yml')
original = path.read_text()
config = yaml.safe_load(original)
try:
    for name in config['palettes']:
        print(f'=== Palette {name} ===', flush=True)
        config['active_palette'] = name
        path.write_text(yaml.safe_dump(config, sort_keys=False))
        subprocess.run(['bundle', 'exec', 'jekyll', 'build'], env={**os.environ, 'JEKYLL_ENV': 'production'}, check=True)
        subprocess.run(['python', 'tests/design_smoke.py'], check=True)
finally:
    path.write_text(original)
