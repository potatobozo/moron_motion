#!/usr/bin/env python3
"""coretanfery-style proof: HyperFrames + Three.js, 1080x1920, 21s continuous-motion v5, silent.
  python3 build.py [--snap 1,3,5.5,...]   (snapshots only, no full render)
Env: TMPDIR=$HOME/workspace/.tmp-render
"""
import sys, datetime
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'claude-animation-skills' / 'kit'))
import anim  # noqa: E402

DUR = 21.0
if __name__ == '__main__':
    anim.check_setup(three=True)
    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    out = HERE / 'out' / f'coretanfery-style-proof-v5-{stamp}.mp4'
    out.parent.mkdir(exist_ok=True)
    work = HERE / '.work'
    anim.prepare(HERE / 'template.html', {}, DUR, work, three=True)
    if '--snap' in sys.argv:
        times = [float(x) for x in sys.argv[sys.argv.index('--snap') + 1].split(',')]
        anim.snapshots(work, times, HERE / 'out' / f'snaps-{stamp}')
    else:
        anim.render(work, out)
        sheet = out.with_suffix('.sheet.jpg')
        anim.sheet(out, sheet, 11)
        print(f'done: {out}\nsheet: {sheet}')
