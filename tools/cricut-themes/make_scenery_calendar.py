#!/usr/bin/env python3
"""Cricut Joy scenery desk calendar - mountains, house and trees peeking over a rounded card.

Page: 4 in wide x ~5.85 in tall (fits the Joy 4.5 x 6.5 in mat).
Layers per SVG:  WRITE_Pen (Draw with Joy pen)  and  CUT (Basic Cut).
Sky changes by season: winter moon & stars, spring cloud, summer sun, autumn cloud & birds.

Usage: python3 make_scenery_calendar.py [--year 2027] [--week-start sun|mon]
Needs: pip install Hershey-Fonts shapely
"""
import argparse, calendar, math, os
from HersheyFonts import HersheyFonts
from shapely.geometry import Polygon, Point, LineString, box, MultiLineString
from shapely.ops import unary_union

W = 288.0                    # 4 in
CARD_TOP, CARD_BOT = 120.0, 421.0
H = CARD_BOT + 1
PEN, CUT = "#1a1a1a", "#e0301e"
OFFSET = 4.0                 # cut margin around the scenery

HOLIDAYS = {(1, 26): "Republic Day", (8, 15): "Independence Day",
            (10, 2): "Gandhi Jayanti", (12, 25): "Christmas"}

# ---------------------------------------------------------------- text
_f = {}
def stroke_text(text, x, y, size, font="futural", anchor="start"):
    if font not in _f:
        f = HersheyFonts(); f.load_default_font(font); _f[font] = f
    f = _f[font]; f.normalize_rendering(size)
    segs = list(f.lines_for_text(text))
    if not segs: return []
    xs = [p[0] for s in segs for p in s]
    w = max(xs) - min(xs)
    dx = x - min(xs) - (w / 2 if anchor == "middle" else w if anchor == "end" else 0)
    return [LineString([(a[0] + dx, y - a[1]), (b[0] + dx, y - b[1])]) for a, b in segs]

# ---------------------------------------------------------------- scenery shapes
def tri(*p): return Polygon(p)
def rect(x0, y0, x1, y1): return box(x0, y0, x1, y1)
def circ(x, y, r): return Point(x, y).buffer(r, 48)
def pl(*p): return LineString(p)

def sky(season):
    """Returns (silhouette shapes, pen-only detail lines)."""
    shapes, lines = [], []
    if season == "winter":
        moon = circ(38, 28, 14).difference(circ(46, 23, 12))
        shapes.append(moon)
        for (x, y, r) in [(64, 22, 4), (20, 54, 3), (162, 30, 4), (184, 42, 3)]:
            star = Polygon([(x + (r if i % 2 == 0 else r * 0.45) * math.sin(i * math.pi / 5),
                             y - (r if i % 2 == 0 else r * 0.45) * math.cos(i * math.pi / 5)) for i in range(10)])
            shapes.append(star)
    elif season == "summer":
        shapes.append(circ(36, 28, 11))
        for i in range(10):
            a = i * math.pi / 5
            ray = pl((36 + 15 * math.cos(a), 28 + 15 * math.sin(a)), (36 + 21 * math.cos(a), 28 + 21 * math.sin(a)))
            lines.append(ray); shapes.append(ray.buffer(1.5))
    else:
        cloud = unary_union([circ(28, 34, 9), circ(40, 26, 12), circ(54, 32, 9), rect(28, 32, 54, 43)])
        shapes.append(cloud)
        if season == "autumn":
            for (x, y, s) in [(162, 34, 6), (176, 24, 5), (184, 42, 4)]:
                b = LineString([(x - s, y - s * 0.4), (x - s * 0.4, y - s * 0.6), (x, y),
                                (x + s * 0.4, y - s * 0.6), (x + s, y - s * 0.4)])
                lines.append(b); shapes.append(b.buffer(1.5))
    return shapes, lines

def scene(season):
    """Ordered back->front list of (shape, detail_lines)."""
    objs = []
    sk, sk_lines = sky(season)
    for s in sk: objs.append((s, []))
    objs.append((None, sk_lines))   # pen-only sky details (rays, birds)

    # mountains with snow caps
    mA = tri((55, 126), (135, 25), (215, 126))
    snowA = [pl((118.2, 46), (126, 54), (132, 45), (139, 55), (145, 46), (151.8, 46))]
    mB = tri((150, 126), (222, 50), (282, 126))
    snowB = [pl((206.6, 66), (213, 73), (220, 64), (228, 73), (234, 66), (237.9, 66))]
    objs += [(mA, snowA), (mB, snowB)]

    # smoke puffs + house
    smoke = [circ(81, 50, 4), circ(87, 41, 5), circ(95, 31, 6)]
    for s in smoke: objs.append((s, []))
    chimney = rect(73, 60, 82, 80)
    objs.append((chimney, []))
    body = rect(30, 85, 90, 126)
    roof = tri((23, 88), (60, 57), (97, 88))
    house_lines = [
        LineString(rect(36, 93, 48, 105).exterior.coords), pl((42, 93), (42, 105)), pl((36, 99), (48, 99)),
        LineString(rect(72, 93, 84, 105).exterior.coords), pl((78, 93), (78, 105)), pl((72, 99), (84, 99)),
        pl((53, 126), (53, 104), (65, 104), (65, 126)), circ(62.5, 115, 0.9).exterior,
        LineString(circ(60, 75, 4.5).exterior.coords), pl((60, 70.5), (60, 79.5)), pl((55.5, 75), (64.5, 75)),
    ]
    objs += [(body, []), (roof, house_lines)]

    # round tree
    trunk = rect(106, 96, 114, 126)
    canopy = unary_union([circ(110, 80, 16), circ(97, 90, 11), circ(123, 90, 11)])
    objs += [(trunk, [pl((110, 126), (110, 112), (104, 104)), pl((110, 115), (115, 108))]),
             (canopy, [pl((103, 82), (106, 78)), pl((115, 76), (118, 80)), pl((108, 90), (112, 93))])]

    # pines
    def pine(cx, base, s):
        t = rect(cx - 3 * s, base - 8 * s, cx + 3 * s, base)
        tiers = [tri((cx - 20 * s, base - 7 * s), (cx + 20 * s, base - 7 * s), (cx, base - 33 * s)),
                 tri((cx - 16 * s, base - 22 * s), (cx + 16 * s, base - 22 * s), (cx, base - 46 * s)),
                 tri((cx - 12 * s, base - 36 * s), (cx + 12 * s, base - 36 * s), (cx, base - 58 * s))]
        return [(t, [])] + [(x, []) for x in tiers]
    objs += pine(196, 126, 0.75)
    objs += pine(250, 126, 1.0)
    return objs

def hidden_line(objs):
    """Visible pen lines: each outline/detail minus shapes in front of it."""
    out = []
    for i, (shape, details) in enumerate(objs):
        front = unary_union([s for s, _ in objs[i + 1:] if s is not None])
        lines = list(details)
        if shape is not None:
            for g in getattr(shape, "geoms", [shape]):
                lines.append(LineString(g.exterior.coords))
                lines += [LineString(r.coords) for r in g.interiors]
        for ln in lines:
            vis = ln.difference(front) if not front.is_empty else ln
            vis = vis.difference(CARD_COVER) if CARD_COVER is not None else vis
            out.append(vis)
    return out

CARD_COVER = None   # region where scenery outline merges into the card edge

# ---------------------------------------------------------------- page
def rounded_card():
    r = 14
    return box(r, CARD_TOP, W - r, CARD_BOT).union(box(0.5, CARD_TOP + r, W - 0.5, CARD_BOT - r)).union(
        unary_union([circ(x, y, r) for x in (r + 0.5, W - r - 0.5) for y in (CARD_TOP + r, CARD_BOT - r)]))

def dashed_rect(x0, y0, x1, y1, r, dash=5, gap=4):
    path = box(x0 + r, y0 + r, x1 - r, y1 - r).buffer(r, 16).exterior
    L, segs, s = path.length, [], 0.0
    while s < L:
        e = min(s + dash, L)
        segs.append(LineString([path.interpolate(t) for t in (s, (s + e) / 2, e)]))
        s += dash + gap
    return segs

def page(year, month, week_start):
    global CARD_COVER
    season = {12: "winter", 1: "winter", 2: "winter", 3: "spring", 4: "spring", 5: "spring",
              6: "summer", 7: "summer", 8: "summer"}.get(month, "autumn")
    objs = scene(season)
    card = rounded_card()
    CARD_COVER = box(0, CARD_TOP + 0.01, W, H)   # scenery bases tuck behind card top
    pen = hidden_line(objs)

    # cut: card + offset silhouette of scenery
    sil = unary_union([s for s, _ in objs if s is not None])
    # 'closing' joins the sky pieces to the main scene so it cuts as ONE piece
    sil = sil.buffer(OFFSET + 20, 24).buffer(-20, 24)
    cut_shape = card.union(sil).simplify(0.15)
    if cut_shape.geom_type != "Polygon":
        raise SystemExit(f"month {month}: cut outline has loose pieces")
    cut_shape = Polygon(cut_shape.exterior)   # outer outline only

    # card content
    pen += dashed_rect(9, CARD_TOP + 9, W - 9, CARD_BOT - 9, 8)
    pen += stroke_text(str(year), W / 2, 172, 22, "futural", "middle")
    pen += stroke_text(calendar.month_name[month], W / 2, 214, 22, "scripts", "middle")
    days = ["Su", "M", "T", "W", "T", "F", "S"] if week_start == "sun" else ["M", "T", "W", "T", "F", "S", "Su"]
    x0, cw = 34, (W - 68) / 6
    for i, d in enumerate(days):
        pen += stroke_text(d, x0 + i * cw, 250, 8.5, "futural", "middle")
    cal = calendar.Calendar(firstweekday=6 if week_start == "sun" else 0)
    weeks = cal.monthdayscalendar(year, month)
    rh = 24 if len(weeks) <= 5 else 21
    hol = []
    for r, wk in enumerate(weeks):
        for c, d in enumerate(wk):
            if not d: continue
            x, y = x0 + c * cw, 276 + r * rh
            pen += stroke_text(str(d), x, y, 9, "futural", "middle")
            if (month, d) in HOLIDAYS:
                pen.append(circ(x, y - 4.5, 9).exterior)          # circle the holiday
                hol.append(f"{d} {HOLIDAYS[(month, d)]}")
    if hol:
        pen += stroke_text(" / ".join(hol), W / 2, CARD_BOT - 18, 5.5, "futural", "middle")
    return pen, cut_shape

# ---------------------------------------------------------------- svg
def geom_to_d(g):
    if g.is_empty: return ""
    if g.geom_type in ("MultiLineString", "GeometryCollection", "MultiPolygon"):
        return "".join(geom_to_d(x) for x in g.geoms)
    if g.geom_type == "Polygon":
        return "".join(geom_to_d(LineString(r.coords)) + "Z" for r in [g.exterior, *g.interiors])
    if g.geom_type in ("LineString", "LinearRing"):
        c = list(g.coords)
        return "M" + "L".join(f"{x:.2f},{y:.2f}" for x, y in c)
    return ""

def write_svg(path, pen, cut, sw):
    pd = "".join(geom_to_d(g) for g in pen)
    cd = geom_to_d(cut)
    with open(path, "w") as fh:
        fh.write(f'<?xml version="1.0" encoding="UTF-8"?>\n'
                 f'<svg xmlns="http://www.w3.org/2000/svg" width="{W/72:g}in" height="{H/72:.3f}in" viewBox="0 0 {W:g} {H:g}">\n'
                 f'<g id="WRITE_Pen" fill="none" stroke="{PEN}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"><path d="{pd}"/></g>\n'
                 f'<g id="CUT" fill="none" stroke="{CUT}" stroke-width="0.6"><path d="{cd}"/></g>\n</svg>\n')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2027)
    ap.add_argument("--week-start", choices=["sun", "mon"], default="sun")
    ap.add_argument("--out", default="out")
    ap.add_argument("--preview", action="store_true", help="thicker pen lines, for on-screen previews")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for m in range(1, 13):
        pen, cut = page(a.year, m, a.week_start)
        write_svg(os.path.join(a.out, f"{a.year}_{m:02d}_{calendar.month_name[m]}.svg"), pen, cut,
                  1.1 if a.preview else 0.5)
    print("wrote 12 pages to", a.out)

if __name__ == "__main__":
    main()
