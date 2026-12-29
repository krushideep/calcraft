// Single-stroke (Hershey) text for pen plotters / Cricut "Pen" layers.
// Glyph data: cap height = 1, x from the glyph origin, y measured upward from the descender line.
import fontData from './data/hershey.json';

export type HersheyFont = 'futural' | 'futuram' | 'scripts' | 'scriptc';
export type Polyline = number[]; // flat [x0, y0, x1, y1, ...] in SVG coordinates (y down)
type Glyph = { a: number; s: number[][] };

const FONTS = fontData as unknown as Record<HersheyFont, Record<string, Glyph>>;

// The descender line sits this far (in cap heights) below the baseline: (16 - 9) / 28.
const DESCENT = 0.25;

/** Width of `text` at the given cap height. */
export function textWidth(text: string, size: number, font: HersheyFont = 'futural'): number {
  const { minX, maxX } = bounds(text, font);
  return (maxX - minX) * size;
}

function bounds(text: string, font: HersheyFont) {
  const glyphs = FONTS[font];
  let cursor = 0, minX = Infinity, maxX = -Infinity;
  for (const ch of text) {
    const g = glyphs[ch] ?? glyphs['?'];
    for (const st of g.s) for (let i = 0; i < st.length; i += 2) {
      minX = Math.min(minX, st[i] + cursor);
      maxX = Math.max(maxX, st[i] + cursor);
    }
    cursor += g.a;
  }
  if (minX === Infinity) { minX = 0; maxX = 0; }
  return { minX, maxX };
}

/**
 * Lay out `text` as pen strokes. `x`/`y` place the text the same way as the Python generator:
 * `y` is the descender line, `size` the cap height in points.
 */
export function strokeText(
  text: string, x: number, y: number, size: number,
  font: HersheyFont = 'futural', anchor: 'start' | 'middle' | 'end' = 'start',
): Polyline[] {
  const glyphs = FONTS[font];
  const { minX, maxX } = bounds(text, font);
  const w = (maxX - minX) * size;
  const dx = x - minX * size - (anchor === 'middle' ? w / 2 : anchor === 'end' ? w : 0);
  const out: Polyline[] = [];
  let cursor = 0;
  for (const ch of text) {
    const g = glyphs[ch] ?? glyphs['?'];
    for (const st of g.s) {
      const line: number[] = [];
      for (let i = 0; i < st.length; i += 2) {
        line.push(+((st[i] + cursor) * size + dx).toFixed(2), +(y - st[i + 1] * size).toFixed(2));
      }
      if (line.length >= 4) out.push(line);
    }
    cursor += g.a;
  }
  return out;
}

export { DESCENT };
