"""Childhood games theme: original scenes evoking classic game worlds (no licensed characters, logos or titles)."""
import math
from shapely.geometry import LineString
from kit import *
from retro import pix, sprite, pixel_text, ALIEN, rg_dec


def limb(*pts, w=2.4):
    return LineString([P(*p) for p in pts]).buffer(w, 8)


def fighter(x, s=1.0, face=1, kick=False):
    """Original martial artist in a fighting stance, x = hip centre."""
    def q(dx, dh): return (x + dx * s * face, dh * s)
    legs = U(limb(q(0, 22), q(-6, 11), q(-11, 0), w=2.6 * s), limb(q(0, 22), q(7, 11), q(10, 0), w=2.6 * s)) if not kick else \
        U(limb(q(0, 22), q(-5, 11), q(-8, 0), w=2.6 * s), limb(q(0, 22), q(10, 27), q(20, 30), w=2.6 * s))
    torso = limb(q(0, 22), q(1, 37), w=4 * s)
    arms = U(limb(q(1, 35), q(9, 31), q(17, 35), w=2.1 * s), limb(q(1, 35), q(4, 29), q(9, 36), w=2.1 * s))
    head = C(*q(2, 42.5), 4.2 * s)
    fists = U(C(*q(17.5, 35), 2.8 * s), C(*q(9.5, 36.5), 2.8 * s))
    feet = U(R(x - 15 * s, G, x + 15 * s, 1))
    det = [L(q(-2, 44), q(6, 44)), L(q(-2, 44), q(-6, 41)), L(q(-3, 23), q(4, 23))]  # headband + belt
    return [(feet, []), (U(legs, torso, arms, head, fists), det)]


# ------------------------------------------------------------------ pieces
def gm_jan():  # highway motorbike racer
    road = R(8, G, 112, 3)
    wheels = U(C(30, 9, 8), C(76, 9, 8))
    frame = poly((26, 12), (44, 20), (68, 22), (84, 14), (80, 10), (62, 12), (40, 10))
    tank = poly((46, 20), (62, 26), (68, 22))
    rider = U(limb((50, 27), (64, 37), w=4.2), C(70, 40, 5.5), limb((63, 36), (78, 26), w=2), limb((52, 25), (58, 15), (54, 12), w=2.6))
    det = [ring(C(30, 9, 3)), ring(C(76, 9, 3)), L((66, 42), (75, 41)), L((84, 14), (90, 18)),
           L((14, 1), (24, 1)), L((92, 1), (104, 1)), L((10, 16), (22, 16)), L((6, 22), (18, 22))]
    speed = U(limb((10, 16), (22, 16), w=1.2), limb((6, 22), (18, 22), w=1.2))
    return [(road, []), (U(wheels, frame, tank, rider, limb((80, 14), (90, 18), w=1.4)), det[:4]), (U(speed, R(4, 15, 26, 23)).buffer(0), det[6:]),
            ]


def gm_feb():  # island: skateboard, fruit, sand
    sand = poly((176, G), (280, G), (280, 6), (250, 10), (210, 9), (176, 5))
    board = U(R(190, 14, 228, 18).buffer(2), C(196, 11, 3.5), C(222, 11, 3.5))
    banana = LineString([P(242 + 10 * math.cos(a), 22 + 10 * math.sin(a)) for a in [math.radians(t) for t in range(200, 341, 10)]]).buffer(3.2, 8)
    apple = U(C(266, 18, 7), R(265.3, 24, 266.7, 30), E(270, 29, 4, 2))
    det = [ring(C(196, 11, 1.4)), ring(C(222, 11, 1.4)), L((192, 16), (226, 16)), L((262, 21), (264, 15))]
    return [(sand, [L((186, 3), (196, 3)), L((240, 5), (252, 5))]), (U(board, banana, apple, R(236, 6, 270, 12), R(192, 6, 224, 11)), det)]


def gm_mar():  # handheld console
    body = R(124, G, 162, 64).buffer(4).intersection(R(110, G, 180, 72))
    det = [rect_line(129, 34, 157, 59), L((131, 22), (139, 22)), L((135, 18), (135, 26)),
           ring(C(151, 23, 2.6)), ring(C(157, 19, 2.6)), L((138, 8), (142, 6)), L((144, 8), (148, 6))]
    det += [L((130, 38), (138, 46), (144, 40), (150, 50), (156, 38))]  # little mountains on screen
    det += [ring(C(150, 54, 2.4))]
    return [(body, det)]


def gm_apr():  # floating brick platforms with coins over a hill
    hill = U(E(54, 0, 46, 22), R(8, G, 100, 0))
    plat1 = R(14, 40, 50, 48)
    plat2 = R(58, 56, 90, 64)
    coins = U(*[E(x, h, 3.6, 4.8) for x, h in ((24, 52.6), (36, 52.6), (66, 68.6), (78, 68.6))])
    det = [L((14, 44), (50, 44)), L((58, 60), (90, 60))]
    det += vlines([23, 32, 41], 44, 48) + vlines([18.5, 27.5, 36.5, 45.5], 40, 44)
    det += vlines([66, 74, 82], 60, 64) + vlines([62, 70, 78, 86], 56, 60)
    det += [L((x, h - 2.5), (x, h + 2.5)) for x, h in ((24, 52.6), (36, 52.6), (66, 68.6), (78, 68.6))]
    det += [L((36, 10), (40, 13), (44, 10)), L((66, 8), (70, 11), (74, 8))]
    vines = U(limb((44, 18), (42, 30), (45, 41), w=1.4), limb((82, 14), (84, 34), (80, 57), w=1.4))
    return [(hill, det[-2:]), (U(plat1, plat2, coins, vines), det[:-2])]


def gm_may():  # big-top circus tent
    body = poly((188, G), (272, G), (272, 34), (230, 62), (188, 34))
    roof_edge = U(*[C(x, 34, 5.25) for x in range(193, 272, 10)])
    flag = U(R(229.3, 62, 230.7, 76), poly((230.7, 76), (242, 72), (230.7, 68)))
    det = [L((188, 34), (272, 34))] + [L((230, 62), (x, 34)) for x in (200, 215, 245, 260)]
    det += [L((222, 0), (222, 22), (230, 28), (238, 22), (238, 0))]
    det += vlines([200, 260], 0, 30)
    return [(U(body, roof_edge, flag), det)]


def gm_jun():  # street fight at dusk
    shapes, det = [], []
    for part in fighter(122, 1.15, 1) + fighter(176, 1.15, -1, kick=True):
        shapes.append(part[0]); det += part[1]
    lamp = U(R(148, G, 151, 52), limb((149.5, 52), (149.5, 57), (157, 59), w=1.5), poly((154, 59), (162, 59), (160, 55), (156, 55)))
    det += [L((155, 53), (157, 49)), L((159, 53), (161, 49))]
    return [(U(*shapes, lamp, R(104, G, 196, 2)), det)]


def gm_jul():  # stacked ice ledges + climber with hammer
    ledges = U(R(14, G, 96, 16), R(20, 16, 84, 34), R(28, 34, 90, 52), R(18, 52, 74, 70), R(30, 70, 70, 82))
    icicles = U(*[poly((x, h), (x + 4, h), (x + 2, h - 6)) for x, h in ((24, 16), (36, 34), (60, 34), (30, 52), (80, 52), (22, 70))])
    climber = U(limb((48, 82), (50, 90), w=3.4), C(51, 96, 4.4), limb((50, 89), (57, 94), w=1.8), limb((48, 83), (45, 82), w=1.8),
                limb((49, 83), (52, 82), w=1.8), E(51, 99.5, 4.6, 2.4))
    hammer = U(limb((57, 94), (61, 102), w=1.1), R(57, 101, 66, 104))
    det = [L((14, 16), (96, 16)), L((20, 34), (84, 34)), L((28, 52), (90, 52)), L((18, 70), (74, 70))]
    det += [L((26, 8), (34, 8)), L((60, 24), (70, 24)), L((40, 42), (50, 42)), L((30, 60), (42, 60)), L((40, 76), (60, 76))]
    det += [L((49, 97), (53, 97))]
    return [(U(ledges, icicles), det[:-1]), (U(climber, hammer), det[-1:])]


def gm_aug():  # jungle waterfall cliff, palm, lookout tower
    cliff = poly((196, G), (284, G), (284, 86), (270, 92), (254, 88), (244, 76), (232, 70), (220, 60), (206, 54), (196, 40))
    det = [L((236, 72), (236, 6)), L((250, 84), (250, 6)), L((242, 74), (242, 10)), L((246, 78), (246, 4))]
    det += [L((232, 6), (238, 2), (244, 6), (250, 2), (256, 6))]
    det += [L((206, 30), (216, 34)), L((262, 40), (272, 44)), L((270, 64), (280, 68))]
    tower = U(R(262, 92, 266, 108), R(274, 92, 278, 108), R(258, 106, 282, 110), poly((258, 110), (282, 110), (270, 120)))
    tdet = [L((264, 96), (276, 104)), L((276, 96), (264, 104))]
    return [(U(cliff, tower), det + tdet)] + palm(208, 76, lean=-6, s=0.9)


def gm_sep():  # desert palace with flying carpet and lamp
    base = R(96, G, 186, 44)
    dome_c = U(dome(141, 44, 22, pointed=0.5), R(124, 30, 158, 46))
    towers = U(R(98, 44, 108, 80), dome(103, 80, 6, pointed=0.6), R(174, 44, 184, 80), dome(179, 80, 6, pointed=0.6))
    fin = finial(141, 72, 10)
    fin = U(*[f for f in (fin if isinstance(fin, (list, tuple)) else [fin]) if hasattr(f, "area") and f.area > 0])
    carpet = poly((122, 84), (158, 88), (162, 84), (126, 80.5))
    det = [arch_line(141, 0, 14, 26), arch_line(113, 14, 6, 14), arch_line(169, 14, 6, 14), L((96, 44), (186, 44)),
           L((127, 83), (157, 86)), L((122, 84), (118, 80)), L((162, 84), (166, 80)),
           arch_line(103, 62, 3, 8), arch_line(179, 62, 3, 8)]
    return [(U(base, dome_c, towers, fin, carpet, R(140.2, 72, 141.8, 82)), det)]


def gm_oct():  # pirate ship in a rocky cove
    hull, hdet = boat(18, 2.2, sail=True, h0=6)
    rocks = poly((6, G), (116, G), (116, 18), (104, 30), (96, 22), (90, 10), (14, 8), (6, 20))
    flag = U(R(59.5, 107, 60.5, 116), poly((60.5, 116), (72, 113), (60.5, 110)))
    det = hdet + [waves_line(10, 90, 6), L((30, 20), (34, 20)), L((44, 20), (48, 20)), L((58, 20), (62, 20)),
                  ring(C(66, 113, 1.4))]
    return [(U(hull, rocks, flag), det)]


def gm_nov():  # arcade cabinet
    body = R(212, G, 266, 104)
    panel = poly((206, 44), (272, 44), (272, 50), (206, 54))
    marquee = R(206, 104, 272, 124)
    det = [rect_line(220, 60, 258, 96), L((206, 104), (272, 104)), rect_line(228, 10, 250, 28), L((236, 14), (242, 14))]
    areg = pix(ALIEN, 225.5, 90, 2.5)
    det += [ring(g) for g in getattr(areg['#'], 'geoms', [areg['#']])]
    det += pixel_text("PLAY", 239 - (4 * 6 * 1.8 - 1.8) / 2, 119, 1.8)
    det += [ring(C(220, 50, 2)), ring(C(256, 49, 2)), ring(C(264, 48, 2))]
    return [(U(body, panel, marquee), det)]


GAMES = dict(id="games", name="Childhood games",
             pieces=[gm_jan, gm_feb, gm_mar, gm_apr, gm_may, gm_jun, gm_jul, gm_aug, gm_sep, gm_oct, gm_nov, rg_dec],
             labels=["Highway racer", "Island skateboard", "Handheld console", "Brick platforms", "Circus big top", "Street fight",
                     "Ice climb", "Jungle waterfall", "Desert palace", "Pirate cove", "Arcade cabinet", "Pixel night sky"])


# ------------------------------------------------------------------ layout v2
from shapely import affinity


def xf(fn, mirror=False, s=1.0, sy=None, cx=144, dx=0):
    def g():
        out = []
        for shape, det in fn():
            def t(geo):
                geo = affinity.scale(geo, xfact=(-1 if mirror else 1) * s, yfact=sy or s, origin=(cx, T))
                return affinity.translate(geo, dx, 0)
            out.append((t(shape), [t(d) for d in det]))
        return out
    return g


def gm_bike():
    return gm_jan()[:2]


def gm_ship():
    hull, hdet = boat(6, 2.75, sail=True, h0=8)
    mx = 6 + 18.7 * 2.75
    rocks = poly((4, G), (112, G), (112, 16), (102, 26), (94, 18), (90, 10), (12, 10), (4, 22))
    flag = poly((mx + 0.6, 134), (mx + 11, 131), (mx + 0.6, 128))
    det = hdet + [waves_line(8, 92, 6), ring(C(mx + 4.5, 131, 1.2))] + [L((x, 22), (x + 4, 22)) for x in (24, 38, 52, 66)]
    return [(U(hull, rocks, flag), det)]


GAMES["pieces"] = [gm_feb, gm_bike, xf(gm_mar, s=0.8, cx=143), xf(gm_apr, mirror=True), xf(gm_may, mirror=True),
                   xf(gm_jun, s=1.3, cx=149, dx=-5), xf(gm_jul, mirror=True), xf(gm_aug, mirror=True, s=1.0, sy=0.8),
                   xf(gm_sep, s=1.2, cx=141), gm_nov, gm_ship, rg_dec]
GAMES["labels"] = ["Island skateboard", "Highway racer", "Handheld console", "Brick platforms", "Circus big top", "Street fight",
                   "Ice climb", "Jungle waterfall", "Desert palace", "Arcade cabinet", "Pirate cove", "Pixel night sky"]
