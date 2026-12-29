"""Turn theme piece definitions into pen lines + cut outlines, check them, render previews and export JSON."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_scenery_calendar as B
from kit import W, T, CARD_H, H, U, box, Polygon, LineString
from shapely.geometry import Point

B.W, B.H = W, H


def card_shape():
    r = 14
    return box(0.5, T, W - 0.5, T + CARD_H).buffer(-r, 16).buffer(r, 16).union(box(0.5 + r, T, W - 0.5 - r, T + 20))


def flat(g):
    if g.is_empty: return []
    if hasattr(g, "geoms"):
        out = []
        for x in g.geoms: out += flat(x)
        return out
    if g.geom_type in ("LineString", "LinearRing"):
        return [[round(v, 2) for p in g.coords for v in p]]
    if g.geom_type == "Polygon":
        return flat(LineString(g.exterior.coords))
    return []


def build_theme(pieces):
    """pieces: 12 callables returning lists of (shape, details). Returns list of dicts + report."""
    B.CARD_COVER = box(0, T + 0.01, W, H)
    out, front, report = [], None, []
    for m, fn in enumerate(pieces, start=1):
        objs = fn()
        shapes = U(*[s for s, _ in objs if s is not None])
        sil = shapes.buffer(7, 24).buffer(-4, 24).intersection(box(1, 0, W - 1, H))
        card = card_shape()
        touches_ground = sil.intersects(box(0, T - 1, W, T + 1))
        merged = card.union(sil)
        if merged.geom_type != "Polygon" or not touches_ground:
            # floating parts get a hidden support strip behind the cards in front
            if front is None:
                raise SystemExit(f"piece {m} floats and has no card in front to hide a support")
            parts = list(merged.geoms) if merged.geom_type == "MultiPolygon" else [merged]
            for part in parts:
                if part.intersects(card): continue
                x0, _, x1, _ = part.bounds
                cx = (x0 + x1) / 2
                strip = front.buffer(-3).intersection(box(max(x0, cx - 8), 0, min(x1, cx + 8), H))
                merged = merged.union(strip.buffer(0.5)).union(part)
        if merged.geom_type != "Polygon":
            raise SystemExit(f"piece {m}: cut outline still has loose bits ({merged.geom_type})")
        cut = Polygon(merged.exterior).simplify(0.15)
        if cut.bounds[1] < 3:
            raise SystemExit(f"piece {m} too tall: top at {T - cut.bounds[1]:.0f} pt above the card")
        if cut.bounds[0] < 0 or cut.bounds[2] > W:
            raise SystemExit(f"piece {m} spills off the sides {cut.bounds}")
        pen = []
        for g in B.hidden_line(objs):
            pen += flat(g)
        above = box(0, 0, W, T)
        vis = (shapes.intersection(above).difference(front).area / max(shapes.intersection(above).area, 1)) if front is not None else 1
        report.append((m, round(vis * 100), round(T - cut.bounds[1])))
        out.append({"pen": pen, "cut": B.geom_to_d(cut), "_cut": cut})
        front = cut if front is None else front.union(cut)
    return out, report


def stack_svg(months, path, dark_lines=True):
    parts = []
    for mth in reversed(months):
        pen = "".join("M" + "L".join(f"{p[i]:.1f},{p[i+1]:.1f}" for i in range(0, len(p), 2)) for p in mth["pen"])
        parts.append(f'<path d="{mth["cut"]}" fill="#fffdf8" stroke="#c9b9a6" stroke-width="0.8"/>')
        parts.append(f'<path d="{pen}" fill="none" stroke="#222" stroke-width="0.9" stroke-linecap="round" stroke-linejoin="round"/>')
    open(path, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*2}" height="{(T+60)*2}" viewBox="-4 -4 {W+8} {T+60}">'
                          f'<rect x="-4" y="-4" width="{W+8}" height="{T+64}" fill="#e9eef0"/>{"".join(parts)}</svg>')


def export(theme_id, months, outdir):
    os.makedirs(outdir, exist_ok=True)
    data = {"months": [{"pen": m["pen"], "cut": m["cut"]} for m in months]}
    json.dump(data, open(f"{outdir}/{theme_id}.json", "w"), separators=(",", ":"))
    return os.path.getsize(f"{outdir}/{theme_id}.json")
