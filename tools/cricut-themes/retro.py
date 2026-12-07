"""Retro video games theme: original pixel-art sprites (no licensed characters). Front (Jan) -> back (Dec)."""
import math
from kit import *

FONT5 = {  # 5x5 pixel font (original)
    'H': ["#...#", "#...#", "#####", "#...#", "#...#"],
    'I': ["#####", "..#..", "..#..", "..#..", "#####"],
    'S': [".####", "#....", ".###.", "....#", "####."],
    'C': [".####", "#....", "#....", "#....", ".####"],
    'O': [".###.", "#...#", "#...#", "#...#", ".###."],
    'R': ["####.", "#...#", "####.", "#..#.", "#...#"],
    'E': ["#####", "#....", "####.", "#....", "#####"],
    '-': [".....", ".....", ".###.", ".....", "....."],
    ' ': [".....", ".....", ".....", ".....", "....."],
}


def pix(rows, x0, top, s):
    """Pixel sprite: rows top->bottom. Returns {char: union of its cells} in kit coords."""
    regions = {}
    n = len(rows)
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch == '.':
                continue
            h1 = top - r * s
            regions.setdefault(ch, []).append(R(x0 + c * s, h1 - s, x0 + (c + 1) * s, h1))
    return {k: U(*v) for k, v in regions.items()}


def sprite(rows, x0, top, s, extend_to_ground=None):
    reg = pix(rows, x0, top, s)
    shape = U(*reg.values())
    if extend_to_ground:
        a, b = extend_to_ground
        shape = U(shape, R(a, G, b, top - len(rows) * s + 0.1))
    det = []
    for ch, g in reg.items():
        if ch == '#':
            continue
        for part in getattr(g, "geoms", [g]):
            det.append(ring(part))
    return shape, det


def pixel_text(text, x0, h_top, s):
    lines = []
    x = x0
    for ch in text:
        glyph = FONT5.get(ch, FONT5[' '])
        reg = pix(glyph, x, h_top, s)
        for g in reg.values():
            for part in getattr(g, "geoms", [g]):
                lines.append(ring(part))
        x += 6 * s
    return lines


def text_width(text, s): return len(text) * 6 * s - s


# ------------------------------------------------------------------ pieces
def rg_jan():  # brick ground blocks with coins
    objs = []
    for x0, x1 in ((6, 94), (196, 282)):
        bricks = R(x0, G, x1, 12)
        det = [L((x0, 6), (x1, 6))]
        for x in range(int(x0) + 11, int(x1), 11):
            det.append(L((x, 6), (x, 12)))
            det.append(L((x - 5.5, 0), (x - 5.5, 6)))
        objs.append((bricks, det))
    coins = []
    cdet = []
    for x in (30, 50, 70):
        c = E(x, 19, 4.2, 5.5)
        coins.append(c)
        cdet += [L((x, 16), (x, 22)), ring(E(x, 19, 2.4, 3.6))]
    objs.append((U(*coins), cdet))
    return objs


def rg_feb():  # game controller
    body = U(R(92, 6, 142, 26).buffer(6).intersection(R(80, -10, 160, 40)), E(98, 6, 10, 8), E(136, 6, 10, 8))
    base = R(96, G, 138, 2)
    det = [L((100, 16), (112, 16)), L((106, 10), (106, 22)),                  # d-pad
           rect_line(103, 13, 109, 19)]
    det += [ring(C(x, h, 2.6)) for x, h in ((128, 19), (134, 14), (128, 9), (122, 14))]
    det += [rect_line(113, 9, 118, 11), rect_line(119, 9, 124, 11)]
    return [(base, []), (body, det)]


def rg_mar():  # pixel tree
    rows = ["...###...", "..#####..", ".#######.", "#########", "#########", "#########", ".#######.", "..#####..",
            "....t....", "....t....", "....t....", "....t...."]
    shape, det = sprite(rows, 160, 56, 4, extend_to_ground=(176, 180))
    det += [ring(R(168, 40, 172, 44)), ring(R(184, 32, 188, 36)), ring(R(176, 48, 180, 52))]
    return [(shape, det)]


def rg_apr():  # arcade joystick
    base = U(poly((206, G), (274, G), (274, 12), (268, 18), (212, 18), (206, 12)))
    stick = R(237.5, 18, 242.5, 38)
    ball = C(240, 42, 7)
    buttons = U(*[dome(x, 18, 4) for x in (256, 266)])
    det = [L((206, 12), (274, 12)), L((212, 18), (268, 18)), L((236, 40), (238, 45))]
    return [(U(base, buttons), det), (U(stick, ball), [ring(C(240, 42, 4))])]


def rg_may():  # treasure chest with a gem
    rows = [".############.", "##############", "#cccccccccccc#", "##############", "#......kk.....#", "#......kk.....#",
            "#............#", "##############"]
    shape, det = sprite(rows, 16, 36, 4, extend_to_ground=(16, 72))
    gem = poly((44, 36), (50, 44), (44, 50), (38, 44))
    det += [L((38, 44), (50, 44)), L((44, 36), (44, 50)), L((16, 4), (72, 4))]
    return [(U(shape, gem), det)]


def rg_jun():  # handheld console
    body = R(116, G, 162, 70).buffer(4).intersection(R(100, G, 180, 80))
    det = [rect_line(122, 36, 156, 64)]
    heart = [".##.##.", "#######", "#######", ".#####.", "..###..", "...#..."]
    hreg = pix(heart, 130.5, 58, 2.6)
    det += [ring(g) for g in getattr(hreg['#'], 'geoms', [hreg['#']])]
    det += [L((124, 20), (134, 20)), L((129, 15), (129, 25)), ring(C(148, 22, 2.8)), ring(C(155, 17, 2.8)),
            rect_line(130, 6, 136, 8), rect_line(140, 6, 146, 8)]
    return [(body, det)]


ALIEN = ["...#####...", ".##.....##.", "#..##.##..#", "#..##.##..#", "#.........#", "#..#####..#", ".#.......#.", "..#######.."]  # original smiley slime


def rg_jul():  # arcade cabinet
    body = R(218, G, 268, 84)
    panel = poly((214, 34), (272, 34), (272, 40), (214, 44))
    marquee = R(214, 84, 272, 100)
    det = [rect_line(224, 48, 262, 78), L((214, 84), (272, 84)), rect_line(232, 8, 254, 24)]
    areg = pix(ALIEN, 229.5, 73, 2.5)
    det += [ring(g) for g in getattr(areg['#'], 'geoms', [areg['#']])]
    det += pixel_text("HI", 236, 96, 1.6)
    det += [ring(C(226, 40, 2)), ring(C(260, 39, 2)), ring(C(266, 38, 2))]
    return [(U(body, panel, marquee), det)]


def rg_aug():  # pixel castle
    shapes, det = [], []
    shapes.append(R(18, G, 98, 62))
    for x in range(18, 98, 10):
        shapes.append(R(x, 62, x + 5, 68))
    for x0 in (14, 82):
        shapes.append(R(x0, G, x0 + 20, 86))
        for x in range(int(x0), int(x0) + 20, 7):
            shapes.append(R(x, 86, x + 4, 92))
        det += [arch_line(x0 + 10, 66, 6, 10), rect_line(x0, 86, x0 + 20, 86.01)]
    shapes.append(R(57.4, 68, 58.6, 100))
    shapes.append(poly((58.6, 100), (72, 96), (58.6, 92)))
    det += [arch_line(58, 0, 18, 30)] + vlines([53, 63], 0, 22)
    for hh in (12, 24, 36, 48):
        det.append(L((18, hh), (98, hh)))
    return [(U(*shapes), det)]


def rg_sep():  # pixel rocket on its pad
    rows = ["....##....", "...####...", "..######..", "..##ww##..", "..##ww##..", "..######..", "..######..", "..######..",
            ".########.", "##.####.##", "#..####..#", "...#..#..."]
    shape, det = sprite(rows, 176, 82, 4)
    pad = U(R(180, G, 212, 8), R(184, 8, 208, 20))
    flame = poly((188, 19), (204, 19), (204, 35), (188, 35))
    return [(pad, [L((180, 8), (212, 8))]), (U(shape, flame), det + [L((190, 34), (192, 24), (194, 30), (196, 21), (198, 30), (200, 24), (202, 34))])]


def rg_oct():  # blocky mountains
    steps = [(186, 40), (196, 56), (206, 72), (216, 88), (226, 104), (236, 118), (248, 104), (258, 92), (268, 100), (278, 88), (285, 76)]
    pts = [(186, G)]
    for x, h in steps:
        pts += [(x, pts[-1][1] if len(pts) > 1 else h), (x, h)]
    pts += [(285, G)]
    m = poly(*pts)
    snow = [L((226, 104), (236, 104)), L((236, 112), (248, 112)), L((248, 104), (248, 112))]
    return [(m, snow)]


def rg_nov():  # HI-SCORE sign
    board = R(86, 102, 176, 132)
    legs = U(R(98, G, 103, 102), R(160, G, 165, 102))
    det = pixel_text("HI-SCORE", 131 - text_width("HI-SCORE", 1.6) / 2, 126, 1.6)
    det += [rect_line(89, 105, 173, 129)]
    det += pixel_text("2027", 0, 0, 0) if False else []
    return [(U(board, legs), det)]


def rg_dec():  # pixel night sky over blocky hills
    pts = [(3, G), (3, 100)]
    for i, (x, h) in enumerate([(24, 108), (44, 116), (68, 110), (90, 122), (112, 114), (138, 128), (162, 118), (190, 126),
                                (214, 116), (240, 130), (262, 118), (285, 110)]):
        pts += [(x, pts[-1][1]), (x, h)]
    pts += [(285, G)]
    hills = poly(*pts)
    moon_rows = ["..###.", ".##...", "##....", "##....", ".##...", "..###."]
    moon, mdet = sprite(moon_rows, 120, 141, 2.4)
    stars = [U(R(x - 1.5, h - 4.5, x + 1.5, h + 4.5), R(x - 4.5, h - 1.5, x + 4.5, h + 1.5)) for x, h in ((60, 124), (200, 133), (258, 126))]
    return [(U(moon, *stars), []), (hills, [])]


RETRO = dict(id="retro", name="Retro games",
             pieces=[rg_jan, rg_feb, rg_mar, rg_apr, rg_may, rg_jun, rg_jul, rg_aug, rg_sep, rg_oct, rg_nov, rg_dec],
             labels=["Brick blocks & coins", "Game controller", "Pixel tree", "Arcade joystick", "Treasure chest", "Handheld console",
                     "Arcade cabinet", "Pixel castle", "Pixel rocket", "Blocky mountains", "HI-SCORE sign", "Pixel night sky"])
