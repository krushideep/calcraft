# CalCraft Joy helper (macOS)

`public/calcraft-joy-helper.py` (served at `/calcraft-joy-helper.py`) runs a Cricut Studio ZIP through
Cricut Design Space sheet by sheet: upload, set the writing layer to Pen, Attach, Make, pick the material,
then waits for you to load the mat, clicks Go, and moves on. It reads `job.json` from the ZIP.

Cricut has no public API for the Joy, so the helper drives Design Space through macOS accessibility
(buttons by name) plus a few fixed window offsets for the Layers panel (the window is resized to 1260 x 768).
Run `python3 calcraft-joy-helper.py --inspect` to dump what it can see when Design Space changes.
