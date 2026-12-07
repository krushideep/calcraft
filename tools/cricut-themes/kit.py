"""Drawing kit for stacked 3D Cricut calendar themes.

Coordinates: x across the 4 in card (0..288 pt), h = height above the card top (ground).
Every piece is a list of (shape, detail_lines) back->front; shape may be None (pen-only details).
"""
import math
from shapely.geometry import Polygon, Point, LineString, box, MultiPolygon
from shapely.ops import unary_union
from shapely.affinity import scale as _scale, rotate as _rotate

W = 288.0
T = 150.0
CARD_H = 290.0
H = T + CARD_H + 1
G = -6          # shapes start a little below ground so they merge with the card


def P(x, h): return (x, T - h)
def poly(*pts): return Polygon([P(*p) for p in pts])
def L(*pts): return LineString([P(*p) for p in pts])
def R(x0, h0, x1, h1): return box(min(x0, x1), T - max(h0, h1), max(x0, x1), T - min(h0, h1))
def C(x, h, r, res=40): return Point(x, T - h).buffer(r, res)
def E(x, h, rx, ry): return _scale(Point(x, T - h).buffer(1, 48), rx, ry)
def ring(shape): return LineString(shape.exterior.coords)
def U(*shapes): return unary_union([s for s in shapes if s is not None])


def rect_line(x0, h0, x1, h1):
    return L((x0, h0), (x1, h0), (x1, h1), (x0, h1), (x0, h0))


def windows(x0, x1, h0, h1, nx, ny, gap=0.35):
    """Grid of small window outlines inside a facade."""
    out = []
    cw, ch = (x1 - x0) / nx, (h1 - h0) / ny
    for i in range(nx):
        for j in range(ny):
            a, b = x0 + cw * (i + gap / 2), x0 + cw * (i + 1 - gap / 2)
            c, d = h0 + ch * (j + gap / 2), h0 + ch * (j + 1 - gap / 2)
            out.append(rect_line(a, c, b, d))
    return out


def hlines(x0, x1, hs): return [L((x0, h), (x1, h)) for h in hs]
def vlines(xs, h0, h1): return [L((x, h0), (x, h1)) for x in xs]


def arch_line(cx, h0, w, hh, n=12):
    """Arched doorway/window outline (open at the bottom)."""
    r = w / 2
    pts = [(cx - r, h0), (cx - r, h0 + hh - r)]
    for k in range(n + 1):
        a = math.pi - k * math.pi / n
        pts.append((cx + r * math.cos(a), h0 + hh - r + r * math.sin(a)))
    pts.append((cx + r, h0))
    return L(*pts)


def arch_shape(cx, h0, w, hh, n=12):
    r = w / 2
    pts = [(cx - r, h0), (cx - r, h0 + hh - r)]
    for k in range(n + 1):
        a = math.pi - k * math.pi / n
        pts.append((cx + r * math.cos(a), h0 + hh - r + r * math.sin(a)))
    pts.append((cx + r, h0))
    return poly(*pts)


def dome(cx, h0, r, pointed=0.0, n=20):
    """Dome sitting on h0. pointed>0 gives an onion/pointed tip of that extra height."""
    pts = []
    for k in range(n + 1):
        a = math.pi - k * math.pi / n
        x = cx + r * math.cos(a)
        y = h0 + r * math.sin(a)
        if pointed:
            y += pointed * (math.sin(a) ** 6)
        pts.append((x, y))
    return poly(*pts)


def finial(cx, h0, hh, ball=1.6):
    return [L((cx, h0), (cx, h0 + hh))], C(cx, h0 + hh, ball)


def tri(x0, h0, x1, h1, x2, h2): return poly((x0, h0), (x1, h1), (x2, h2))


def pine(cx, s=1.0, base=0.0, sw=None):
    sw = s if sw is None else sw
    trunk = R(cx - 3 * sw, G if base == 0 else base - 2, cx + 3 * sw, base + 8 * s)
    tiers = [poly((cx - 20 * sw, base + 7 * s), (cx + 20 * sw, base + 7 * s), (cx, base + 33 * s)),
             poly((cx - 16 * sw, base + 22 * s), (cx + 16 * sw, base + 22 * s), (cx, base + 46 * s)),
             poly((cx - 12 * sw, base + 36 * s), (cx + 12 * sw, base + 36 * s), (cx, base + 58 * s))]
    return [(trunk, [])] + [(t, []) for t in tiers]


def round_tree(cx, h, r, trunk_w=6):
    trunk = R(cx - trunk_w / 2, G, cx + trunk_w / 2, h - r * 0.6)
    canopy = U(C(cx, h - r * 0.2, r), C(cx - r * 0.75, h - r * 0.75, r * 0.65), C(cx + r * 0.75, h - r * 0.75, r * 0.65))
    det = [L((cx - r * .4, h - r * .1), (cx - r * .25, h + r * .15)), L((cx + r * .3, h - r * .35), (cx + r * .45, h - r * .1)),
           L((cx, h - r * .9), (cx + r * .15, h - r * .65))]
    return [(trunk, [L((cx, 0), (cx, h * .35), (cx - trunk_w, h * .5))]), (canopy, det)]


def palm(cx, h, lean=6, s=1.0):
    """Coconut palm: curved trunk + fronds."""
    tx = cx + lean
    trunk_pts_l, trunk_pts_r = [], []
    for k in range(11):
        t = k / 10
        x = cx + lean * t * t
        w = 3.2 * s * (1 - 0.35 * t)
        trunk_pts_l.append((x - w, G + (h - G) * t))
        trunk_pts_r.append((x + w, G + (h - G) * t))
    trunk = poly(*(trunk_pts_l + trunk_pts_r[::-1]))
    rings = [L((cx + lean * t * t - 3 * s, h * t), (cx + lean * t * t + 3 * s, h * t + 1.5)) for t in (0.2, 0.35, 0.5, 0.65, 0.8)]
    fronds = []
    for ang, ln in ((160, 26), (130, 22), (100, 16), (60, 20), (25, 26), (200, 18), (-20, 18)):
        a = math.radians(ang)
        pts = []
        for k in range(9):
            t = k / 8
            d = ln * s * t
            droop = (ln * s * 0.35) * t * t
            pts.append((tx + d * math.cos(a), h + d * math.sin(a) - droop))
        fronds.append(LineString([P(*p) for p in pts]).buffer(2.6 * s * 0.8, 6))
    crown = U(*fronds, C(tx, h, 3.5 * s))
    nuts = [ring(C(tx - 2, h - 3, 1.8)), ring(C(tx + 2, h - 3.5, 1.8))]
    return [(trunk, rings), (crown, nuts)]


def cloud(cx, h, s=1.0):
    return U(C(cx - 12 * s, h, 7 * s), C(cx, h + 5 * s, 10 * s), C(cx + 12 * s, h + 1 * s, 7.5 * s), R(cx - 12 * s, h - 6 * s, cx + 12 * s, h + 1 * s))


def bird_line(x, h, s):
    return L((x - s, h + s * .4), (x - s * .4, h + s * .6), (x, h), (x + s * .4, h + s * .6), (x + s, h + s * .4))


def birds(spec):
    lines = [bird_line(*b) for b in spec]
    return lines, U(*[ln.buffer(1.6) for ln in lines])


def sun(cx, h, r, rays=12, r1=None, r2=None):
    r1 = r + 3.5 if r1 is None else r1
    r2 = r + 9 if r2 is None else r2
    lines = []
    for k in range(rays):
        a = k * 2 * math.pi / rays
        lines.append(LineString([(cx + r1 * math.cos(a), T - h + r1 * math.sin(a)),
                                 (cx + r2 * math.cos(a), T - h + r2 * math.sin(a))]))
    return C(cx, h, r), lines, U(*[ln.buffer(1.6) for ln in lines])


def waves_line(x0, x1, h, amp=2.5, period=14):
    pts = [(x, h + amp * math.sin((x - x0) / period * 2 * math.pi)) for x in [x0 + i for i in range(int(x1 - x0) + 1)]]
    return L(*pts)


def wave_band(x0, x1, h, amp=3, period=18):
    top = [(x, h + amp * math.sin((x - x0) / period * 2 * math.pi)) for x in [x0 + i * 2 for i in range(int((x1 - x0) / 2) + 1)]]
    return poly((x0, G), *top, (x1, G))


def building(x0, x1, h, nx=0, ny=0, wh0=6, roof=None):
    s = R(x0, G, x1, h)
    det = windows(x0 + 3, x1 - 3, wh0, h - 5, nx, ny) if nx and ny else []
    return s, det


def minaret(cx, h, w=5, cap=6, balconies=(0.55, 0.8)):
    body = R(cx - w / 2, G, cx + w / 2, h)
    top = dome(cx, h, w / 2 + 1, pointed=cap * 0.6)
    det = [L((cx - w / 2 - 1.5, h * b), (cx + w / 2 + 1.5, h * b)) for b in balconies]
    balc = [R(cx - w / 2 - 1.5, h * b - 1, cx + w / 2 + 1.5, h * b + 1) for b in balconies]
    return U(body, top, *balc), det + [L((cx, h + w / 2 + 1 + cap * 0.6), (cx, h + w / 2 + cap))]


def gopuram(cx, w, h, tiers=6):
    """Stepped South-Indian temple tower."""
    shapes, det = [], []
    hb = h * 0.18
    shapes.append(R(cx - w / 2, G, cx + w / 2, hb))
    det.append(arch_line(cx, 0, w * 0.28, hb * 0.85))
    th = (h * 0.72 - hb) / tiers
    for i in range(tiers):
        f0 = 1 - i / (tiers + 1.5)
        f1 = 1 - (i + 1) / (tiers + 1.5)
        y0, y1 = hb + i * th, hb + (i + 1) * th
        shapes.append(poly((cx - w / 2 * f0, y0), (cx + w / 2 * f0, y0), (cx + w / 2 * f1, y1), (cx - w / 2 * f1, y1)))
        det.append(L((cx - w / 2 * f1, y1), (cx + w / 2 * f1, y1)))
        for k in (-1, 0, 1):
            det.append(ring(C(cx + k * w * f0 * 0.28, (y0 + y1) / 2, 0.9)))
    ytop = hb + tiers * th
    wt = w / 2 * (1 - tiers / (tiers + 1.5))
    shapes.append(poly((cx - wt - 2, ytop), (cx + wt + 2, ytop), (cx + wt, ytop + h * 0.06), (cx - wt, ytop + h * 0.06)))
    vault = E(cx, ytop + h * 0.08, wt + 1, h * 0.05)
    shapes.append(vault)
    for k in (-1, 0, 1):
        shapes.append(R(cx + k * wt * 0.6 - 0.8, ytop + h * 0.1, cx + k * wt * 0.6 + 0.8, h))
        shapes.append(C(cx + k * wt * 0.6, h, 1.4))
    return U(*shapes), det


def train(x0, x1, h0, hh=14, cars=2, pillars=None, track_h=None):
    """Elevated metro/local train. If track_h given, adds a viaduct with pillars."""
    shapes, det = [], []
    if track_h is not None:
        shapes.append(R(x0 - 4, track_h - 4, x1 + 4, track_h))
        for px in (pillars or [x0 + 8, (x0 + x1) / 2, x1 - 8]):
            shapes.append(R(px - 3, G, px + 3, track_h - 4))
            det.append(L((px - 3, track_h - 4), (px + 3, track_h - 4)))
        h0 = track_h
    cw = (x1 - x0) / cars
    for c in range(cars):
        a, b = x0 + c * cw + (1 if c else 0), x0 + (c + 1) * cw - (1 if c < cars - 1 else 0)
        nose = 5 if c == cars - 1 else 0
        shapes.append(poly((a, h0 + 1), (b, h0 + 1), (b + nose, h0 + 4), (b + nose * 0.6, h0 + hh), (a, h0 + hh)))
        det += windows(a + 2, b - 2, h0 + hh * 0.45, h0 + hh * 0.9, max(2, int((b - a) / 9)), 1, gap=0.3)
        det.append(L((a, h0 + hh * 0.3), (b + nose * 0.5, h0 + hh * 0.3)))
    for c in range(cars):
        for xx in (x0 + c * cw + 6, x0 + (c + 1) * cw - 6):
            det.append(ring(C(xx, h0 + 1, 1.6)))
    return U(*shapes), det


def auto_rickshaw(x, s=1.0):
    """Indian auto-rickshaw facing right, x = rear."""
    def q(dx, dh): return (x + dx * s, dh * s)
    body = poly(q(0, 4), q(30, 4), q(36, 9), q(36, 16), q(31, 18), q(29, 30), q(2, 30), q(0, 26))
    roof = poly(q(-1, 27), q(30, 27), q(32, 31), q(0, 32))
    det = [L(q(5, 8), q(5, 24), q(18, 24), q(18, 8)), L(q(21, 9), q(21, 24), q(29, 24), q(31, 17)),
           L(q(31, 18), q(36, 16)), ring(C(*q(34, 12), 1.4 * s))]
    wheels = [C(*q(7, 4), 4.2 * s), C(*q(31, 4), 4.2 * s)]
    wdet = [ring(C(*q(7, 4), 1.6 * s)), ring(C(*q(31, 4), 1.6 * s))]
    base = R(x + 2 * s, G, x + 34 * s, 2)
    return [(base, []), (U(body, roof), det), (U(*wheels), wdet)]


def car(x, s=1.0, taxi=False):
    def q(dx, dh): return (x + dx * s, dh * s)
    body = poly(q(0, 4), q(40, 4), q(41, 11), q(34, 13), q(28, 21), q(10, 21), q(5, 13), q(0, 12))
    det = [L(q(9, 13), q(12, 19.5), q(18.5, 19.5), q(18.5, 13), q(9, 13)), L(q(20.5, 13), q(20.5, 19.5), q(27, 19.5), q(31, 13), q(20.5, 13)),
           L(q(19.5, 4), q(19.5, 13))]
    shapes = [body]
    if taxi:
        shapes.append(R(x + 15 * s, 21 * s, x + 24 * s, 25 * s))
        det.append(L(q(16, 23), q(23, 23)))
    wheels = U(C(*q(9, 4), 4.2 * s), C(*q(32, 4), 4.2 * s))
    return [(R(x + 2 * s, G, x + 39 * s, 2), []), (U(*shapes), det),
            (wheels, [ring(C(*q(9, 4), 1.6 * s)), ring(C(*q(32, 4), 1.6 * s))])]


def double_decker(x, s=1.0):
    def q(dx, dh): return (x + dx * s, dh * s)
    body = poly(q(0, 4), q(52, 4), q(54, 8), q(54, 40), q(50, 42), q(2, 42), q(0, 40))
    det = windows(x + 4 * s, x + 50 * s, 26 * s, 38 * s, 5, 1, gap=0.25) + windows(x + 12 * s, x + 50 * s, 14 * s, 23 * s, 4, 1, gap=0.25)
    det += [L(q(3, 8), q(3, 23), q(9, 23), q(9, 8)), L(q(0, 24.5), q(54, 24.5))]
    wheels = U(C(*q(11, 4), 4.6 * s), C(*q(43, 4), 4.6 * s))
    return [(R(x + 2 * s, G, x + 52 * s, 2), []), (body, det), (wheels, [ring(C(*q(11, 4), 1.8 * s)), ring(C(*q(43, 4), 1.8 * s))])]


def boat(x, s=1.0, sail=False, h0=0):
    def q(dx, dh): return (x + dx * s, h0 + dh * s)
    hull = poly(q(0, 10), q(40, 10), q(34, 2), q(6, 2))
    det = [L(q(3, 7), q(37, 7))]
    shapes = [hull]
    if sail:
        shapes += [poly(q(19, 10), q(19, 44), q(34, 13)), poly(q(17, 12), q(17, 36), q(5, 13)), R(x + 18 * s, h0 + 10 * s, x + 19.4 * s, h0 + 46 * s)]
        det += [L(q(19, 18), q(30, 16)), L(q(17, 20), q(9, 16))]
    return U(*shapes), det


def bench(x, s=1.0):
    def q(dx, dh): return (x + dx * s, dh * s)
    shp = U(R(x + 2 * s, G, x + 4 * s, 8 * s), R(x + 24 * s, G, x + 26 * s, 8 * s), R(x, 7 * s, x + 28 * s, 9.5 * s),
            R(x + 1 * s, 12 * s, x + 27 * s, 16 * s), R(x + 3 * s, 9 * s, x + 4.5 * s, 12 * s), R(x + 23.5 * s, 9 * s, x + 25 * s, 12 * s))
    return shp, [L(q(1, 14), q(27, 14))]


def bush(cx, h, w):
    return U(C(cx - w * 0.3, h * 0.55, h * 0.55), C(cx + w * 0.3, h * 0.55, h * 0.55), C(cx, h * 0.7, h * 0.6), R(cx - w * 0.5, G, cx + w * 0.5, h * 0.4))


def flower(cx, h, r=3, stem_h=None):
    det = [ring(C(cx, h, r * 0.35))]
    petals = [C(cx + r * 0.65 * math.cos(k * 2 * math.pi / 5), h + r * 0.65 * math.sin(k * 2 * math.pi / 5), r * 0.42) for k in range(5)]
    det += [ring(p) for p in petals]
    shape = U(C(cx, h, r * 1.15))
    if stem_h is not None:
        shape = U(shape, R(cx - 0.9, G, cx + 0.9, h))
        det.append(L((cx, stem_h), (cx, h - r)))
    return shape, det


def tulip(cx, h):
    head = poly((cx - 4, h), (cx - 4.5, h + 6), (cx - 2, h + 4), (cx, h + 7), (cx + 2, h + 4), (cx + 4.5, h + 6), (cx + 4, h), (cx, h - 2))
    stem = R(cx - 0.9, G, cx + 0.9, h)
    leaf = poly((cx, h * 0.3), (cx + 6, h * 0.65), (cx + 1, h * 0.45))
    return U(head, stem, leaf), [L((cx, h - 1.5), (cx, h + 4))]


def star_shape(cx, h, r, k=0.45):
    return Polygon([(cx + (r if i % 2 == 0 else r * k) * math.sin(i * math.pi / 5),
                     T - h - (r if i % 2 == 0 else r * k) * math.cos(i * math.pi / 5)) for i in range(10)])


def heart_line(cx, h, s):
    pts = []
    for k in range(41):
        t = k / 40 * 2 * math.pi
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x * s, h + y * s))
    return L(*pts)


def cat(cx, base, s=1.0, pose="sit", face=1, tail=True):
    """Cute line-art cat. pose: 'sit' (full body), 'peek' (head+paws over an edge), 'loaf'."""
    shapes, det = [], []
    hx, hh = cx, base + (34 if pose == "sit" else 12 if pose == "peek" else 20) * s
    hr = 9 * s
    head = U(E(hx, hh, hr * 1.12, hr * 0.92),
             poly((hx - hr * 0.95, hh + hr * 0.25), (hx - hr * 0.75, hh + hr * 1.35), (hx - hr * 0.2, hh + hr * 0.8)),
             poly((hx + hr * 0.95, hh + hr * 0.25), (hx + hr * 0.75, hh + hr * 1.35), (hx + hr * 0.2, hh + hr * 0.8)))
    det += [L((hx - hr * 0.72, hh + hr * 0.62), (hx - hr * 0.7, hh + hr * 1.05), (hx - hr * 0.42, hh + hr * 0.78)),
            L((hx + hr * 0.72, hh + hr * 0.62), (hx + hr * 0.7, hh + hr * 1.05), (hx + hr * 0.42, hh + hr * 0.78))]
    ex = hr * 0.38
    det += [ring(C(hx - ex, hh + hr * 0.1, 1.1 * s)), ring(C(hx + ex, hh + hr * 0.1, 1.1 * s))]
    det += [L((hx - 1.2 * s, hh - hr * 0.18), (hx + 1.2 * s, hh - hr * 0.18), (hx, hh - hr * 0.3), (hx - 1.2 * s, hh - hr * 0.18)),
            L((hx, hh - hr * 0.3), (hx, hh - hr * 0.42)),
            L((hx - 2.2 * s, hh - hr * 0.5), (hx, hh - hr * 0.42), (hx + 2.2 * s, hh - hr * 0.5))]
    for sg in (-1, 1):
        for dy in (0.0, -0.18):
            det.append(L((hx + sg * hr * 0.35, hh - hr * (0.32 - dy)), (hx + sg * hr * 1.3, hh - hr * (0.25 - dy * 2))))
    if pose == "sit":
        body = U(E(cx, base + 15 * s, 11 * s, 16 * s), R(cx - 10 * s, G, cx + 10 * s, base + 6 * s))
        shapes.append(body)
        det += [L((cx - 4 * s, base), (cx - 4 * s, base + 10 * s)), L((cx + 4 * s, base), (cx + 4 * s, base + 10 * s))]
        if tail:
            tl = LineString([P(cx + face * 9 * s, base + 4 * s), P(cx + face * 17 * s, base + 6 * s), P(cx + face * 20 * s, base + 16 * s),
                             P(cx + face * 18 * s, base + 26 * s)]).buffer(2.6 * s, 8)
            shapes.append(tl)
    elif pose == "peek":
        paws = U(E(cx - 6 * s, base + 2 * s, 4 * s, 2.6 * s), E(cx + 6 * s, base + 2 * s, 4 * s, 2.6 * s), R(cx - 9 * s, G, cx + 9 * s, base + 4 * s))
        shapes.append(paws)
        det += [L((cx - 7 * s, base + 1 * s), (cx - 7 * s, base + 3 * s)), L((cx + 7 * s, base + 1 * s), (cx + 7 * s, base + 3 * s))]
    else:  # loaf
        body = U(E(cx + face * 6 * s, base + 9 * s, 17 * s, 9 * s), R(cx - 12 * s, G, cx + 22 * s * face if face > 0 else cx + 12 * s, base + 3 * s))
        shapes.append(body)
        if tail:
            shapes.append(LineString([P(cx + face * 21 * s, base + 4 * s), P(cx + face * 27 * s, base + 3 * s), P(cx + face * 30 * s, base + 7 * s)]).buffer(2.4 * s, 8))
    return [(U(*shapes), []), (head, det)]
