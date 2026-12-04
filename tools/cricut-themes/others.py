"""Beach, garden, cats, forest and space themes (front Jan -> back Dec)."""
import math
from kit import *


def band(pts):
    """Ground-attached band from a list of (x, h) top points."""
    return poly((pts[0][0], G), *pts, (pts[-1][0], G))


# ============================================================ BEACH
def bch_jan():
    castle = U(R(14, G, 50, 14), R(18, 14, 46, 22), *[R(x, 22, x + 4, 26) for x in (18, 25, 32, 39)],
               R(30, 22, 34, 34), poly((34, 34), (34, 40), (41, 37)))
    det = [arch_line(32, 0, 6, 9), L((18, 14), (46, 14)), L((32, 22), (32, 40))]
    sand = band([(214, 4), (240, 8), (262, 6), (282, 9)])
    star = star_shape(250, 9, 6)
    shell = [L((228, 4), (231, 9), (234, 4)), L((231, 4), (231, 8)), L((229, 4), (231, 8)), L((233, 4), (231, 8))]
    return [(castle, det), (U(sand, star), shell + [ring(C(250, 9, 1.2))])]


def bch_feb():
    bucket = poly((76, 2), (94, 2), (97, 20), (73, 20))
    handle = LineString([P(73, 20), P(85, 30), P(97, 20)]).buffer(1.2)
    spade = U(R(100, 2, 102.4, 28), poly((97, 2), (105.4, 2), (104, -4), (98.4, -4)))
    ball = C(114, 9, 9)
    det = [L((74, 15), (96, 15)), L((114, 18), (114, 0)), L((106, 12), (122, 12)), L((108, 3), (120, 16))]
    return [(R(72, G, 123, 1), []), (U(bucket, handle, spade, ball), det)]


def bch_mar():
    pole = R(173, G, 175.5, 46)
    canopy = poly(*[(174 + 26 * math.cos(a), 44 + 10 * math.sin(a)) for a in [math.pi * k / 16 for k in range(17)]])
    chair = U(LineString([P(150, 0), P(158, 18), P(166, 0)]).buffer(1.2), poly((148, 14), (166, 10), (170, 12), (152, 18)),
              poly((160, 14), (152, 32), (156, 33), (164, 16)))
    det = [L((174, 44), (174 + 26 * math.cos(a), 44 + 10 * math.sin(a))) for a in [math.pi * k / 4 for k in range(1, 4)]]
    det += [L((156, 18), (162, 15)), L((155, 26), (159, 18))]
    return [(U(pole, chair), det[3:]), (canopy, det[:3])]


def bch_apr(): return palm(252, 72, lean=-10, s=1.05)


def bch_may():  # beach hut
    hut = U(R(18, G, 56, 40), poly((14, 40), (60, 40), (37, 60)), R(16, 0, 58, 4))
    stilts = []
    det = vlines([24, 30, 44, 50], 4, 40) + [L((32, 4), (32, 30), (42, 30), (42, 4)), L((14, 40), (60, 40)), ring(C(37, 49, 3.5))]
    return [(hut, det)]


def bch_jun():  # lifeguard tower
    legs = U(*[LineString([P(a, 0), P(b, 40)]).buffer(1.4) for a, b in ((108, 114), (142, 136))],
             LineString([P(110, 16), P(140, 30)]).buffer(1), LineString([P(140, 16), P(110, 30)]).buffer(1), R(108, G, 142, 1))
    cabin = U(R(110, 40, 140, 58), poly((106, 58), (144, 58), (125, 70)))
    flag = U(R(124.4, 70, 125.6, 82), poly((125.6, 82), (134, 79), (125.6, 76)))
    det = [L((114, 46), (136, 46)), L((114, 46), (114, 54), (136, 54), (136, 46)), L((106, 58), (144, 58))]
    return [(legs, []), (U(cabin, flag), det)]


def bch_jul():  # lighthouse
    body = poly((204, G), (226, G), (221, 84), (209, 84))
    top = U(R(206, 84, 224, 88), R(208, 88, 222, 96), dome(215, 96, 7), R(214.4, 103, 215.6, 108))
    det = [L((205, 16), (225, 22)), L((205, 28), (225, 34)), L((206, 46), (224, 52)), L((207, 64), (223, 70)), L((208, 92), (222, 92)), arch_line(215, 0, 6, 10)]
    return [(U(body, top), det)]


def bch_aug():  # sailboat on waves
    sea = wave_band(62, 140, 16, amp=3, period=20)
    b, bd = boat(80, 1.0, sail=True, h0=14)
    return [(sea, [waves_line(66, 136, 8, 2, 14)]), (b, bd)]


def bch_sep():  # sea-stack rocks
    rocks = U(poly((4, G), (6, 70), (14, 86), (24, 90), (30, 80), (32, G)),
              poly((28, G), (32, 52), (40, 64), (50, 66), (56, 56), (58, G)))
    det = [L((10, 60), (14, 72)), L((20, 40), (22, 60)), L((36, 30), (40, 44)), L((48, 38), (50, 52)), L((14, 86), (20, 82))]
    gulls, gs = birds([(26, 100, 4)])
    return [(gs, []), (None, gulls), (rocks, det)]


def bch_oct():  # island with palm
    isl = band([(222, 30), (236, 44), (260, 50), (284, 40)])
    tree = palm(258, 98, lean=-6, s=0.8)
    return [(isl, [L((226, 34), (240, 44))])] + tree


def bch_nov():  # setting sun over the sea
    sea = wave_band(3, 285, 60, amp=2.5, period=24)
    s, rays, rs = sun(150, 82, 20, r1=24, r2=31)
    return [(s, [L((134, 82), (166, 82))]), (rs, []), (None, rays), (sea, [waves_line(8, 280, 52, 2, 18)])]


def bch_dec():  # distant cliffs with gulls
    cliffs = band([(3, 104), (40, 120), (80, 110), (120, 128), (170, 116), (210, 132), (250, 118), (285, 126)])
    gulls, gs = birds([(54, 122, 5), (68, 126, 4.5), (226, 131, 4.5)])
    return [(gs, []), (None, gulls), (cliffs, [L((100, 118), (120, 128), (140, 121))])]


BEACH = dict(id="beach", name="Beach",
             pieces=[bch_jan, bch_feb, bch_mar, bch_apr, bch_may, bch_jun, bch_jul, bch_aug, bch_sep, bch_oct, bch_nov, bch_dec],
             labels=["Sandcastle & starfish", "Bucket, spade & ball", "Umbrella & deck chair", "Palm tree", "Beach hut", "Lifeguard tower",
                     "Lighthouse", "Sailboat", "Sea stacks", "Palm island", "Sunset", "Cliffs & gulls"])


# ============================================================ GARDEN
def gdn_jan():
    objs = []
    for x, h in ((12, 18), (24, 22), (36, 17), (50, 21), (64, 18), (214, 19), (228, 23), (242, 18), (256, 22), (270, 19)):
        s, d = tulip(x, h)
        objs.append((s, d))
    return objs


def gdn_feb():  # watering can
    body = poly((96, 2), (122, 2), (120, 24), (98, 24))
    spout = U(LineString([P(98, 8), P(84, 26)]).buffer(2), poly((80, 24), (88, 32), (86, 22)))
    handle = ring(C(121, 22, 7)).buffer(1.6).intersection(R(110, 18, 132, 32)).union(LineString([P(108, 24), P(108, 30), P(121, 29)]).buffer(1.6))
    drops = [L((80, 18), (79, 14)), L((84, 16), (83, 12))]
    return [(R(96, G, 122, 1), []), (U(body, spout, handle, *[d.buffer(1.2) for d in drops]), drops + [L((98, 18), (120, 18))])]


def gdn_mar():  # wheelbarrow with flowers
    tub = poly((150, 10), (188, 10), (194, 24), (146, 24))
    legs = U(LineString([P(156, 10), P(154, 0)]).buffer(1.2), LineString([P(188, 18), P(206, 22)]).buffer(1.3), R(150, G, 158, 1))
    wheel = C(184, 6, 6)
    fl = [flower(x, 30 + (i % 2) * 4, 4) for i, x in enumerate((152, 162, 172, 182, 190))]
    return [(U(legs, *[f[0] for f in fl], R(148, 22, 194, 30)), sum([f[1] for f in fl], [])), (tub, [L((148, 18), (192, 18))]),
            (wheel, [ring(C(184, 6, 2))])]


def gdn_apr():  # picket fence
    shapes = [R(198, 9, 282, 12), R(198, 22, 282, 25)]
    for x in range(200, 282, 9):
        shapes.append(poly((x, G), (x + 6, G), (x + 6, 32), (x + 3, 36), (x, 32)))
    return [(U(*shapes), [])]


def gdn_may():  # sunflowers
    objs = []
    for cx, h in ((22, 62), (44, 72), (66, 58)):
        stem = R(cx - 1.2, G, cx + 1.2, h)
        leaves = U(poly((cx, h * 0.4), (cx + 9, h * 0.55), (cx + 1, h * 0.5)), poly((cx, h * 0.25), (cx - 9, h * 0.38), (cx - 1, h * 0.33)))
        petals = U(*[E(cx + 7 * math.cos(a), h + 7 * math.sin(a), 3.5, 3.5) for a in [k * math.pi / 6 for k in range(12)]])
        head = C(cx, h, 5.5)
        objs += [(U(stem, leaves), [L((cx, h * 0.4), (cx + 7, h * 0.53))]), (U(petals, head), [ring(C(cx, h, 5.5)), ring(C(cx, h, 2.5))])]
    return objs


def gdn_jun():  # bird house on a pole
    pole = R(128, G, 132, 56)
    house = U(R(118, 56, 142, 76), poly((114, 76), (146, 76), (130, 88)))
    det = [ring(C(130, 68, 3.5)), L((130, 61), (134, 61)), L((114, 76), (146, 76))]
    b = U(E(150, 90, 5, 3.5), C(154, 93, 2.6), poly((156.5, 93.5), (160, 92.5), (156.5, 92)))
    return [(pole, []), (house, det), (b, [ring(C(154.5, 93.5, 0.6)), L((147, 90), (151, 91))])]


def gdn_jul():  # apple tree
    trunk = R(242, G, 250, 52)
    canopy = U(C(246, 76, 22), C(228, 64, 14), C(264, 64, 14))
    apples = [ring(C(x, h, 2.4)) for x, h in ((236, 80), (254, 84), (246, 68), (230, 62), (262, 66), (250, 92))]
    return [(trunk, [L((246, 0), (246, 30), (238, 40))]), (canopy, apples)]


def gdn_aug():  # bush with butterflies
    b = bush(86, 50, 54)
    flies, det = [], []
    for cx, h, s in ((72, 72, 1.0), (102, 82, 0.8)):
        wings = U(E(cx - 4 * s, h + 3 * s, 4 * s, 5 * s), E(cx + 4 * s, h + 3 * s, 4 * s, 5 * s), E(cx - 3 * s, h - 3 * s, 3 * s, 3.5 * s), E(cx + 3 * s, h - 3 * s, 3 * s, 3.5 * s))
        flies.append(wings)
        det += [L((cx, h - 6 * s), (cx, h + 6 * s)), L((cx, h + 6 * s), (cx - 3 * s, h + 10 * s)), L((cx, h + 6 * s), (cx + 3 * s, h + 10 * s))]
        flies.append(LineString([P(cx, h - 6 * s), P(cx - 2, 44)]).buffer(0.8))
    roses = [ring(C(x, h, 2.5)) for x, h in ((70, 40), (88, 46), (104, 38), (80, 28), (98, 26))]
    return [(U(*flies), det), (b, roses)]


def gdn_sep():  # rose arch
    outer = arch_shape(170, G, 52, 100)
    inner = arch_shape(170, G - 1, 40, 92)
    arch = outer.difference(inner)
    roses = [ring(C(170 + 23 * math.cos(a), 74 + 23 * math.sin(a), 2.6)) for a in [k * math.pi / 6 for k in range(7)]]
    roses += [ring(C(146, h, 2.6)) for h in (20, 40, 58)] + [ring(C(194, h, 2.6)) for h in (28, 48)]
    return [(arch, roses)]


def gdn_oct():  # greenhouse
    body = U(R(10, G, 70, 80), poly((6, 80), (74, 80), (40, 110)))
    det = vlines([22, 34, 46, 58], 0, 80) + hlines(10, 70, [40]) + [L((6, 80), (74, 80)), L((40, 80), (40, 110)), L((23, 80), (40, 95), (57, 80))]
    return [(body, det)]


def gdn_nov():  # rainbow
    arcs, det = [], []
    for r in (126, 118, 110):
        a = LineString([P(150 + r * math.cos(t), r * math.sin(t) + 4) for t in [k * math.pi / 60 for k in range(61)]])
        arcs.append(a.buffer(4, 8))
        det.append(a)
    feet = [cloud(30, 10, 0.75), cloud(270, 10, 0.75)]
    return [(U(*arcs), det), (U(*feet, R(18, G, 42, 4), R(258, G, 282, 4)), [])]


def gdn_dec():  # tree line backdrop with sun
    pts = [(3, 104)]
    for x in range(10, 286, 12):
        pts.append((x, 110 + 8 * math.sin(x / 18) + (6 if (x // 12) % 2 else 0)))
    pts.append((285, 106))
    trees = band(pts)
    s, rays, rs = sun(240, 128, 7, r1=10, r2=14)
    return [(s, []), (rs, []), (None, rays), (trees, [])]


GARDEN = dict(id="garden", name="Garden",
              pieces=[gdn_jan, gdn_feb, gdn_mar, gdn_apr, gdn_may, gdn_jun, gdn_jul, gdn_aug, gdn_sep, gdn_oct, gdn_nov, gdn_dec],
              labels=["Tulips", "Watering can", "Wheelbarrow of flowers", "Picket fence", "Sunflowers", "Bird house", "Apple tree",
                      "Butterflies", "Rose arch", "Greenhouse", "Rainbow", "Tree line & sun"])


# ============================================================ CATS
def cats_jan(): return cat(40, 0, 0.85, "peek") + cat(250, 0, 0.85, "peek")
def cats_feb(): return cat(118, 0, 0.95, "loaf", face=1)
def cats_mar(): return cat(196, 0, 0.95, "sit", face=-1)
def cats_apr(): return cat(72, 0, 1.05, "sit", face=1)


def cats_may():
    box_ = R(222, G, 264, 26)
    return [(box_, [L((222, 20), (264, 20)), L((243, 20), (243, 26))])] + cat(243, 26, 0.9, "sit", face=-1)


def cats_jun():
    yarn = C(162, 8, 8)
    thread = LineString([P(155, 4), P(140, 2), P(130, 4)]).buffer(0.9)
    return [(U(yarn, thread), [L((156, 12), (168, 6)), L((157, 4), (168, 12)), L((162, 0), (162, 16))])] + cat(138, 0, 1.15, "sit", face=1)


def cats_jul():
    books = U(R(12, G, 50, 10), R(15, 10, 48, 19), R(13, 19, 47, 28))
    return [(books, hlines(12, 50, [10, 19]) + [L((18, 4), (30, 4)), L((20, 14), (34, 14)), L((18, 23), (28, 23))])] + cat(31, 28, 0.9, "sit", face=1)


def cats_aug():  # cat tree
    post = R(207, G, 215, 52)
    plat = R(190, 50, 232, 56)
    det = [L((207, 10), (215, 14)), L((207, 20), (215, 24)), L((207, 30), (215, 34)), L((207, 40), (215, 44))]
    return [(U(post, plat, R(196, G, 226, 3)), det)] + cat(211, 56, 0.85, "sit", face=-1)


def cats_sep():
    cush = U(E(100, 26, 26, 8), R(76, G, 124, 22))
    return [(cush, [L((80, 26), (120, 26)), ring(C(100, 26, 1.5))])] + cat(100, 30, 1.25, "sit", face=1)


def cats_oct():
    shelf = U(R(246, G, 252, 62), R(232, 60, 282, 66))
    return [(shelf, [])] + cat(258, 66, 0.95, "sit", face=-1)


def cats_nov():
    chair = U(R(130, G, 134, 56), R(186, G, 190, 56), R(126, 50, 194, 58), R(128, 58, 192, 64))
    return [(chair, [L((128, 58), (192, 58))])] + cat(160, 64, 1.05, "loaf", face=-1)


def cats_dec():  # cat on the moon, held up by a slim pole
    moon = C(60, 116, 18).difference(C(70, 122, 15))
    stars = [star_shape(x, h, 4) for x, h in ((36, 134), (50, 140), (80, 101))]
    pole = R(42, G, 45, 104)
    c = cat(48, 104, 0.55, "sit", face=1, tail=False)
    return [(pole, []), (U(moon, *stars), [])] + c


CATS = dict(id="cats", name="Cats",
            pieces=[cats_jan, cats_feb, cats_mar, cats_apr, cats_may, cats_jun, cats_jul, cats_aug, cats_sep, cats_oct, cats_nov, cats_dec],
            labels=["Peeking kittens", "Loaf cat", "Sitting cat", "Tabby", "Cat in a box", "Cat with yarn", "Cat on books",
                    "Cat tree", "Cushion cat", "Shelf cat", "Cat on a chair", "Cat on the moon"])


# ============================================================ FOREST
def mushroom(cx, h, w):
    cap = dome(cx, h - 2, w / 2, pointed=0)
    stem = R(cx - w * 0.16, G, cx + w * 0.16, h)
    dots = [ring(C(cx + dx * w, h + dy * w, w * 0.07)) for dx, dy in ((-0.2, 0.12), (0.15, 0.22), (0.0, 0.05))]
    return U(cap, stem), dots + [L((cx - w / 2, h - 2), (cx + w / 2, h - 2))]


def fst_jan():
    objs = []
    for cx, h, w in ((16, 12, 14), (32, 16, 18), (238, 14, 16), (256, 10, 12), (272, 16, 18)):
        objs.append(mushroom(cx, h, w))
    grass = [L((x, 0), (x + 2, 7)) for x in (44, 48, 226)]
    objs.append((U(*[g.buffer(1) for g in grass]), grass))
    return objs


def fst_feb():  # hedgehog
    spikes = []
    for k in range(13):
        a = math.pi * (0.12 + 0.76 * k / 12)
        spikes.append((104 + 18 * math.cos(a), 2 + 14 * math.sin(a)))
        a2 = math.pi * (0.12 + 0.76 * (k + 0.5) / 12)
        spikes.append((104 + 13 * math.cos(a2), 2 + 10 * math.sin(a2)))
    body = U(poly((86, 0), *spikes[::-1], (122, 0)), E(124, 5, 7, 5), R(88, G, 124, 1))
    det = [ring(C(126, 7, 0.9)), ring(C(131, 5, 1.2))]
    return [(body, det)]


def fst_mar():  # fox
    body = U(E(184, 16, 11, 16), R(175, G, 193, 4))
    head = U(poly((172, 34), (196, 34), (184, 22)), poly((173, 34), (175, 44), (180, 36)), poly((195, 34), (193, 44), (188, 36)))
    tail = U(E(200, 8, 12, 6))
    det = [L((178, 30), (180, 31)), L((188, 31), (190, 30)), ring(C(184, 24, 1)), L((180, 4), (180, 14)), L((188, 4), (188, 14)),
           L((206, 8), (212, 8)), L((176, 22), (184, 12), (192, 22))]
    return [(tail, []), (body, det[4:]), (head, det[:4])]


def fst_apr():  # rabbit on a log
    log = U(R(18, G, 66, 14), E(66, 7, 4, 7))
    ears = U(E(44, 44, 2.8, 8), E(50, 43, 2.8, 8))
    bun = U(E(46, 22, 9, 9), C(47, 33, 6.5), ears, C(37, 18, 3.5))
    det = [ring(E(66, 7, 2, 4)), L((22, 7), (40, 9)), ring(C(49, 34, 0.9)), L((51, 31), (54, 30)), L((51, 30), (54, 31))]
    return [(log, det[:2]), (bun, det[2:])]


def fst_may():  # ferns
    objs = []
    for cx, h, lean in ((226, 40, -10), (248, 46, 4), (270, 38, 12)):
        stem = L((cx, 0), (cx + lean * 0.5, h * 0.6), (cx + lean, h))
        leaves = [stem.buffer(1)]
        det = [stem]
        for k in range(1, 8):
            t = k / 8
            px, ph = cx + lean * t, h * t
            for sgn in (-1, 1):
                lf = L((px, ph), (px + sgn * 9 * (1 - t * 0.6), ph + 4))
                leaves.append(lf.buffer(1.8))
                det.append(lf)
        objs.append((U(*leaves), det))
    return objs


def fst_jun():  # owl on a stump
    stump = U(R(116, G, 146, 26), E(131, 26, 15, 3))
    owl = U(E(131, 40, 11, 14), poly((121, 50), (124, 58), (127, 52)), poly((141, 50), (138, 58), (135, 52)))
    det = [ring(C(126, 46, 4)), ring(C(136, 46, 4)), ring(C(126, 46, 1.2)), ring(C(136, 46, 1.2)), L((129, 42), (131, 39), (133, 42)),
           L((124, 34), (131, 30), (138, 34)), L((126, 28), (131, 26), (136, 28))]
    return [(stump, [ring(E(131, 26, 10, 1.8)), L((122, 6), (124, 20)), L((138, 4), (138, 18))]), (owl, det)]


def fst_jul():  # deer
    body = E(60, 34, 18, 9)
    legs = U(*[R(x - 1.6, G, x + 1.6, 30) for x in (46, 52, 68, 74)])
    neck = poly((70, 36), (78, 36), (84, 58), (78, 60))
    head = E(83, 60, 6, 4)
    ear = poly((79, 63), (74, 68), (80, 65))
    ant = U(*[ln.buffer(1) for ln in (L((82, 63), (80, 76), (76, 82)), L((80, 72), (86, 78)), L((84, 63), (90, 74), (94, 78)), L((89, 72), (88, 80)))])
    tail = E(42, 38, 3, 2)
    det = [ring(C(85, 61, 0.8)), ring(C(56, 36, 1.2)), ring(C(64, 32, 1.2))]
    return [(U(legs, tail), []), (U(body, neck, head, ear, ant), det)]


def fst_aug(): return round_tree(236, 96, 24, trunk_w=9)


def fst_sep():  # bear
    body = U(E(160, 26, 20, 26), R(144, G, 176, 6))
    head = U(C(160, 62, 13), C(150, 72, 5), C(170, 72, 5))
    det = [ring(C(150, 72, 2.4)), ring(C(170, 72, 2.4)), ring(C(155, 64, 1.2)), ring(C(165, 64, 1.2)), ring(E(160, 57, 5, 3.5)),
           ring(C(160, 58, 1.4)), ring(E(160, 24, 11, 14))]
    return [(body, det[-1:]), (head, det[:-1])]


def fst_oct():
    return pine(22, 1.6, sw=1.0) + pine(52, 1.9, sw=1.0)


def fst_nov():
    return pine(210, 2.0, sw=1.0) + pine(244, 2.15, sw=1.1) + pine(274, 1.85, sw=0.85)


def fst_dec():
    m = band([(3, 98), (50, 128), (90, 106), (140, 132), (190, 110), (240, 130), (285, 104)])
    moon = C(108, 134, 9).difference(C(113, 137, 7.5))
    caps = [L((40, 120), (50, 128), (60, 121)), L((130, 124), (140, 132), (150, 125)), L((230, 122), (240, 130), (250, 123))]
    return [(moon, []), (m, caps)]


FOREST = dict(id="forest", name="Forest",
              pieces=[fst_jan, fst_feb, fst_mar, fst_apr, fst_may, fst_jun, fst_jul, fst_aug, fst_sep, fst_oct, fst_nov, fst_dec],
              labels=["Mushrooms", "Hedgehog", "Fox", "Rabbit on a log", "Ferns", "Owl on a stump", "Deer", "Oak tree", "Bear",
                      "Pine pair", "Tall pines", "Mountains & moon"])


# ============================================================ SPACE
def craters(x0, x1, top):
    pts = [(x0 + i * (x1 - x0) / 10, top + 2 * math.sin(i * 1.7)) for i in range(11)]
    return band(pts)


def spc_jan():
    a = craters(3, 96, 10)
    b = craters(196, 285, 12)
    det = [ring(E(30, 5, 7, 2)), ring(E(70, 6, 5, 1.5)), ring(E(230, 6, 8, 2)), ring(E(266, 7, 5, 1.5))]
    return [(U(a, b), det)]


def spc_feb():  # rover
    body = R(96, 10, 132, 20)
    mast = U(R(126, 20, 128, 32), R(122, 32, 132, 36))
    panel = poly((96, 22), (118, 22), (116, 26), (98, 26))
    ant = U(R(102.4, 20, 103.6, 32), C(103, 33, 1.6))
    wheels = U(*[C(x, 5, 4.6) for x in (100, 114, 128)])
    det = [L((96, 15), (132, 15)), L((102, 22), (101, 26)), L((107, 22), (107, 26)), L((112, 22), (113, 26))]
    return [(R(96, G, 132, 2), []), (U(body, mast, panel, ant, *[R(x - 1, 5, x + 1, 10) for x in (100, 114, 128)]), det),
            (wheels, [ring(C(x, 5, 1.8)) for x in (100, 114, 128)])]


def spc_mar():  # astronaut
    pack = R(160, 18, 168, 36)
    body = U(poly((164, 16), (184, 16), (182, 36), (166, 36)), R(166, G, 172, 16), R(176, G, 182, 16))
    helmet = C(174, 44, 10)
    arms = U(LineString([P(166, 32), P(158, 22)]).buffer(2.6), LineString([P(182, 32), P(192, 42)]).buffer(2.6))
    flag = U(R(193, 30, 194.4, 62), R(194.4, 52, 210, 62))
    det = [ring(E(176, 45, 6.5, 5)), L((166, 26), (182, 26)), ring(C(174, 22, 2)), L((197, 54), (207, 60)), L((197, 60), (207, 54))]
    return [(pack, []), (U(body, arms, flag), det[1:3] + det[3:]), (helmet, det[:1])]


def spc_apr():  # satellite dish
    stand = U(R(246, G, 252, 24), poly((236, G), (262, G), (252, 10), (246, 10)))
    dish = poly(*[(249 + 20 * math.cos(a), 34 + 12 * math.sin(a)) for a in [math.pi * (0.95 + k / 16 * 1.1) for k in range(17)]])
    dish = dish.union(R(247, 22, 251, 34))
    feed = U(LineString([P(249, 34), P(256, 50)]).buffer(1), C(256, 51, 2.2))
    det = [L((232, 40), (266, 28))]
    return [(stand, []), (U(dish, feed), det)]


def spc_may():  # rocket on pad
    body = poly((38, 14), (56, 14), (56, 64), (47, 88), (38, 64))
    fins = U(poly((38, 14), (30, 6), (30, 22), (38, 30)), poly((56, 14), (64, 6), (64, 22), (56, 30)))
    pad = U(R(26, G, 68, 6), R(30, 6, 64, 9))
    flame = poly((42, 14), (52, 14), (47, 6))
    det = [ring(C(47, 52, 4.5)), ring(C(47, 52, 2.5)), L((38, 64), (56, 64)), L((38, 24), (56, 24)), L((47, 14), (47, 6))]
    return [(pad, [L((30, 6), (64, 6))]), (U(body, fins, flame), det)]


def spc_jun():  # lunar lander
    legs = U(*[ln.buffer(1.2) for ln in (L((116, 20), (106, 0)), L((156, 20), (166, 0)), L((126, 20), (122, 0)), L((146, 20), (150, 0)))],
             R(102, G, 110, 1), R(162, G, 170, 1))
    stage = poly((114, 20), (158, 20), (154, 34), (118, 34))
    cabin = poly((120, 34), (152, 34), (150, 52), (140, 58), (128, 58), (122, 52))
    ant = U(R(145.4, 58, 146.6, 66), C(146, 67, 2))
    det = [L((114, 26), (158, 26)), poly((130, 42), (142, 42), (140, 50), (132, 50)).exterior, L((124, 34), (124, 50))]
    return [(legs, []), (U(stage, cabin, ant), [LineString(det[1].coords) if hasattr(det[1], 'coords') else det[1], det[0], det[2]])]


def spc_jul():  # Earth rising over a ridge
    ridge = band([(190, 18), (220, 26), (250, 22), (282, 28)])
    earth = C(236, 54, 34)
    cont = [L((216, 64), (222, 74), (232, 72), (236, 62), (228, 54), (220, 58), (216, 64)),
            L((240, 40), (250, 48), (258, 44), (256, 34), (246, 30), (240, 40)), L((244, 74), (252, 80), (258, 74))]
    return [(earth, cont), (ridge, [L((196, 14), (210, 18))])]


def spc_aug():  # radio telescope
    tower = U(LineString([P(78, 0), P(90, 58)]).buffer(1.6), LineString([P(104, 0), P(92, 58)]).buffer(1.6),
              LineString([P(82, 20), P(100, 20)]).buffer(1), LineString([P(86, 40), P(96, 40)]).buffer(1), R(74, G, 108, 1))
    dish = poly(*[(91 + 28 * math.cos(a), 74 + 18 * math.sin(a)) for a in [math.pi * (0.95 + k / 18 * 1.1) for k in range(19)]])
    dish = dish.union(R(88, 56, 94, 74))
    feed = U(LineString([P(91, 74), P(91, 96)]).buffer(1), C(91, 97, 2.6))
    return [(tower, []), (U(dish, feed), [L((66, 82), (116, 82))])]


def spc_sep():  # Saturn
    planet = C(150, 78, 15)
    rings_ = E(150, 78, 30, 7).difference(E(150, 78, 22, 4.2))
    det = [L((137, 82), (163, 82)), L((136, 74), (164, 74))]
    return [(U(planet, rings_), det)]


def spc_oct():  # comet diving toward Earth
    head = C(228, 118, 6)
    tail = poly((223, 114), (233, 122), (230, 80), (222, 78))
    det = [L((226, 112), (225, 90)), L((231, 116), (229, 94))]
    return [(U(tail, head), det)]


def spc_nov():  # ringed moon/planet behind the rocket
    p = C(48, 108, 22)
    det = [ring(C(40, 112, 4)), ring(C(56, 100, 3)), ring(C(52, 118, 2.5)), L((30, 98), (66, 118))]
    return [(p, det)]


def spc_dec():  # moonscape horizon with stars
    hz = band([(3, 108), (30, 116), (60, 110), (100, 124), (130, 118), (170, 130), (210, 116), (250, 126), (285, 112)])
    stars = [star_shape(x, h, 3.5) for x, h in ((80, 128), (150, 134), (190, 138), (232, 134), (270, 128))]
    return [(U(*stars), []), (hz, [ring(E(100, 116, 6, 2)), ring(E(210, 110, 5, 1.6))])]


SPACE = dict(id="space", name="Space",
             pieces=[spc_jan, spc_feb, spc_mar, spc_apr, spc_may, spc_jun, spc_jul, spc_aug, spc_sep, spc_oct, spc_nov, spc_dec],
             labels=["Moon craters", "Rover", "Astronaut", "Satellite dish", "Rocket", "Lunar lander", "Earthrise", "Radio telescope",
                     "Saturn", "Comet", "Moon", "Starry horizon"])
