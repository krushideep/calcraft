#!/usr/bin/env python3
"""
CalCraft Joy helper - runs a CalCraft Cricut job through Cricut Design Space for you (macOS).

Cricut doesn't let other programs send work to the Joy, so this helper does what you'd do by hand in
Design Space, one sheet at a time:

    upload the SVG -> set the writing layer to Pen -> Attach -> Make -> pick the material
    -> you load the mat and press Enter -> helper clicks Go -> you press Enter when it's done -> next sheet

Setup (once):
    1. pip3 install pyobjc-framework-ApplicationServices pyobjc-framework-Quartz
    2. System Settings > Privacy & Security > Accessibility: allow Terminal (or whichever app runs this).
    3. Open Cricut Design Space, sign in, connect the Joy, and open a blank canvas.

Run:
    python3 calcraft-joy-helper.py ~/Downloads/CalCraft_Cricut_temple_2027.zip
    python3 calcraft-joy-helper.py ~/Downloads/CalCraft_Cricut_temple_2027      (an unzipped folder)
    options:  --from 5      start at sheet 5        --only 3   run just sheet 3
              --material "Medium Cardstock"        --inspect  print what the helper can see in Design Space

Design Space changes its screens from time to time. If a step can't be found, the helper stops and tells
you which step, so you can finish that sheet by hand and carry on with --from.
"""
import argparse, json, os, subprocess, sys, tempfile, time, zipfile

try:
    from ApplicationServices import (AXUIElementCreateApplication, AXUIElementCopyAttributeValue,
                                     AXUIElementPerformAction, AXUIElementSetAttributeValue, AXIsProcessTrusted,
                                     AXValueGetValue, AXValueCreate, kAXValueCGPointType, kAXValueCGSizeType)
    import Quartz
    from AppKit import NSWorkspace, NSRunningApplication
except ImportError:
    sys.exit("Missing packages. Run:  pip3 install pyobjc-framework-ApplicationServices pyobjc-framework-Quartz")

BUNDLE = "com.cricut.design"
WIN_W, WIN_H = 1260, 768          # the helper sizes the Design Space window to this, so fixed offsets line up
# Window-relative points for controls that have no name in the accessibility tree (Layers panel open).
LAYER_GROUP_EXPAND = (965, 233)
LAYER_GROUP_ROW = (1120, 235)
LAYER_FIRST_CHILD = (1120, 292)    # the WRITE_Pen layer sits first inside the uploaded group
LAYERS_TAB = (922, 127)
DELETE_SELECTED = (1057, 178)


# ------------------------------------------------------------------ accessibility helpers
def attr(el, name):
    err, v = AXUIElementCopyAttributeValue(el, name, None)
    return v if err == 0 else None


def label(el):
    for k in ("AXTitle", "AXDescription", "AXValue"):
        v = attr(el, k)
        if isinstance(v, str) and v.strip():
            return v.strip()
    return ""


def frame(el):
    pos, size = attr(el, "AXPosition"), attr(el, "AXSize")
    if pos is None or size is None:
        return None
    _, p = AXValueGetValue(pos, kAXValueCGPointType, None)
    _, s = AXValueGetValue(size, kAXValueCGSizeType, None)
    return p.x, p.y, s.width, s.height


def walk(el, depth=0, max_depth=40):
    yield el, depth
    if depth >= max_depth:
        return
    for c in attr(el, "AXChildren") or []:
        yield from walk(c, depth + 1, max_depth)


class DS:
    def __init__(self):
        apps = NSRunningApplication.runningApplicationsWithBundleIdentifier_(BUNDLE)
        if not apps:
            sys.exit("Cricut Design Space isn't running. Open it, sign in and open a blank canvas, then run again.")
        self.app = apps[0]
        self.ax = AXUIElementCreateApplication(self.app.processIdentifier())

    def front(self):
        self.app.activateWithOptions_(1 << 1)
        time.sleep(0.4)

    def window(self):
        wins = attr(self.ax, "AXWindows") or []
        if not wins:
            sys.exit("No Design Space window found.")
        return max(wins, key=lambda w: (frame(w) or (0, 0, 0, 0))[2])

    def size_window(self):
        w = self.window()
        AXUIElementSetAttributeValue(w, "AXSize", AXValueCreate(kAXValueCGSizeType, Quartz.CGSizeMake(WIN_W, WIN_H)))
        AXUIElementSetAttributeValue(w, "AXPosition", AXValueCreate(kAXValueCGPointType, Quartz.CGPointMake(40, 40)))
        time.sleep(0.6)

    def find(self, text, roles=None, exact=True, root=None):
        text_l = text.lower()
        for el, _ in walk(root or self.window()):
            role = attr(el, "AXRole") or ""
            if roles and role not in roles:
                continue
            lab = label(el).lower()
            if (lab == text_l) if exact else (text_l in lab):
                if attr(el, "AXEnabled") is False:
                    continue
                return el
        return None

    def wait(self, text, roles=None, exact=True, timeout=30, what=None):
        t0 = time.time()
        while time.time() - t0 < timeout:
            el = self.find(text, roles, exact)
            if el is not None:
                return el
            time.sleep(0.5)
        raise Step(what or f"couldn't find '{text}'")

    def press(self, text, roles=("AXButton", "AXLink", "AXMenuItem", "AXPopUpButton"), exact=True, timeout=30, what=None):
        el = self.wait(text, roles, exact, timeout, what)
        if AXUIElementPerformAction(el, "AXPress") != 0:
            self.click_el(el)
        time.sleep(0.7)

    def click_el(self, el):
        f = frame(el)
        if f:
            self.click_abs(f[0] + f[2] / 2, f[1] + f[3] / 2)

    def click_abs(self, x, y):
        for kind in (Quartz.kCGEventLeftMouseDown, Quartz.kCGEventLeftMouseUp):
            e = Quartz.CGEventCreateMouseEvent(None, kind, (x, y), Quartz.kCGMouseButtonLeft)
            Quartz.CGEventPost(Quartz.kCGHIDEventTap, e)
            time.sleep(0.05)
        time.sleep(0.5)

    def click_win(self, pt):
        f = frame(self.window())
        self.click_abs(f[0] + pt[0], f[1] + pt[1])

    def text_present(self, text, exact=False):
        return self.find(text, None, exact) is not None


class Step(Exception):
    pass


def osa(script):
    subprocess.run(["osascript", "-e", script], check=False, capture_output=True)


def choose_file_in_open_panel(path):
    """Type the path into the macOS Open panel (Go to Folder) and open it."""
    time.sleep(1.2)
    osa('tell application "System Events" to keystroke "g" using {command down, shift down}')
    time.sleep(0.8)
    safe = path.replace('"', '\\"')
    osa(f'tell application "System Events" to keystroke "{safe}"')
    time.sleep(0.6)
    osa('tell application "System Events" to key code 36')     # Return: go to the file
    time.sleep(1.0)
    osa('tell application "System Events" to key code 36')     # Return: Open
    time.sleep(1.5)


# ------------------------------------------------------------------ one sheet
def back_to_canvas(ds):
    """Leave the Make screen if it's open, then clear the canvas."""
    done = ds.find("Done", ("AXButton",))
    if done is not None:
        AXUIElementPerformAction(done, "AXPress"); time.sleep(2)
    elif ds.find("Load tools and material", None, False) is not None or ds.find("Review artwork", None, False) is not None:
        ds.press("Cancel", ("AXButton",), what="Cancel on the Make screen")
        yes = ds.find("Yes", ("AXButton",))
        if yes is not None:
            AXUIElementPerformAction(yes, "AXPress"); time.sleep(1.5)
        cancel = ds.find("Cancel", ("AXButton",))
        if cancel is not None:
            AXUIElementPerformAction(cancel, "AXPress"); time.sleep(1.5)
    ds.click_win(LAYERS_TAB)
    for _ in range(6):                               # delete layers until the panel is empty
        if ds.find("Basic Cut", ("AXStaticText",), False) is None and ds.find("Draw", ("AXStaticText",), True) is None:
            break
        ds.click_win(LAYER_GROUP_ROW)
        ds.click_win(DELETE_SELECTED)


def run_sheet(ds, sheet, folder, material, auto_go=True):
    path = os.path.abspath(os.path.join(folder, sheet["file"]))
    print(f"\n=== {sheet['label']}  ({sheet['file']})")
    ds.front(); ds.size_window()
    back_to_canvas(ds)

    ds.press("Upload", ("AXLink", "AXButton"), what="Upload in the left toolbar")
    ds.press("Upload Image", what="the Upload Image button")
    ds.press("Browse", what="the Browse button")
    choose_file_in_open_panel(path)
    ds.press("Continue", ("AXButton",), timeout=40, what="Continue after choosing the file")
    ds.press("Upload", ("AXButton",), timeout=40, what="the final Upload button")
    time.sleep(6)                                    # Design Space places it on the canvas

    if sheet.get("pen", True):
        ds.click_win(LAYERS_TAB)
        ds.click_win(LAYER_GROUP_EXPAND)
        ds.click_win(LAYER_FIRST_CHILD)
        ds.press("Basic Cut", ("AXPopUpButton",), what="the Operation dropdown")
        ds.press("Pen", ("AXMenuItem",), what="Pen in the Operation menu")
        if ds.find("Draw", None, True) is None:
            raise Step("the writing layer didn't switch to Pen")
        ds.click_win(LAYER_GROUP_ROW)
        ds.press("Attach", ("AXButton",), what="Attach")

    ds.press("Make", ("AXButton",), what="Make")
    time.sleep(5)
    if sheet.get("pen", True) and not ds.text_present("Pen", exact=True):
        raise Step("the mat preview doesn't show a Pen step")
    ds.press("Continue", ("AXButton",), timeout=40, what="Continue on the mat preview")
    time.sleep(3)
    mat = ds.wait(material, None, False, timeout=20, what=f"the material '{material}'")
    ds.click_el(mat)
    time.sleep(2)

    print(f"  Place it: {sheet.get('note', '')}")
    if sheet.get("pen", True):
        print("  Put the pen in the clamp.")
    input("  Load the mat into the Joy, then press Enter here to start (Ctrl+C to stop) ")
    if auto_go:
        ds.front()
        try:
            ds.press("Go", ("AXButton",), timeout=60, what="Go (is the mat loaded?)")
        except Step as e:
            print(f"  {e}. Press Go in Design Space yourself.")
    input("  When the Joy has finished and you've unloaded the mat, press Enter for the next sheet ")
    ds.front()
    el = ds.find("Done", ("AXButton",))
    if el is not None:
        AXUIElementPerformAction(el, "AXPress"); time.sleep(1.5)


# ------------------------------------------------------------------ main
def load_job(src):
    src = os.path.expanduser(src)
    if zipfile.is_zipfile(src):
        d = tempfile.mkdtemp(prefix="calcraft_")
        zipfile.ZipFile(src).extractall(d)
        src = d
    jp = os.path.join(src, "job.json")
    if not os.path.exists(jp):
        sys.exit(f"No job.json in {src}. Use the ZIP downloaded from CalCraft Cricut Studio.")
    return json.load(open(jp)), src


def inspect(ds):
    ds.front()
    w = ds.window(); f = frame(w)
    print("window frame:", f)
    for el, d in walk(w):
        lab, role = label(el), attr(el, "AXRole")
        if lab or role in ("AXButton", "AXPopUpButton", "AXMenuItem"):
            fr = frame(el)
            rel = (round(fr[0] - f[0]), round(fr[1] - f[1]), round(fr[2]), round(fr[3])) if fr else None
            print("  " * min(d, 12), role, repr(lab[:60]), rel)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", nargs="?")
    ap.add_argument("--from", dest="start", type=int, default=1)
    ap.add_argument("--only", type=int)
    ap.add_argument("--material", default="Medium Cardstock")
    ap.add_argument("--no-go", action="store_true", help="don't click Go; you press it in Design Space")
    ap.add_argument("--inspect", action="store_true")
    a = ap.parse_args()
    if not AXIsProcessTrusted():
        sys.exit("Allow this app under System Settings > Privacy & Security > Accessibility, then run again.")
    ds = DS()
    if a.inspect:
        return inspect(ds)
    if not a.job:
        ap.error("give the CalCraft ZIP or folder")
    job, folder = load_job(a.job)
    sheets = job["sheets"]
    print(f"{job.get('title', 'CalCraft job')}: {len(sheets)} sheets. Material: {a.material}")
    for i, s in enumerate(sheets, start=1):
        if a.only and i != a.only: continue
        if i < a.start: continue
        try:
            run_sheet(ds, s, folder, a.material, auto_go=not a.no_go)
        except Step as e:
            print(f"\nStopped at sheet {i} ({s['label']}): {e}.")
            print(f"Finish this sheet by hand in Design Space, then run again with  --from {i + 1}")
            sys.exit(1)
        except KeyboardInterrupt:
            print(f"\nStopped. Run again with  --from {i}  to carry on."); sys.exit(1)
    print("\nAll sheets done.")


if __name__ == "__main__":
    main()
