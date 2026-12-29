"""India city skyline themes. Each theme: 12 piece functions, front (Jan) -> back (Dec)."""
import math
from kit import *


# ============================================================ BENGALURU
def blr_jan():  # Cubbon Park benches and bushes
    b1, d1 = bench(12, 0.95)
    b2, d2 = bench(232, 0.95)
    return [(bush(58, 15, 26), [L((52, 9), (54, 12)), L((63, 11), (65, 14))]),
            (bush(212, 13, 20), []), (bush(272, 14, 20), []), (b1, d1), (b2, d2)]


def blr_feb(): return auto_rickshaw(86, 1.0)


def blr_mar(): return round_tree(142, 54, 14)


def blr_apr():
    s, d = train(184, 268, 0, hh=12, cars=2, track_h=22, pillars=[194, 226, 258])
    return [(s, d)]


def blr_may():  # Lalbagh Glass House
    base = R(14, G, 84, 20)
    vault = dome(49, 20, 24)
    wings = U(dome(22, 20, 9), dome(76, 20, 9))
    det = [arch_line(49, 0, 12, 16)] + [arch_line(x, 3, 6, 12) for x in (26, 36, 62, 72)]
    det += [L((49 + 24 * math.cos(a), 20 + 24 * math.sin(a)), (49, 20)) for a in [math.pi * k / 8 for k in range(1, 8)]]
    det += [L((25, 20), (73, 20)), ring(dome(49, 20, 12))]
    fin, ball = finial(49, 44, 5)
    return [(U(base, vault, wings, ball), det + fin)]


def blr_jun():  # Bangalore Palace (Tudor turrets)
    body = R(186, G, 278, 42)
    shapes, det = [body], windows(192, 272, 8, 36, 7, 2, gap=0.45)
    for cx in (190, 214, 250, 274):
        shapes.append(R(cx - 5, G, cx + 5, 58))
        shapes.append(poly((cx - 6, 58), (cx + 6, 58), (cx, 72)))
        for bx in (-4, 0, 4):
            shapes.append(R(cx + bx - 1.2, 58, cx + bx + 1.2, 61))
        det += [arch_line(cx, 44, 4, 9), L((cx - 5, 58), (cx + 5, 58))]
    shapes.append(poly((222, 42), (242, 42), (232, 62)))
    det += [L((186, 42), (278, 42)), arch_line(232, 0, 10, 14), ring(C(232, 50, 3))]
    return [(U(*shapes), det)]


def blr_jul():  # Bull Temple gopuram
    s, d = gopuram(110, 30, 92, tiers=6)
    return [(s, d)]


def blr_aug():  # Vidhana Soudha
    body = R(124, G, 232, 58)
    drum = R(156, 58, 196, 70)
    cdome = dome(176, 70, 17, pointed=6)
    small = [dome(x, 58, 6, pointed=2) for x in (134, 222)]
    pedi = poly((158, 58), (194, 58), (176, 66))
    fin, ball = finial(176, 93, 6)
    det = vlines([150 + 8 * i for i in range(8)], 10, 52) + hlines(124, 232, [10, 52, 58])
    det += windows(127, 147, 14, 48, 2, 3) + windows(208, 229, 14, 48, 2, 3)
    det += [L((156, 70), (196, 70)), arch_line(176, 72, 6, 10)] + [ring(C(x, 64, 1.5)) for x in (162, 170, 182, 190)]
    det += [L((158, 58), (176, 66), (194, 58))]
    return [(U(body, drum, cdome, *small, pedi, ball), det + fin)]


def blr_sep():  # tech park towers
    shapes, det = [], []
    for x0, x1, h, nx, ny in ((10, 28, 72, 2, 7), (31, 53, 94, 3, 9), (56, 72, 80, 2, 8)):
        s, d = building(x0, x1, h, nx, ny, wh0=4)
        shapes.append(s); det += d
    det += [L((31, 94), (42, 100), (53, 94))]
    shapes.append(poly((31, 94), (42, 100), (53, 94)))
    return [(U(*shapes), det)]


def blr_oct():  # UB City tower with crown spire
    body = poly((82, G), (102, G), (101, 112), (83, 112))
    crown = poly((80, 112), (104, 112), (100, 120), (84, 120))
    spire = poly((88, 120), (96, 120), (92, 138))
    det = windows(85, 99, 6, 108, 2, 12, gap=0.4) + [L((80, 112), (104, 112)), L((84, 120), (100, 120))]
    return [(U(body, crown, spire), det)]


def blr_nov():  # World Trade Center towers
    t1 = poly((234, G), (252, G), (252, 116), (243, 124), (234, 116))
    t2 = R(254, G, 272, 100)
    det = windows(237, 249, 6, 110, 2, 12, gap=0.4) + windows(257, 269, 6, 94, 2, 10, gap=0.4)
    det += [L((243, 124), (243, 132))]
    return [(U(t1, t2, R(242.4, 120, 243.6, 132)), det)]


def blr_dec():  # Nandi Hills sunrise
    pts = [(3, G), (3, 92), (40, 108), (70, 100), (115, 118), (150, 104), (195, 122), (230, 106), (285, 116), (285, G)]
    hills = poly(*pts)
    s, rays, rshape = sun(196, 122, 9, r1=12, r2=16)
    det = [L((95, 110), (115, 118), (135, 111)), L((175, 113), (195, 122), (215, 114))]
    return [(s, []), (rshape, []), (None, rays), (hills, det)]


BENGALURU = dict(id="bengaluru", name="Bengaluru",
                 pieces=[blr_jan, blr_feb, blr_mar, blr_apr, blr_may, blr_jun, blr_jul, blr_aug, blr_sep, blr_oct, blr_nov, blr_dec],
                 labels=["Cubbon Park benches", "Auto-rickshaw", "Rain tree", "Namma Metro", "Lalbagh Glass House", "Bangalore Palace",
                         "Bull Temple gopuram", "Vidhana Soudha", "Tech park towers", "UB City", "World Trade Center", "Nandi Hills sunrise"])


def railing(x0, x1, h=13, step=11):
    shapes, det = [R(x0, h - 1.5, x1, h), R(x0, 4, x1, 5.5)], []
    xs = [x0 + 1.5 + i * step for i in range(int((x1 - x0 - 3) / step) + 1)]
    for x in xs:
        shapes.append(R(x - 1.2, G, x + 1.2, h))
        shapes.append(C(x, h + 1.5, 1.9))
    return U(*shapes), det


def skyline_band(spec, h_base=0):
    """Distant skyline: list of (x0, x1, h) rectangles merged into one band."""
    shapes, det = [], []
    for x0, x1, h in spec:
        shapes.append(R(x0, G, x1, h))
        if x1 - x0 > 10:
            det += windows(x0 + 2, x1 - 2, h - 18, h - 4, max(1, int((x1 - x0) / 7)), 2, gap=0.45)
    return U(*shapes), det


# ============================================================ MUMBAI
def bom_jan():
    a, _ = railing(6, 100)
    b, _ = railing(200, 282)
    return [(a, []), (b, [])]


def bom_feb(): return car(92, 1.0, taxi=True)


def bom_mar(): return palm(170, 62, lean=-7)


def bom_apr(): return double_decker(214, 0.92)


def bom_may():  # Gateway of India
    body = R(22, G, 88, 46)
    turrets = [R(cx - 3.5, 46, cx + 3.5, 60) for cx in (26, 41, 69, 84)]
    caps = [dome(cx, 60, 4.5, pointed=3) for cx in (26, 41, 69, 84)]
    parapet = R(34, 46, 76, 52)
    det = [arch_line(55, 0, 20, 36), arch_line(30, 4, 7, 18), arch_line(80, 4, 7, 18), L((22, 40), (88, 40)),
           L((34, 52), (76, 52))] + [arch_line(x, 26, 4, 8) for x in (30, 80)] + windows(46, 64, 41, 45, 4, 1, gap=0.4)
    return [(U(body, parapet, *turrets, *caps), det)]


def bom_jun():  # Taj Mahal Palace hotel
    body = R(188, G, 282, 58)
    cdome = dome(235, 58, 14, pointed=6)
    side = [dome(x, 58, 6, pointed=3) for x in (194, 276)]
    fin, ball = finial(235, 78, 4)
    det = windows(192, 278, 6, 54, 8, 4, gap=0.45) + [L((188, 58), (282, 58)), L((222, 66), (248, 66))]
    return [(U(body, cdome, *side, ball), det + fin)]


def bom_jul():  # Bandra-Worli Sea Link
    deck = R(92, 18, 196, 22)
    pylon = poly((134, G), (140, 104), (146, G), (142.5, G), (140, 60), (137.5, G))
    cables, cs = [], []
    for x in (100, 113, 126, 154, 167, 180, 192):
        ln = L((140, 96 - abs(x - 140) * 0.25), (x, 22))
        cables.append(ln); cs.append(ln.buffer(0.9))
    piers = [R(x - 2, G, x + 2, 18) for x in (100, 120, 160, 186)]
    return [(U(deck, *piers, *cs), []), (None, cables), (pylon, [L((140, 60), (140, 100))])]


def bom_aug():  # Rajabai clock tower
    body = poly((60, G), (80, G), (78, 92), (62, 92))
    stage = R(61, 92, 79, 104)
    spire = poly((60, 104), (80, 104), (70, 128))
    pins = [R(x - 0.9, 104, x + 0.9, 112) for x in (61.5, 78.5)]
    det = [ring(C(70, 98, 4)), L((70, 98), (70, 100.5)), L((70, 98), (72, 98))] + [arch_line(70, y, 5, 10) for y in (12, 34, 56, 74)]
    det += hlines(61, 79, [30, 52, 72, 92, 104])
    return [(U(body, stage, spire, *pins, R(69.4, 128, 70.6, 134)), det)]


def bom_sep():  # CST (Victoria Terminus)
    body = R(152, G, 232, 62)
    drum = R(178, 62, 202, 74)
    cdome = dome(190, 74, 13, pointed=8)
    fin, ball = finial(190, 95, 5)
    towers = [R(x - 4, 62, x + 4, 76) for x in (156, 228)]
    tcaps = [dome(x, 76, 5, pointed=4) for x in (156, 228)]
    det = windows(160, 224, 8, 56, 6, 3, gap=0.5) + [arch_line(190, 0, 12, 22), L((152, 62), (232, 62))]
    return [(U(body, drum, cdome, *towers, *tcaps, ball), det + fin)]


def bom_oct():  # high-rise cluster
    shapes, det = [], []
    for x0, x1, h, nx, ny in ((4, 20, 98, 2, 10), (22, 40, 126, 2, 13), (42, 56, 88, 2, 9)):
        s, d = building(x0, x1, h, nx, ny, wh0=4)
        shapes.append(s); det += d
    shapes.append(R(30.4, 126, 31.6, 134))
    return [(U(*shapes), det + [L((31, 126), (31, 134))])]


def bom_nov():  # Antilia-style stacked tower
    shapes, det = [], []
    h = 0
    for i, (dx, hh) in enumerate([(0, 22), (4, 18), (-3, 20), (5, 18), (0, 22), (-4, 20)]):
        x0, x1 = 244 + dx, 274 + dx
        shapes.append(R(x0, G if i == 0 else h, x1, h + hh))
        det += hlines(x0, x1, [h + hh * 0.5]) + [L((x0, h + hh), (x1, h + hh))]
        h += hh
    return [(U(*shapes), det)]


def bom_dec():  # distant skyline at sunset
    band, det = skyline_band([(3, 30, 92), (30, 52, 108), (52, 80, 96), (80, 104, 118), (104, 130, 100), (130, 152, 112),
                              (152, 180, 104), (180, 206, 122), (206, 232, 106), (232, 260, 114), (260, 285, 98)])
    s, rays, rs = sun(118, 124, 8, r1=11, r2=15)
    return [(s, []), (rs, []), (None, rays), (band, det)]


MUMBAI = dict(id="mumbai", name="Mumbai",
              pieces=[bom_jan, bom_feb, bom_mar, bom_apr, bom_may, bom_jun, bom_jul, bom_aug, bom_sep, bom_oct, bom_nov, bom_dec],
              labels=["Marine Drive railing", "Kaali-peeli taxi", "Coconut palm", "BEST double-decker", "Gateway of India", "Taj Mahal Palace",
                      "Bandra-Worli Sea Link", "Rajabai Clock Tower", "CST", "High-rises", "Stacked tower", "Sunset skyline"])


# ============================================================ DELHI
def hedge(x0, x1, h):
    n = max(2, int((x1 - x0) / 14))
    w = (x1 - x0) / n
    shapes = [R(x0, G, x1, h - 3)] + [E(x0 + w * (i + .5), h - 3, w / 2, 3.5) for i in range(n)]
    return U(*shapes), [L((x0 + w * i, 0), (x0 + w * i, h - 4)) for i in range(1, n)]


def del_jan():
    a, da = hedge(8, 70, 13)
    b, db = hedge(212, 280, 13)
    return [(a, da), (b, db)]


def del_feb():  # cycle rickshaw
    x = 84
    frame = U(LineString([P(x + 8, 6), P(x + 22, 18), P(x + 38, 6)]).buffer(1.2), LineString([P(x + 22, 18), P(x + 34, 22)]).buffer(1.2),
              LineString([P(x + 38, 6), P(x + 36, 26)]).buffer(1.2), R(x + 2, 16, x + 22, 20), R(x + 4, 20, x + 20, 26))
    hood = poly((x + 2, 26), (x + 4, 40), (x + 18, 40), (x + 22, 26))
    wheels = U(C(x + 8, 6, 6), C(x + 38, 6, 5))
    det = [L((x + 6, 30), (x + 18, 30)), L((x + 5, 35), (x + 19, 35)), L((x + 33, 23), (x + 37, 24))]
    return [(R(x + 4, G, x + 42, 1), []), (U(frame, hood), det),
            (wheels, [ring(C(x + 8, 6, 2)), ring(C(x + 38, 6, 1.8))] + [L((x + 8 + 5.5 * math.cos(a), 6 + 5.5 * math.sin(a)), (x + 8, 6)) for a in [k * math.pi / 3 for k in range(6)]])]


def del_mar(): return round_tree(48, 58, 15)


def del_apr():
    s, d = train(188, 272, 0, hh=12, cars=2, track_h=24, pillars=[198, 230, 262])
    return [(s, d)]


def del_may():  # India Gate
    body = R(120, G, 170, 68)
    cornice = R(116, 68, 174, 74)
    attic = R(124, 74, 166, 82)
    top = dome(145, 82, 9)
    det = [arch_line(145, 0, 22, 52), L((116, 68), (174, 68)), L((124, 74), (166, 74)), L((134, 78), (156, 78))]
    det += vlines([124, 166], 0, 68) + [arch_line(129, 56, 4, 8), arch_line(161, 56, 4, 8)]
    return [(U(body, cornice, attic, top), det)]


def del_jun():  # Lotus Temple
    shapes, det = [], []
    cx, base = 234, 14
    shapes.append(R(190, G, 278, base))
    for i, (w, h) in enumerate([(44, 34), (32, 48), (18, 60)]):
        for side in (-1, 1):
            shapes.append(poly((cx, base), (cx + side * w, base), (cx + side * w * 0.9, base + h * 0.45), (cx + side * w * 0.35, base + h)))
            det.append(L((cx, base), (cx + side * w * 0.9, base + h * 0.45)))
    shapes.append(poly((cx - 9, base), (cx, base + 64), (cx + 9, base)))
    det += [L((cx - 9, base), (cx, base + 64), (cx + 9, base))] + hlines(190, 278, [base])
    return [(U(*shapes), det)]


def del_jul():  # Jama Masjid
    base = R(18, G, 82, 44)
    domes = [dome(50, 44, 15, pointed=10), dome(30, 44, 8, pointed=6), dome(70, 44, 8, pointed=6)]
    fins = [finial(50, 69, 5), finial(30, 58, 4), finial(70, 58, 4)]
    m1, d1 = minaret(12, 86, 5)
    m2, d2 = minaret(88, 86, 5)
    det = [arch_line(50, 0, 16, 30)] + [arch_line(x, 4, 7, 18) for x in (28, 72)] + [L((18, 38), (82, 38))]
    det += [L((50 - 15 + 3, 50), (50 + 15 - 3, 50))]
    return [(U(base, *domes, m1, m2, *[f[1] for f in fins]), det + d1 + d2 + sum([f[0] for f in fins], []))]


def del_aug():  # Red Fort, Lahori Gate
    body = R(166, G, 234, 62)
    merl = [R(x, 62, x + 3, 66) for x in range(168, 232, 6)]
    chh = []
    for cx in (176, 200, 224):
        chh += [R(cx - 5, 62, cx - 3.5, 76), R(cx + 3.5, 62, cx + 5, 76), R(cx - 6, 76, cx + 6, 78), dome(cx, 78, 6, pointed=5)]
    big = dome(200, 78, 8, pointed=7)
    det = [arch_line(200, 0, 16, 34), L((166, 54), (234, 54))] + [arch_line(x, 20, 6, 14) for x in (178, 222)]
    return [(U(body, *merl, *chh, big), det)]


def del_sep():  # Humayun's Tomb
    plat = R(66, G, 134, 38)
    drum = R(84, 38, 116, 58)
    d = dome(100, 58, 20, pointed=10)
    chh = [dome(x, 38, 5, pointed=4) for x in (72, 128)] + [R(x - 4, 38, x + 4, 40) for x in (72, 128)]
    fin, ball = finial(100, 88, 6)
    det = [arch_line(100, 6, 14, 26)] + [arch_line(x, 8, 6, 14) for x in (76, 124)] + windows(70, 130, 2, 6, 6, 1, gap=0.5)
    det += [L((84, 50), (116, 50))]
    return [(U(plat, drum, d, *chh, ball), det + fin)]


def del_oct():  # Rashtrapati Bhavan
    body = R(118, G, 202, 84)
    drum = R(142, 84, 178, 100)
    d = E(160, 100, 19, 19).intersection(R(130, 100, 190, 130))
    top = R(158, 118, 162, 126)
    det = vlines([128 + 8 * i for i in range(10)], 8, 76) + [L((118, 76), (202, 76)), L((142, 92), (178, 92)), L((118, 84), (202, 84))]
    return [(U(body, drum, d, top), det)]


def del_nov():  # Qutub Minar
    shapes, det = [], []
    tiers = [(18, 26, 0, 44), (16, 22, 44, 76), (14, 19, 76, 102), (12, 16, 102, 122), (10, 13, 122, 134)]
    cx = 40
    for wb, wt, h0, h1 in tiers:
        shapes.append(poly((cx - wb / 2, h0 if h0 else G), (cx + wb / 2, h0 if h0 else G), (cx + wt / 2 - 3, h1), (cx - wt / 2 + 3, h1)))
        shapes.append(R(cx - wt / 2 + 1, h1 - 1, cx + wt / 2 - 1, h1 + 1.5))
        det += [L((cx - wt / 2 + 1, h1), (cx + wt / 2 - 1, h1))] + [L((cx + k, h0 + 2), (cx + k * 0.8, h1 - 2)) for k in (-4, 0, 4)]
    shapes.append(dome(cx, 135, 4))
    return [(U(*shapes), det)]


def del_dec():  # skyline with kites
    band, det = skyline_band([(3, 26, 96), (26, 60, 106), (60, 92, 100), (92, 118, 114), (118, 150, 104), (150, 176, 118),
                              (176, 206, 108), (206, 238, 120), (238, 262, 104), (262, 285, 112)])
    kites, kdet = [], []
    for kx, kh, sx, sh in ((112, 132, 104, 114), (226, 136, 220, 120)):
        kites.append(poly((kx, kh + 7), (kx + 6, kh), (kx, kh - 7), (kx - 6, kh)))
        kdet += [L((kx, kh + 7), (kx, kh - 7)), L((kx - 6, kh), (kx + 6, kh))]
        st = L((kx, kh - 7), ((kx + sx) / 2 - 3, (kh + sh) / 2), (sx, sh))
        kdet.append(st); kites.append(st.buffer(1.4))
    return [(U(*kites), kdet), (band, det)]


DELHI = dict(id="delhi", name="Delhi",
             pieces=[del_jan, del_feb, del_mar, del_apr, del_may, del_jun, del_jul, del_aug, del_sep, del_oct, del_nov, del_dec],
             labels=["Mughal garden hedges", "Cycle rickshaw", "Neem tree", "Delhi Metro", "India Gate", "Lotus Temple", "Jama Masjid",
                     "Red Fort", "Humayun's Tomb", "Rashtrapati Bhavan", "Qutub Minar", "Kites over the city"])


# ============================================================ HYDERABAD
def hyd_jan():
    w1 = wave_band(3, 118, 9, amp=2.5)
    w2 = wave_band(192, 285, 9, amp=2.5)
    b, bd = boat(18, 0.8, h0=6)
    return [(U(w1, w2), [waves_line(10, 110, 4, 1.5, 12), waves_line(198, 280, 4, 1.5, 12)]), (b, bd)]


def hyd_feb():  # Irani chai: cup, saucer and kettle
    cup = poly((222, 6), (240, 6), (243, 24), (219, 24))
    handle = ring(C(244, 16, 5)).buffer(1.6)
    saucer = E(231, 4, 15, 3)
    kettle = U(E(262, 14, 11, 10), R(256, 23, 268, 26), C(262, 28, 2), LineString([P(252, 12), P(244, 22)]).buffer(2))
    steam = [L((227, 28), (229, 33), (227, 38)), L((235, 28), (237, 33), (235, 38))]
    return [(R(218, G, 272, 3), []), (U(cup, handle, saucer, kettle, *[s.buffer(1.4) for s in steam]),
                                        steam + [L((219, 20), (243, 20)), ring(C(262, 14, 4))])]


def hyd_mar(): return round_tree(74, 58, 16)


def hyd_apr():
    s, d = train(110, 194, 0, hh=12, cars=2, track_h=26, pillars=[120, 152, 184])
    return [(s, d)]


def hyd_may():  # Buddha statue in Hussain Sagar
    ped = U(R(18, G, 44, 12), R(22, 12, 40, 22))
    robe = poly((24, 22), (38, 22), (36, 52), (33, 60), (29, 60), (26, 52))
    head = U(C(31, 64, 4), C(31, 69, 2))
    halo = ring(C(31, 64, 7))
    det = [L((28, 26), (30, 50)), L((34, 26), (32, 50)), L((24, 22), (38, 22)), L((26, 46), (36, 40))]
    return [(U(ped, robe, head, C(31, 64, 7.8)), det + [halo, ring(C(31, 64, 4))])]


def hyd_jun():  # Birla Mandir (shikhara)
    def shikhara(cx, w, h, h0=0):
        pts = []
        for k in range(13):
            t = k / 12
            pts.append((cx - w / 2 * (1 - t ** 1.6), h0 + h * t))
        right = [(2 * cx - x, y) for x, y in pts[::-1]]
        return poly(*pts, *right)
    base = R(198, G, 278, 26)
    main = shikhara(238, 34, 56, 26)
    side = [shikhara(212, 18, 30, 26), shikhara(264, 18, 30, 26)]
    fin, ball = finial(238, 82, 5)
    det = [arch_line(238, 0, 12, 20)] + [arch_line(x, 4, 6, 14) for x in (212, 264)] + hlines(198, 278, [26])
    det += [L((238 - 17 * (1 - t ** 1.6), 26 + 56 * t), (238 + 17 * (1 - t ** 1.6), 26 + 56 * t)) for t in (0.25, 0.5, 0.75)]
    return [(U(base, main, *side, ball), det + fin)]


def hyd_jul():  # Golconda fort on its hill
    hill = poly((60, G), (60, 30), (90, 50), (120, 56), (150, 40), (160, 30), (160, G))
    wall = U(R(86, 44, 132, 64), *[R(x, 64, x + 4, 68) for x in range(86, 130, 8)])
    bara = U(R(102, 64, 118, 76), R(100, 76, 120, 79))
    det = [L((60, 30), (90, 50), (120, 56), (150, 40))] + [arch_line(x, 64, 3, 8) for x in (105, 110, 115)] + [arch_line(109, 44, 8, 14)]
    return [(U(hill, wall, bara), det)]


def hyd_aug():  # Charminar
    body = R(126, G, 174, 64)
    gallery = R(124, 64, 176, 74)
    mins = []
    det = [arch_line(150, 0, 22, 46), L((124, 64), (176, 64)), L((124, 74), (176, 74))]
    for cx in (124, 176):
        mins += [R(cx - 4.5, G, cx + 4.5, 98), dome(cx, 98, 5.5, pointed=6), R(cx - 6, 72, cx + 6, 75), R(cx - 6, 88, cx + 6, 91)]
        det += [L((cx - 6, 73.5), (cx + 6, 73.5)), L((cx - 6, 89.5), (cx + 6, 89.5)), L((cx, 104), (cx, 112))]
        mins.append(R(cx - 0.6, 104, cx + 0.6, 112))
    det += [arch_line(x, 66, 4, 7) for x in (134, 142, 150, 158, 166)]
    small = [dome(x, 74, 3, pointed=2) for x in (138, 162)]
    return [(U(body, gallery, *mins, *small), det)]


def hyd_sep():  # Qutb Shahi tomb
    base = R(10, G, 62, 52)
    drum = R(20, 52, 52, 60)
    d = dome(36, 60, 16, pointed=8)
    fin, ball = finial(36, 84, 6)
    det = [arch_line(36, 0, 14, 30)] + [arch_line(x, 8, 7, 20) for x in (18, 54)] + hlines(10, 62, [44, 52]) + [L((20, 60), (52, 60))]
    return [(U(base, drum, d, ball), det + fin)]


def hyd_oct():  # Cyber Towers (HITEC City)
    body = poly((238, G), (282, G), (282, 104), (274, 112), (246, 112), (238, 104))
    det = [L((238, 104), (282, 104))] + [waves_line(240, 280, y, 0, 40) for y in range(10, 100, 9)] + vlines([252, 268], 0, 104)
    return [(body, det)]


def hyd_nov():  # IT towers
    shapes, det = [], []
    for x0, x1, h, nx, ny in ((184, 204, 112, 2, 11), (206, 230, 128, 3, 13)):
        s, d = building(x0, x1, h, nx, ny, wh0=4)
        shapes.append(s); det += d
    shapes.append(poly((206, 128), (218, 136), (230, 128)))
    return [(U(*shapes), det + [L((206, 128), (218, 136), (230, 128))])]


def hyd_dec():
    band, det = skyline_band([(3, 28, 94), (28, 56, 104), (56, 84, 112), (84, 110, 100), (110, 134, 118), (134, 160, 104),
                              (160, 186, 120), (186, 214, 106), (214, 238, 116), (238, 262, 122), (262, 285, 100)])
    s, rays, rs = sun(96, 126, 8, r1=11, r2=15)
    return [(s, []), (rs, []), (None, rays), (band, det)]


HYDERABAD = dict(id="hyderabad", name="Hyderabad",
                 pieces=[hyd_jan, hyd_feb, hyd_mar, hyd_apr, hyd_may, hyd_jun, hyd_jul, hyd_aug, hyd_sep, hyd_oct, hyd_nov, hyd_dec],
                 labels=["Hussain Sagar boat", "Irani chai", "Banyan tree", "Hyderabad Metro", "Buddha statue", "Birla Mandir",
                         "Golconda Fort", "Charminar", "Qutb Shahi tomb", "Cyber Towers", "IT towers", "City skyline"])


# ============================================================ CHENNAI
def maa_jan():
    sand = poly((3, G), (3, 6), (30, 10), (60, 7), (95, 10), (110, 6), (110, G))
    shells = [ring(C(30, 4, 2)), L((60, 2), (62, 5), (64, 2)), ring(C(88, 4, 1.6))]
    b, bd = boat(210, 0.9)
    return [(U(sand), shells), (U(b, R(212, G, 244, 3)), bd)]


def maa_feb(): return auto_rickshaw(118, 1.0)


def maa_mar(): return palm(62, 64, lean=8)


def maa_apr():
    s, d = train(182, 278, 0, hh=12, cars=2, track_h=22, pillars=[192, 230, 268])
    return [(s, d)]


def maa_may():  # Marina lighthouse
    body = poly((22, G), (40, G), (36, 80), (26, 80))
    lantern = U(R(24, 80, 38, 84), R(26, 84, 36, 92), dome(31, 92, 6), R(30.4, 98, 31.6, 102))
    det = hlines(23, 39, [16, 32, 48, 64]) + [L((24, 84), (38, 84)), L((26, 88), (36, 88)), arch_line(31, 0, 6, 10)]
    return [(U(body, lantern), det)]


def maa_jun():  # Santhome Basilica
    nave = poly((200, G), (262, G), (262, 40), (231, 52), (200, 40))
    tower = R(206, 40, 222, 70)
    spire = poly((205, 70), (223, 70), (214, 104))
    cross = U(R(213.3, 104, 214.7, 114), R(210, 109, 218, 110.5))
    det = [arch_line(240, 0, 10, 22), arch_line(214, 46, 6, 14), L((200, 40), (231, 52), (262, 40))] + [arch_line(x, 8, 5, 14) for x in (226, 254)]
    return [(U(nave, tower, spire, cross), det)]


def maa_jul():
    s, d = gopuram(104, 36, 112, tiers=7)
    return [(s, d)]


def maa_aug():  # Chennai Central
    body = R(140, G, 202, 52)
    tower = R(162, 52, 180, 92)
    cap = dome(171, 92, 10, pointed=10)
    turrets = [R(x - 3.5, 52, x + 3.5, 66) for x in (144, 198)] + [dome(x, 66, 4.5, pointed=4) for x in (144, 198)]
    fin, ball = finial(171, 112, 4)
    det = [ring(C(171, 80, 5)), L((171, 80), (171, 83.5)), L((171, 80), (173.5, 80))] + [arch_line(x, 0, 7, 20) for x in (150, 160, 182, 192)]
    det += [L((140, 52), (202, 52)), arch_line(171, 56, 6, 14)]
    return [(U(body, tower, cap, *turrets, ball), det + fin)]


def maa_sep():  # LIC building
    body = R(244, G, 274, 118)
    top = R(248, 118, 270, 124)
    det = windows(247, 271, 4, 114, 3, 14, gap=0.4) + [L((248, 118), (270, 118))]
    return [(U(body, top, R(258.4, 124, 259.6, 132)), det)]


def maa_oct():  # Ripon Building
    body = R(36, G, 92, 58)
    tower = R(56, 58, 72, 94)
    cap = poly((54, 94), (74, 94), (64, 108))
    det = windows(40, 88, 6, 52, 6, 3, gap=0.5) + [ring(C(64, 84, 5)), L((64, 84), (64, 87)), L((54, 94), (74, 94)), L((36, 58), (92, 58))]
    return [(U(body, tower, cap, R(63.4, 108, 64.6, 114)), det)]


def maa_nov():  # OMR IT towers
    shapes, det = [], []
    for x0, x1, h, nx, ny in ((196, 216, 112, 2, 11), (218, 240, 130, 2, 13)):
        s, d = building(x0, x1, h, nx, ny, wh0=4)
        shapes.append(s); det += d
    return [(U(*shapes), det)]


def maa_dec():  # sunrise over the Bay of Bengal
    sea = wave_band(3, 285, 96, amp=3, period=22)
    s, rays, rs = sun(150, 110, 13, r1=16, r2=22)
    det = [waves_line(10, 280, 88, 2, 18), waves_line(20, 270, 80, 2, 18)]
    clouds = [cloud(60, 118, 0.8), cloud(240, 120, 0.8)]
    return [(s, []), (rs, []), (None, rays), (sea, det), (U(*clouds), [])]


CHENNAI = dict(id="chennai", name="Chennai",
               pieces=[maa_jan, maa_feb, maa_mar, maa_apr, maa_may, maa_jun, maa_jul, maa_aug, maa_sep, maa_oct, maa_nov, maa_dec],
               labels=["Marina beach", "Auto-rickshaw", "Coconut palm", "MRTS train", "Marina lighthouse", "Santhome Basilica",
                       "Kapaleeshwarar gopuram", "Chennai Central", "LIC Building", "Ripon Building", "OMR IT towers", "Bay of Bengal sunrise"])
