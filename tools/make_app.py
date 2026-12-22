#!/usr/bin/env python3
"""Builds one self-contained avatar-maker.html from out/ and assets/.
Run: python3 -I tools/make_app.py [out_html]
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'out')
ASSETS = os.path.join(ROOT, 'assets')
dest = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'avatar-maker.html')


def inner(path):
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'^\s*<svg[^>]*>', '', s, count=1, flags=re.S)
    s = re.sub(r'</svg>\s*$', '', s.strip(), flags=re.S)
    s = re.sub(r'\s*\n\s*', '', s)  # one line, safe inside a JS template
    return s.strip()


heads = {h: inner(os.path.join(OUT, 'heads', 'head-%s.svg' % h)) for h in ['oval', 'round', 'square', 'narrow']}
anchors = json.load(open(os.path.join(OUT, 'anchors.json')))['heads']
anch = {h: {'hw280': anchors[h]['halfWidthAt']['280'], 'chin': anchors[h]['chinY']} for h in heads}
tones = json.load(open(os.path.join(OUT, 'tones.json')))


def asset(name):
    p = os.path.join(ASSETS, name + '.svg')
    return inner(p) if os.path.exists(p) else None


hair_front = {k: asset('hair-front-' + k) for k in ['01', '02', '03', '04', '05', '06', '07']}
hair_back = {k: asset('hair-back-' + k) for k in ['03', '06']}
beards = {k: asset('beard-' + k) for k in ['02', '03', '05']}
staches = {k: asset('mustache-' + k) for k in ['01', '02']}

data = {
    'heads': heads, 'anchors': anch, 'tones': tones,
    'hairFront': hair_front, 'hairBack': hair_back,
    'beards': beards, 'staches': staches,
}

HTML = open(os.path.join(ROOT, 'tools', 'app_template.html'), encoding='utf-8').read()
html = HTML.replace('/*__DATA__*/null', json.dumps(data, separators=(',', ':')))
open(dest, 'w', encoding='utf-8').write(html)
print('wrote', dest, len(html) // 1024, 'KB')
