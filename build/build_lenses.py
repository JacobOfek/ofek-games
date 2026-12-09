#!/usr/bin/env python3
"""Lens physics app (עדשות): calculator, diagrams, formulas. A stand-alone public tool, not a game:
no home button back to the games page, no login. usage: python3 build/build_lenses.py SOURCE.html"""
import re, subprocess, sys
from PIL import Image, ImageDraw
src = sys.argv[1]
subprocess.run([sys.executable, 'build/port_game.py', src, 'lenses', 'עדשות', '#14213d', 'tl'], check=True)
p = 'site/lenses/index.html'
s = open(p, encoding='utf-8').read()
# drop the games-home button (keep the offline service worker)
s = re.sub(r'\n<style>\n#siteHome.*?</style>\n<button id="siteHome".*?</button>\n', '\n', s, flags=re.S)
s = s.replace("(()=>{const b=document.getElementById('siteHome');", "(()=>{const b=document.createElement('i');")
open(p, 'w', encoding='utf-8').write(s)
# icon: a lens on an optical axis with three rays meeting at a focus
def icon(n):
    S = 4 * n; im = Image.new('RGB', (S, S), '#14213d'); d = ImageDraw.Draw(im)
    cy = S * .5; lx = S * .42; fx = S * .78
    d.line([(S*.06, cy), (S*.94, cy)], fill='#5d6f94', width=S//90)
    d.ellipse([lx - S*.07, S*.16, lx + S*.07, S*.84], fill='#cfe6f5', outline='#5cb8ee', width=S//80)
    for y0, c in ((S*.30, '#ff6b78'), (S*.40, '#ffaa4c'), (S*.60, '#5cb8ee'), (S*.70, '#c58cff')):
        d.line([(S*.08, y0), (lx, y0)], fill=c, width=S//40)
        d.line([(lx, y0), (fx, cy)], fill=c, width=S//40)
    d.ellipse([fx - S*.035, cy - S*.035, fx + S*.035, cy + S*.035], fill='#ffffff')
    return im.resize((n, n), Image.LANCZOS)
for n in (180, 192, 512):
    icon(n).save(f'site/icons/lenses-{n}.png')
print('lenses built')
