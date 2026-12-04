import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pipeline import build_theme, stack_svg, export
import cairosvg

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "utils", "cricut", "data", "themes")
PREV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "previews")
os.makedirs(PREV, exist_ok=True)


def run(theme, do_export=True):
    months, report = build_theme(theme["pieces"])
    print(theme["id"], " ".join(f"{m}:{v}%/{h}" for m, v, h in report))
    stack_svg(months, f"{PREV}/{theme['id']}.svg")
    cairosvg.svg2png(url=f"{PREV}/{theme['id']}.svg", write_to=f"{PREV}/{theme['id']}.png", dpi=150, background_color="white")
    if do_export:
        export(theme["id"], months, OUT)
    return months


if __name__ == "__main__":
    mod = importlib.import_module(sys.argv[1])
    for name in sys.argv[2:]:
        run(getattr(mod, name))
