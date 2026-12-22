#!/usr/bin/env python3
"""Draws the emoji-driven hair, beard and mustache assets into assets/.
Symmetric outlines are written as a right half and mirrored automatically (x -> 512 - x).
Run: python3 -I draw.py <assets_dir>
"""
import re, sys, os

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
H = "var(--hair,#4a3222)"
S = "var(--hair-shade,#33211a)"


def f(n):
    s = ("%.1f" % n).rstrip("0").rstrip(".")
    return s


def sym_path(p0, segs):
    """Right half from an axis point p0 through segs to another axis point; left half is the mirror."""
    mx = lambda x: 512 - x
    out = [f"M {f(p0[0])} {f(p0[1])}"]
    prev = [p0]
    cur = p0
    for s in segs:
        prev.append(cur)
        if s[0] == "L":
            out.append(f"L {f(s[1])} {f(s[2])}"); cur = (s[1], s[2])
        elif s[0] == "C":
            out.append("C " + " ".join(f(v) for v in s[1:])); cur = (s[5], s[6])
        elif s[0] == "Q":
            out.append("Q " + " ".join(f(v) for v in s[1:])); cur = (s[3], s[4])
    prev = prev[1:]
    for s, pv in zip(reversed(segs), reversed(prev)):
        if s[0] == "L":
            out.append(f"L {f(mx(pv[0]))} {f(pv[1])}")
        elif s[0] == "C":
            out.append(f"C {f(mx(s[3]))} {f(s[4])} {f(mx(s[1]))} {f(s[2])} {f(mx(pv[0]))} {f(pv[1])}")
        elif s[0] == "Q":
            out.append(f"Q {f(mx(s[1]))} {f(s[2])} {f(mx(pv[0]))} {f(pv[1])}")
    out.append("Z")
    return " ".join(out)


def mirror_str(p):
    toks = re.findall(r"[MLCQZ]|-?\d+\.?\d*", p)
    res, i = [], 0
    while i < len(toks):
        t = toks[i]
        if t.isalpha():
            res.append(t); i += 1
        else:
            res.append(f(512 - float(toks[i]))); res.append(toks[i + 1]); i += 2
    return " ".join(res)


def path(d, fill):
    return f'<path d="{d}" style="fill:{fill}"/>'


def both(d, fill):
    return path(d, fill) + "\n" + path(mirror_str(d), fill)


def circ(x, y, r, fill=H):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" style="fill:{fill}"/>'


def circ_pair(dx, y, r, fill=H):
    if dx == 0:
        return circ(256, y, r, fill)
    return circ(256 + dx, y, r, fill) + "\n" + circ(256 - dx, y, r, fill)


def crescent(x, y, w=14, up=12, down=5):
    return f"M {f(x - w)} {f(y)} Q {f(x)} {f(y - up)} {f(x + w)} {f(y)} Q {f(x)} {f(y - down)} {f(x - w)} {f(y)} Z"


def write(name, layer, body):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">\n<g id="{layer}">\n{body}\n</g>\n</svg>\n'
    open(os.path.join(OUT, name), "w").write(svg)


# ---------- hair-front-02: short neat swept (dome with volume, gentle hairline, side sweep) ----------
d = ("M 166 216 L 166 196 L 156 188 C 150 150 156 120 170 96 C 188 66 220 50 256 50 "
     "C 300 50 338 70 350 108 C 358 134 358 164 356 188 L 346 196 L 346 216 L 330 216 L 330 158 "
     "C 318 144 298 134 268 134 C 236 134 208 142 186 158 L 184 216 L 166 216 Z")
body = "\n".join([
    path(d, H),
    path("M 190 90 C 230 64 290 66 330 110 L 326 114 C 290 76 234 74 196 98 Z", S),
    path("M 206 112 C 240 90 288 92 322 126 L 318 130 C 286 100 242 98 210 118 Z", S),
    path("M 214 56 C 204 78 200 104 204 128 L 209 127 C 206 106 209 80 219 58 Z", S),
    both("M 176 140 Q 172 166 178 192 L 182 191 Q 177 166 180 142 Z", S),
])
write("hair-front-02.svg", "hair-front", body)

# ---------- hair-front-03: messy wavy medium (cowlick, swept fringe, flicked wavy ends over the ears) ----------
d = ("M 214 36 C 236 44 256 46 282 50 C 330 56 370 92 372 150 C 374 184 368 206 374 234 "
     "C 378 248 372 260 360 262 C 350 264 344 256 342 246 C 338 226 334 204 332 184 "
     "C 330 172 322 164 306 160 C 288 150 262 150 242 160 C 222 170 206 176 190 174 "
     "C 184 190 184 214 180 232 C 176 250 168 262 152 266 C 140 268 132 258 136 244 "
     "C 140 226 134 204 138 184 C 134 120 164 62 214 36 Z")
body = "\n".join([
    path(d, H),
    path("M 218 40 C 246 60 280 66 310 84 L 308 90 C 278 74 244 66 216 48 Z", S),
    path("M 248 100 C 270 120 292 130 316 128 L 316 133 C 290 136 266 124 244 104 Z", S),
    path("M 358 170 C 364 196 362 226 354 250 L 350 248 C 357 226 359 198 354 172 Z", S),
    path("M 154 172 C 150 198 152 228 160 252 L 164 250 C 157 228 155 200 158 174 Z", S),
    path("M 200 76 C 186 96 180 120 182 146 L 187 145 C 185 122 190 98 204 80 Z", S),
])
write("hair-front-03.svg", "hair-front", body)

# ---------- hair-back-03: medium-length back piece for hair-front-03 ----------
d = sym_path((256, 60), [
    ("C", 316, 60, 364, 100, 368, 170),
    ("C", 372, 214, 368, 262, 366, 298),
    ("C", 365, 318, 358, 338, 344, 340),
    ("C", 334, 341, 328, 330, 322, 322),
    ("C", 302, 326, 282, 318, 256, 322),
])
body = "\n".join([
    path(d, H),
    both("M 352 200 C 358 236 358 272 352 312 L 348 310 C 354 272 354 236 348 202 Z", S),
    both("M 336 244 C 340 274 338 304 332 326 L 328 324 C 334 302 336 274 332 246 Z", S),
    both("M 318 270 C 320 292 318 308 312 322 L 309 320 C 314 306 316 292 314 272 Z", S),
])
write("hair-back-03.svg", "hair-back", body)

# ---------- hair-front-04: short tight curls ----------
d = sym_path((256, 62), [
    ("C", 322, 62, 360, 118, 346, 188),
    ("L", 346, 214), ("C", 346, 228, 330, 228, 330, 214), ("L", 330, 150), ("L", 256, 150),
])
parts = [path(d, H), circ(256, 58, 24)]
for dx, y, r in [(34, 64, 23), (64, 80, 23), (86, 106, 23), (98, 138, 23), (100, 170, 21), (94, 206, 16),
                 (0, 158, 17), (30, 158, 17), (58, 156, 16)]:
    parts.append(circ_pair(dx, y, r))
for x, y in [(256, 98), (222, 104), (196, 134), (256, 130)]:
    p = crescent(x, y)
    parts.append(path(p, S) if x == 256 else both(p, S))
write("hair-front-04.svg", "hair-front", "\n".join(parts))

# ---------- hair-front-05: big curly ----------
d = sym_path((256, 60), [
    ("C", 330, 56, 372, 96, 372, 150),
    ("L", 372, 244), ("C", 372, 266, 330, 266, 330, 244), ("L", 330, 152), ("L", 256, 152),
])
parts = [path(d, H)]
for dx, y, r in [(0, 66, 40), (50, 70, 38), (92, 96, 36), (112, 140, 34), (120, 186, 32), (116, 232, 28),
                 (0, 160, 17), (32, 160, 17), (60, 158, 15)]:
    parts.append(circ_pair(dx, y, r))
for x, y in [(256, 100), (212, 96), (170, 140), (150, 190), (150, 236), (256, 126)]:
    p = crescent(x, y, 16, 13, 5)
    parts.append(path(p, S) if x == 256 else both(p, S))
write("hair-front-05.svg", "hair-front", "\n".join(parts))

# ---------- hair-front-07: old man, hair on the sides only ----------
left = ("M 180 130 C 156 132 144 168 146 204 C 147 234 158 254 174 260 C 184 262 188 252 186 240 "
        "C 183 222 182 192 186 160 C 188 144 186 132 180 130 Z")
body = "\n".join([
    both(left, H),
    both("M 164 178 C 158 206 160 234 170 252 L 174 250 C 165 232 163 206 168 180 Z", S),
    both("M 174 150 C 168 176 168 206 174 230 L 178 229 C 173 206 173 178 178 152 Z", S),
])
write("hair-front-07.svg", "hair-front", body)

# ---------- beard-03: bushy (thick, smooth outline, strand texture) ----------
d = sym_path((256, 394), [
    ("C", 288, 394, 320, 382, 338, 358),
    ("C", 350, 340, 356, 318, 356, 296),
    ("C", 356, 280, 358, 262, 354, 246),
    ("C", 353, 242, 352, 240, 350, 236),
    ("C", 334, 242, 308, 262, 290, 284),
    ("C", 292, 296, 292, 306, 284, 316),
    ("C", 272, 320, 264, 321, 256, 321),
])
body = "\n".join([
    path(d, H),
    both("M 172 262 C 176 304 196 344 232 372 L 235 368 C 202 340 182 304 176 264 Z", S),
    both("M 190 284 C 196 320 214 350 244 380 L 247 377 C 220 348 200 318 194 286 Z", S),
    both("M 160 280 C 162 312 176 344 200 366 L 203 363 C 182 342 167 312 164 282 Z", S),
    both("M 236 340 C 240 358 246 372 254 386 L 256 384 C 250 370 244 356 240 340 Z", S),
    path("M 254 340 L 258 340 L 258 388 L 254 388 Z", S),
])
write("beard-03.svg", "beard", body)

# ---------- mustache-02: thick ----------
d = sym_path((256, 275), [
    ("C", 278, 273, 302, 279, 299, 292),
    ("C", 298, 298, 289, 300, 282, 297),
    ("C", 273, 293, 264, 292, 256, 292),
])
body = "\n".join([
    path(d, H),
    both("M 262 280 C 276 280 288 284 294 292 L 291 293 C 285 286 274 283 262 283 Z", S),
    path("M 255 279 L 257 279 L 257 291 L 255 291 Z", S),
])
write("mustache-02.svg", "mustache", body)
print("ok")
