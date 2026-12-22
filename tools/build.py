#!/usr/bin/env python3
"""Generates the base head SVGs, tones.json, anchors.json and the preview pages.
Run: python3 -I build.py <out_dir>
"""
import json, os, sys

OUT = sys.argv[1]
os.makedirs(os.path.join(OUT, "heads"), exist_ok=True)

# ---- skin tones: first six are DiceVerse TONE_COLORS, in the same order ----
TONE_COLORS = ["#f7d56a", "#f6d3b9", "#e4b58f", "#c4885a", "#8f5a3a", "#5b3a29"]
TONE_NAMES = ["classic", "light", "fair", "tan", "brown", "deep"]


def mix(a, b, t):
    pa = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    pb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join("%02x" % round(x + (y - x) * t) for x, y in zip(pa, pb))


tones = []
for name, skin in zip(TONE_NAMES, TONE_COLORS):
    tones.append({
        "name": name,
        "skin": skin,
        "shade": mix(skin, "#5a2d1e", 0.16),   # neck shadow, inner ear
        "line": mix(skin, "#3b1d12", 0.42),    # nose and eyelid lines
        "lip": mix(skin, "#6b2a2a", 0.55),     # mouth
    })
with open(os.path.join(OUT, "tones.json"), "w") as f:
    json.dump(tones, f, indent=2)

# ---- head silhouettes. All symmetric about x = 256. Skull top is y = 80 on every head. ----
HEADS = {
    "oval": "M 256 80 C 192 80 164 128 164 200 C 164 250 172 290 196 322 C 214 344 236 352 256 352 "
            "C 276 352 298 344 316 322 C 340 290 348 250 348 200 C 348 128 320 80 256 80 Z",
    "round": "M 256 80 C 188 80 156 128 156 204 C 156 270 190 344 256 344 "
             "C 322 344 356 270 356 204 C 356 128 324 80 256 80 Z",
    "square": "M 256 80 C 192 80 164 126 164 200 L 164 244 C 164 276 170 300 184 318 C 198 338 216 352 238 352 "
              "L 274 352 C 296 352 314 338 328 318 C 342 300 348 276 348 244 L 348 200 C 348 126 320 80 256 80 Z",
    "narrow": "M 256 80 C 198 80 172 128 172 204 C 172 262 180 304 202 334 C 218 356 238 366 256 366 "
              "C 274 366 294 356 310 334 C 332 304 340 262 340 204 C 340 128 314 80 256 80 Z",
}

# ---- shared parts (identical on every head so overlays line up) ----
SK = "fill:var(--skin,{})"
BODY = """  <g id="body">
    <path id="neck" d="M 214 300 L 214 404 C 214 436 298 436 298 404 L 298 300 Z" style="fill:var(--skin,#e4b58f)"/>
    <path id="neck-shadow" d="M 214 330 L 214 372 C 230 390 282 390 298 372 L 298 330 Z" style="fill:var(--skin-shade,#c9976f)"/>
    <path id="shoulders" d="M 36 512 C 44 446 104 418 184 404 C 214 420 298 420 328 404 C 408 418 468 446 476 512 Z" style="fill:var(--shirt,#5b6b8c)"/>
  </g>"""

EARS = """    <ellipse id="ear-left" cx="160" cy="228" rx="16" ry="28" style="fill:var(--skin,#e4b58f)"/>
    <ellipse id="ear-right" cx="352" cy="228" rx="16" ry="28" style="fill:var(--skin,#e4b58f)"/>
    <ellipse cx="158" cy="230" rx="6" ry="14" style="fill:var(--skin-shade,#c9976f)"/>
    <ellipse cx="354" cy="230" rx="6" ry="14" style="fill:var(--skin-shade,#c9976f)"/>"""

FACE = """  <g id="face">
    <path id="brow-left" d="M 192 194 Q 212 184 232 192" style="fill:none;stroke:var(--brow,#3a2a22);stroke-width:7;stroke-linecap:round"/>
    <path id="brow-right" d="M 320 194 Q 300 184 280 192" style="fill:none;stroke:var(--brow,#3a2a22);stroke-width:7;stroke-linecap:round"/>
    <ellipse cx="212" cy="216" rx="17" ry="10" style="fill:#ffffff"/>
    <ellipse cx="300" cy="216" rx="17" ry="10" style="fill:#ffffff"/>
    <defs>
      <clipPath id="eye-clip-l"><ellipse cx="212" cy="216" rx="17" ry="10"/></clipPath>
      <clipPath id="eye-clip-r"><ellipse cx="300" cy="216" rx="17" ry="10"/></clipPath>
    </defs>
    <g clip-path="url(#eye-clip-l)"><g class="look">
      <circle cx="212" cy="216" r="8.5" style="fill:var(--iris,#5a3d2b)"/>
      <circle cx="212" cy="216" r="3.8" style="fill:#1b1b1b"/>
      <circle cx="209" cy="212.5" r="2" style="fill:#ffffff"/>
    </g></g>
    <g clip-path="url(#eye-clip-r)"><g class="look">
      <circle cx="300" cy="216" r="8.5" style="fill:var(--iris,#5a3d2b)"/>
      <circle cx="300" cy="216" r="3.8" style="fill:#1b1b1b"/>
      <circle cx="297" cy="212.5" r="2" style="fill:#ffffff"/>
    </g></g>
    <path d="M 194 213 Q 212 202 230 213" style="fill:none;stroke:var(--skin-line,#8a5a3e);stroke-width:3;stroke-linecap:round"/>
    <path d="M 318 213 Q 300 202 282 213" style="fill:none;stroke:var(--skin-line,#8a5a3e);stroke-width:3;stroke-linecap:round"/>
    <path id="nose-bridge" d="M 256 232 L 256 258" style="fill:none;stroke:var(--skin-shade,#c9976f);stroke-width:5;stroke-linecap:round"/>
    <path id="nose-base" d="M 242 262 C 248 273 264 273 270 262" style="fill:none;stroke:var(--skin-line,#8a5a3e);stroke-width:4;stroke-linecap:round"/>
    <circle cx="248" cy="265" r="2.6" style="fill:var(--skin-line,#8a5a3e)"/>
    <circle cx="264" cy="265" r="2.6" style="fill:var(--skin-line,#8a5a3e)"/>
    <path id="mouth" d="M 228 300 Q 256 322 284 300" style="fill:none;stroke:var(--lip,#9a5b4a);stroke-width:6;stroke-linecap:round"/>
  </g>"""


def head_svg(name, d):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" role="img" aria-label="Base head: {name}">
{BODY}
  <g id="head">
{EARS}
    <path id="head-shape" d="{d}" style="fill:var(--skin,#e4b58f)"/>
  </g>
{FACE}
</svg>
"""


for name, d in HEADS.items():
    with open(os.path.join(OUT, "heads", f"head-{name}.svg"), "w") as f:
        f.write(head_svg(name, d))


# ---- measure anchors by sampling the Bezier outlines ----
def parse(d):
    t = d.split()
    i, pts, cur = 0, [], None
    segs = []
    while i < len(t):
        c = t[i]
        if c == "M":
            cur = (float(t[i + 1]), float(t[i + 2])); i += 3
        elif c == "L":
            n = (float(t[i + 1]), float(t[i + 2])); segs.append(("L", cur, n)); cur = n; i += 3
        elif c == "C":
            p = [(float(t[i + 1 + 2 * k]), float(t[i + 2 + 2 * k])) for k in range(3)]
            segs.append(("C", cur, *p)); cur = p[2]; i += 7
        elif c == "Z":
            i += 1
    return segs


def sample(segs, n=400):
    out = []
    for s in segs:
        if s[0] == "L":
            a, b = s[1], s[2]
            out += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n + 1)]
        else:
            p0, p1, p2, p3 = s[1:]
            for k in range(n + 1):
                t = k / n; u = 1 - t
                out.append((u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
                            u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]))
    return out


def half_width_at(pts, y):
    xs = [x for x, yy in pts if abs(yy - y) < 0.6]
    return round(max(xs) - 256) if xs else None


anchors = {
    "viewBox": [512, 512],
    "centerX": 256,
    "layerOrder": ["hair-back", "body", "head", "face", "beard", "mustache", "hair-front", "accessories"],
    "shared": {
        "skullTopY": 80, "eyeLineY": 216, "eyeCenters": [[212, 216], [300, 216]], "browY": 190,
        "noseBaseY": 270, "mouthY": 300, "mouthHalfWidth": 28,
        "ears": {"left": [160, 228], "right": [352, 228], "rx": 16, "ry": 28},
        "neck": {"x": [214, 298], "topY": 300, "bottomY": 404},
        "shoulders": {"neckY": 404, "bottomY": 512},
        "mustacheZone": {"x": [226, 286], "y": [274, 298]},
    },
    "heads": {},
}
for name, d in HEADS.items():
    pts = sample(parse(d))
    chin = max(y for _, y in pts)
    anchors["heads"][name] = {
        "chinY": round(chin),
        "halfWidthAt": {str(y): half_width_at(pts, y) for y in (128, 160, 200, 240, 280, 300, 320, 340)},
    }
with open(os.path.join(OUT, "anchors.json"), "w") as f:
    json.dump(anchors, f, indent=2)


# ---- preview pages ----
def inline(name, d, tone, guides=False):
    svg = head_svg(name, d).replace('width="512" height="512" ', "")
    if guides:
        g = ""
        for y, label in ((80, "skull top 80"), (128, "hairline ~128"), (216, "eye line 216"), (270, "nose base 270"),
                         (300, "mouth 300"), (404, "neck/shoulders 404")):
            g += f'<line x1="0" x2="512" y1="{y}" y2="{y}" stroke="#ff2d6f" stroke-width="1.5" stroke-dasharray="6 5"/>' \
                 f'<text x="8" y="{y - 5}" font-size="14" fill="#ff2d6f" font-family="sans-serif">{label}</text>'
        g += f'<line x1="256" x2="256" y1="0" y2="512" stroke="#2d8bff" stroke-width="1.5" stroke-dasharray="6 5"/>'
        chin = anchors["heads"][name]["chinY"]
        g += f'<line x1="0" x2="512" y1="{chin}" y2="{chin}" stroke="#ff2d6f" stroke-width="1.5" stroke-dasharray="6 5"/>' \
             f'<text x="8" y="{chin + 15}" font-size="14" fill="#ff2d6f" font-family="sans-serif">chin {chin}</text>'
        svg = svg.replace("</svg>", g + "</svg>")
    t = tones[tone]
    style = f'--skin:{t["skin"]};--skin-shade:{t["shade"]};--skin-line:{t["line"]};--lip:{t["lip"]};--brow:#3a2a22;--iris:#5a3d2b;--shirt:#5b6b8c'
    return f'<div class="cell" style="{style}">{svg}</div>'


page = """<!doctype html><meta charset="utf-8"><style>
body{margin:0;padding:16px;background:#f2f2f2;font-family:sans-serif}
h2{margin:6px 0 10px;font-size:18px}
.grid{display:grid;gap:10px}
.cell{background:#fff;border-radius:8px;overflow:hidden}
.cell svg{display:block;width:100%;height:auto}
.lab{font-size:13px;color:#555;text-align:center;padding:2px 0 6px}
</style>"""
# sheet 1: 4 heads x 6 tones
s1 = page + '<h2>Base heads x skin tones</h2><div class="grid" style="grid-template-columns:repeat(6,150px)">'
for name, d in HEADS.items():
    for ti in range(6):
        s1 += f'<div>{inline(name, d, ti)}<div class="lab">{name} / {tones[ti]["name"]}</div></div>'
s1 += "</div>"
open(os.path.join(OUT, "preview-sheet.html"), "w").write(s1)

# sheet 2: guides, tone 2
s2 = page + '<h2>Anchor guides (pink = horizontal anchors, blue = center line)</h2><div class="grid" style="grid-template-columns:repeat(4,300px)">'
for name, d in HEADS.items():
    s2 += f'<div>{inline(name, d, 2, guides=True)}<div class="lab">{name}</div></div>'
s2 += "</div>"
open(os.path.join(OUT, "preview-guides.html"), "w").write(s2)
print(json.dumps(anchors["heads"], indent=1))
