# Cricut theme pipeline

Python source for the stacked 3D Cricut themes used by the Cricut Studio (`/#cricut`).

Each theme is 12 piece functions (January in front, December at the back) built from the
primitives in `kit.py`. `pipeline.py` turns them into pen lines (hidden lines removed), a cut
outline per card (with hidden supports for floating pieces) and a visibility report, then
exports `utils/cricut/data/themes/<id>.json`.

    pip install shapely Hershey-Fonts cairosvg
    cd tools/cricut-themes
    python3 run.py cities BENGALURU MUMBAI DELHI HYDERABAD CHENNAI
    python3 run.py others BEACH GARDEN CATS FOREST SPACE
    python3 run.py retro RETRO
    python3 run.py games GAMES
    python3 run.py temple TEMPLE

The run prints `month:visible%/height` for each piece. Keep every piece clearly visible over
the cards in front of it, and each card's height under ~147 pt so it fits the Joy mat.
After adding a theme, register it in `utils/cricut/themes.ts` and add a thumbnail to
`public/cricut-themes/`.
