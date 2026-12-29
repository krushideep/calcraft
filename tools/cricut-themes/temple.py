"""Hindu temple theme (South Indian, original line art). Front (Jan) -> back (Dec)."""
import math
from kit import *
from shapely.geometry import LineString

def _thick(*pts, w=2.5):
    return L(*pts).buffer(w, 12)

# ---------------------------------------------------------------- pieces, front -> back
def jan_diyas():
    objs = []
    for cx in (18, 62, 106, 182, 226, 270):
        bowl = poly(*[(cx + 11 * math.cos(a), 7 - 7 * math.sin(a)) for a in
                      [math.pi * i / 16 for i in range(17)]], (cx - 11, 7))
        bowl = bowl.union(poly((cx + 9, 6), (cx + 15, 9), (cx + 9, 8.5)))      # little spout
        flame = poly((cx - 3.5, 9), (cx - 3, 14), (cx, 21), (cx + 3, 14), (cx + 3.5, 9))
        base = R(cx - 6, -6, cx + 6, 1)
        objs += [(base, []), (bowl, [L((cx - 9, 5), (cx + 9, 5))]),
                 (flame, [L((cx, 11), (cx, 15))])]
    return objs

def feb_tulsi():
    base = R(117, -6, 153, 8)
    body = R(121, 8, 149, 31)
    rim = R(118, 31, 152, 36)
    plant = unary_union([E(135, 46, 9, 9), E(126, 42, 6, 5), E(144, 42, 6, 5),
                         E(135, 56, 5, 5)])
    niche = [L((130, 12), (130, 22), (135, 27), (140, 22), (140, 12)), L((121, 8), (149, 8))]
    leaves = [L((135, 38), (135, 58)), L((135, 46), (129, 50)), L((135, 44), (141, 48)),
              L((131, 40), (126, 43)), L((139, 40), (144, 43))]
    return [(base, []), (body, niche), (rim, []), (plant, leaves)]

def mar_wall():
    wall = R(2, -6, 286, 22)
    coping = R(0, 22, 288, 27)
    stripes = []
    for x in range(14, 280, 16):
        stripes += [L((x, 2), (x, 20)), L((x + 6, 2), (x + 6, 20))]
    return [(wall, stripes), (coping, [])]

def tpalm(base_x, top_x, top_h, fronds):
    trunk = LineString([P(base_x, -6), P((base_x + top_x) / 2 + 3, top_h * 0.5), P(top_x, top_h)]).buffer(3, 12)
    objs = [(trunk, [L((base_x - 1, h * top_h / 100), (base_x + 3, h * top_h / 100 + 1)) for h in ()])]
    rings = []
    for f in (0.15, 0.3, 0.45, 0.6, 0.75):
        y = top_h * f
        x = base_x + (top_x - base_x) * f + 3 * math.sin(math.pi * f)
        rings.append(L((x - 2.5, y), (x + 2.5, y + 1)))
    objs = [(trunk, rings)]
    leaves, spines = [], []
    for ang, ln in fronds:
        a = math.radians(ang)
        pts = [(top_x + ln * t * math.cos(a), top_h + ln * t * math.sin(a) - 9 * t * t) for t in (0, 0.35, 0.7, 1.0)]
        spine = L(*pts)
        leaves.append(spine.buffer(3.2, 8, cap_style=1))
        spines.append(spine)
    nuts = unary_union([C(top_x - 3, top_h - 3, 2.6), C(top_x + 3, top_h - 3, 2.6)])
    return objs + [(nuts, []), (unary_union(leaves), spines)]

def apr_palms():
    return (tpalm(268, 262, 92, [(160, 26), (130, 22), (95, 14), (55, 20), (20, 16)]) +
            tpalm(248, 255, 70, [(165, 20), (120, 17), (60, 17), (15, 14)]))

def may_flagstaff():
    steps = [(R(152, -6, 178, 9), []), (R(156, 9, 174, 17), []), (R(159, 17, 171, 23), [])]
    pole = R(163, 23, 167, 104)
    bands = [L((163, h), (167, h)) for h in range(34, 100, 12)]
    top = [(R(157, 104, 173, 108), []),
           (poly((160, 108), (165, 116), (170, 108)), []),
           (C(165, 118, 2.2), [])]
    bells = [(unary_union([poly((x - 2, 99), (x - 1.5, 104), (x + 1.5, 104), (x + 2, 99)) for x in (159, 171)]), [])]
    return steps + [(pole, bands)] + bells + top

def jun_elephant():
    body = E(42, 34, 25, 17)
    legs = unary_union([R(23, -6, 32, 26), R(36, -6, 44, 26), R(50, -6, 58, 26)])
    head = E(70, 40, 12, 12)
    trunk = LineString([P(79, 36), P(84, 26), P(85, 14), P(83, 6)]).buffer(3.4, 12, cap_style=1)
    ear = E(66, 39, 7, 9.5)
    tail = _thick((17, 36), (13, 26), w=1.2)
    cloth = [L((30, 46), (32, 30), (54, 30), (57, 46)), L((32, 34), (54, 34))]
    cloth += [C(x, 32, 0.8).exterior for x in (36, 41, 46, 51)]
    face = [C(73, 43, 1.1).exterior, L((77, 33), (86, 29), (88, 31))]            # eye, tusk
    trunk_rings = [L((82, h), (86.5, h - 0.5)) for h in (12, 17, 22)]
    head_dot = [L((67, 50), (71, 52), (75, 50))]                               # forehead ornament
    return [(tail, []), (legs, []), (body, cloth), (trunk, trunk_rings), (head, face + head_dot),
            (ear, [L((63, 36), (64, 44))])]

def jul_mandapam():
    base = R(174, -6, 262, 9)
    pillars = unary_union([R(x, 9, x + 5, 50) for x in (178, 196, 214, 232, 250)])
    caps = [L((x - 1, 46), (x + 6, 46)) for x in (178, 196, 214, 232, 250)]
    roof = R(171, 50, 265, 57)
    parapet = unary_union([R(176, 57, 260, 61)] + [C(x, 63, 3.2) for x in (182, 200, 218, 236, 254)])
    return [(base, [L((174, 3), (262, 3))]), (pillars, caps), (roof, [L((171, 53), (265, 53))]),
            (parapet, [])]

def aug_vimana():
    tiers = [((186, 254), (192, 248), 0, 62), ((192, 248), (198, 242), 62, 74),
             ((199, 241), (205, 235), 74, 85), ((206, 234), (211, 229), 85, 94)]
    objs = []
    for (a0, a1), (b0, b1), h0, h1 in tiers:
        shape = poly((a0, h0 if h0 else -6), (a1, h0 if h0 else -6), (b1, h1), (b0, h1))
        det = [L((b0 + 1, h1 - 2.5), (b1 - 1, h1 - 2.5))]
        span = b1 - b0
        for i in range(1, 4):
            x = b0 + span * i / 4
            det.append(L((x - 2, h0 + 2), (x - 2, h1 - 5), (x, h1 - 3.5), (x + 2, h1 - 5), (x + 2, h0 + 2)))
        objs.append((shape, det))
    dome = E(220, 100, 13, 8).union(R(210, 93, 230, 100))
    kalasha = unary_union([C(220, 110, 3), poly((217, 112), (220, 118), (223, 112))])
    return objs + [(dome, [L((208, 97), (232, 97))]), (kalasha, [])]

def sep_gopuram():
    base = R(46, -6, 144, 42)
    door = [L((83, 0), (83, 26), (95, 34), (107, 26), (107, 0)), L((52, 36), (134, 36))]
    door += [LineString(R(58, 10, 68, 26).exterior.coords), LineString(R(122, 10, 132, 26).exterior.coords)]
    body = poly((48, 42), (138, 42), (115, 124), (75, 124))
    det = []
    for k in range(7):
        h = 42 + k * 11.7
        xl = 48 + (75 - 48) * (h - 42) / 82; xr = 138 - (138 - 115) * (h - 42) / 82
        det.append(L((xl + 1, h), (xr - 1, h)))
        n = max(2, 6 - k // 2)
        for i in range(n):
            x = xl + (xr - xl) * (i + 0.5) / n
            det.append(L((x - 1.8, h + 2), (x - 1.8, h + 8), (x, h + 10), (x + 1.8, h + 8), (x + 1.8, h + 2)))
    roof = poly((70, 124), (120, 124), (122, 130), (118, 134), (72, 134), (68, 130))
    horns = unary_union([poly((66, 127), (63, 137), (70, 136)), poly((124, 127), (127, 137), (120, 136))])
    kal = unary_union([unary_union([C(x, 137, 2.4), poly((x - 2, 138), (x, 143), (x + 2, 138))]) for x in (80, 90, 100, 110)])
    return [(base, door), (body, det), (horns, []), (roof, [L((70, 128), (120, 128))]), (kal, [])]

def oct_clouds_birds():
    cloud = unary_union([C(112, 95, 9), C(126, 102, 12), C(141, 96, 9), R(112, 87, 141, 95)])
    birds = []
    for x, h, s in ((121, 121, 6), (136, 126, 5)):
        birds.append(L((x - s, h + s * 0.4), (x - s * 0.4, h + s * 0.6), (x, h),
                       (x + s * 0.4, h + s * 0.6), (x + s, h + s * 0.4)))
    return [(cloud, [L((118, 93), (134, 93))]), (None, birds),
            (unary_union([b.buffer(1.6) for b in birds]), [])]

def nov_sun():
    cx, ch, r = 252, 116, 13
    sun = C(cx, ch, r)
    rays, shapes = [], []
    for i in range(12):
        a = i * math.pi / 6
        ry = LineString([(cx + 17 * math.cos(a), T - ch + 17 * math.sin(a)),
                         (cx + 24 * math.cos(a), T - ch + 24 * math.sin(a))])
        rays.append(ry); shapes.append(ry.buffer(1.6))
    return [(sun, []), (None, rays), (unary_union(shapes), [])]

def dec_hills():
    pts = [(3, -6), (3, 84), (20, 104), (40, 92), (60, 100), (90, 96), (125, 104), (156, 124),
           (186, 102), (215, 112), (240, 100), (265, 108), (285, 96), (285, -6)]
    hill = poly(*pts)
    ridges = [L((10, 88), (20, 96), (30, 92)), L((140, 108), (156, 116), (170, 108)),
              L((205, 102), (215, 106), (224, 102))]
    return [(hill, ridges)]


TEMPLE = dict(id="temple", name="Hindu temple",
              pieces=[jan_diyas, feb_tulsi, mar_wall, apr_palms, may_flagstaff, jun_elephant,
                      jul_mandapam, aug_vimana, sep_gopuram, oct_clouds_birds, nov_sun, dec_hills],
              labels=["Diyas", "Tulsi planter", "Striped temple wall", "Coconut palms", "Flagstaff with bells",
                      "Temple elephant", "Pillared mandapam", "Shrine vimana", "Gopuram tower", "Clouds & birds",
                      "Sun", "Hills"])
