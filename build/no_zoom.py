#!/usr/bin/env python3
"""Stops iPhone/iPad Safari from zooming or shaking the page on fast taps (double-tap zoom),
on long presses (magnifier, text selection, callout menu) and on pinch, in every page of the site.
Text fields stay selectable. Run after all build/port scripts; safe to run again."""
import glob, re

STYLE = ('<style id="siteNoZoom">/* no double-tap zoom, no long-press magnifier or menu */'
         'html,body,button,a,input,select,textarea,label,canvas,[role=button]{touch-action:manipulation}'
         'body{-webkit-touch-callout:none;-webkit-user-select:none;user-select:none;'
         '-webkit-tap-highlight-color:transparent}'
         'input,textarea,[contenteditable],[contenteditable] *{-webkit-user-select:text;user-select:text;'
         '-webkit-touch-callout:default}</style>\n')
SCRIPT = ('<script id="siteNoZoomJs">(function(){'
          "var ed=function(t){return t&&t.closest&&t.closest('input,textarea,[contenteditable]')};"
          "document.addEventListener('contextmenu',function(e){if(!ed(e.target))e.preventDefault()});"
          "['gesturestart','gesturechange'].forEach(function(n){document.addEventListener(n,function(e){e.preventDefault()},{passive:false})});"
          "})();</script>\n")
VIEWPORT = '<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">'
VP_RE = re.compile(r'<meta\s+name=["\']?viewport["\']?\s[^>]*>', re.I)

pages = sorted(glob.glob('site/*/index.html')) + ['site/index.html']
for p in pages:
    s = open(p, encoding='utf-8').read()
    before = s
    if VP_RE.search(s):
        s = VP_RE.sub(VIEWPORT, s, count=1)
    else:
        s = re.sub(r'(<head[^>]*>)', r'\1\n' + VIEWPORT, s, count=1, flags=re.I)
    if 'id="siteNoZoom"' not in s:
        i = s.lower().find('</head>')
        s = s[:i] + STYLE + SCRIPT + s[i:]
    if s != before:
        open(p, 'w', encoding='utf-8').write(s)
        print(p, 'updated')
    else:
        print(p, 'already done')
