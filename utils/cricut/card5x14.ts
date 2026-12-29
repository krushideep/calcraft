// Cricut Joy "5 x 14 cm card" calendar.
// One month per card, cut 2 mm inside a sheet that is already cut to 5 x 14 cm, so the edges come out clean.
// The sheet stands upright on the mat (14 cm down the mat). Two tiny pen dots in the sheet corners (inside the
// trimmed-off border) make Design Space place the artwork exactly on the sheet.
// "Pairs" puts two sheets side by side on one mat: left sheet in the top-left corner, right sheet's left edge on
// the 5.8 cm mark (the Joy cuts at most ~10.8 cm wide).
import { strokeText, textWidth, Polyline, HersheyFont } from './hershey';
import cats from './data/cats.json';

export interface CoverOptions {
  enabled: boolean;
  message: string;               // one line per row, e.g. "Happy\nBirthday"
  name: string;
  font: 'script' | 'print';
  art: 'party' | 'cats' | 'frame' | 'none';
  showYear: boolean;
}

export interface Sheet {
  key: string;                   // "00".."12", "stand", ...
  label: string;
  fileName: string;
  svg: string;                   // the file to upload to Design Space
  kind: 'single' | 'pair' | 'stand';
  note: string;                  // how to place the sheet(s) on the mat
}

const SW = 140, SH = 50;         // pre-cut sheet (mm)
const TRIM = 2;                  // cut this far inside the sheet
const W = SW - 2 * TRIM, H = SH - 2 * TRIM, M = 0.5 + TRIM;
export const PAIR_GAP = 58;      // right sheet starts at the 5.8 cm mark
const MM = 72 / 25.4;            // file units are points
const PEN_HW = 0.04;             // pen sliver half-width (pt): the Joy's two passes land on top of each other

export const CARD5_SIZE = { SW, SH, W, H, M };
const MONTHS = ['JANUARY', 'FEBRUARY', 'MARCH', 'APRIL', 'MAY', 'JUNE', 'JULY', 'AUGUST', 'SEPTEMBER',
  'OCTOBER', 'NOVEMBER', 'DECEMBER'];
const title = (s: string) => s[0] + s.slice(1).toLowerCase();

type Card = { pen: Polyline[]; cut: Polyline[] };   // in mm, landscape (14 cm across)

const circle = (x: number, y: number, r: number, n = 16): Polyline => {
  const p: number[] = [];
  for (let i = 0; i <= n; i++) p.push(x + r * Math.cos((2 * Math.PI * i) / n), y + r * Math.sin((2 * Math.PI * i) / n));
  return p;
};

function roundedRect(x: number, y: number, w: number, h: number, r: number): Polyline {
  const p: number[] = [];
  const corner = (cx: number, cy: number, a0: number) => {
    for (let i = 0; i <= 6; i++) { const a = a0 + (Math.PI / 2) * (i / 6); p.push(cx + r * Math.cos(a), cy + r * Math.sin(a)); }
  };
  corner(x + w - r, y + r, -Math.PI / 2);
  corner(x + w - r, y + h - r, 0);
  corner(x + r, y + h - r, Math.PI / 2);
  corner(x + r, y + r, Math.PI);
  p.push(p[0], p[1]);
  return p;
}

const placementDots = (): Polyline[] => [circle(0.9, 0.9, 0.25), circle(0.5 + SW - 0.4, 0.5 + SH - 0.4, 0.25)];
const cardOutline = (): Polyline[] => [roundedRect(M, M, W, H, 2.5)];

function fit(text: string, x: number, y: number, size: number, font: HersheyFont, maxW: number, anchor: 'start' | 'middle' | 'end' = 'middle') {
  const w = textWidth(text, size, font);
  return strokeText(text, x, y, w > maxW ? size * (maxW / w) : size, font, anchor);
}

export function monthCard(year: number, month: number, weekStart: 'mon' | 'sun'): Card {
  const pen: Polyline[] = [];
  const x0 = M + 4, x1 = M + W - 4;
  pen.push(...strokeText(MONTHS[month], x0, M + 8.0, 4.4, 'futuram'));
  pen.push(...strokeText(String(year), x1, M + 8.0, 3.8, 'futural', 'end'));
  pen.push([x0, M + 10.4, x1, M + 10.4]);
  const cols = 14, pitch = (x1 - x0) / cols;
  const letters = weekStart === 'mon' ? 'MTWTFSS' : 'SMTWTFS';
  const sundayCol = weekStart === 'mon' ? 6 : 0;
  const first = new Date(year, month, 1).getDay();             // 0 = Sunday
  const off = weekStart === 'mon' ? (first + 6) % 7 : first;
  const yh = M + 16.8;
  for (let c = 0; c < cols; c++) {
    const cx = x0 + pitch * (c + 0.5);
    pen.push(...strokeText(letters[c % 7], cx, yh, 3.0, 'futural', 'middle'));
    if (c % 7 === sundayCol) pen.push([cx - 1.8, yh + 1.2, cx + 1.8, yh + 1.2]);   // Sundays underlined
  }
  const days = new Date(year, month + 1, 0).getDate();
  for (let d = 1; d <= days; d++) {
    const i = off + d - 1, r = Math.floor(i / cols), c = i % cols;
    pen.push(...strokeText(String(d), x0 + pitch * (c + 0.5), M + 25.4 + r * 8.1, 4.2, 'futural', 'middle'));
  }
  pen.push(...placementDots());
  return { pen, cut: cardOutline() };
}

type Art = { w: number; h: number; lines: number[][] };
function placeArt(a: Art, x: number, y: number, h: number): Polyline[] {
  const k = h / a.h;
  return a.lines.map(l => l.map((v, i) => (i % 2 === 0 ? x + v * k : y + v * k)));
}

export function coverCard(year: number, c: CoverOptions): Card {
  const pen: Polyline[] = [];
  const withCats = c.art === 'cats';
  const catH = H - 5;
  const left = cats.left as Art, right = cats.right as Art;
  const catW = (left.w * catH) / left.h;
  if (withCats) {
    pen.push(...placeArt(left, M + 3, M + 2.5, catH));
    pen.push(...placeArt(right, M + W - 3 - (right.w * catH) / right.h, M + 2.5, catH));
  }
  if (c.art === 'frame') pen.push(roundedRect(M + 2.5, M + 2.5, W - 5, H - 5, 2));
  const cx = M + W / 2;
  const maxW = withCats ? W - 2 * catW - 10 : W - 14;
  const lines = c.message.split('\n').map(s => s.trim()).filter(Boolean).slice(0, 2);
  const msgFont: HersheyFont = c.font === 'script' ? 'scripts' : 'futural';
  const nameFont: HersheyFont = c.font === 'script' ? 'scriptc' : 'futuram';
  const name = c.name.trim();
  // vertical layout: message lines then the name
  const rows: { text: string; size: number; font: HersheyFont }[] = [
    ...lines.map(t => ({ text: t, size: lines.length > 1 ? 6.4 : 7.8, font: msgFont })),
    ...(name ? [{ text: c.font === 'print' ? name.toUpperCase() : name, size: 10, font: nameFont }] : []),
  ];
  const gap = 3.2;
  const total = rows.reduce((s, r) => s + r.size * 1.3, 0) + gap * Math.max(0, rows.length - 1) - (c.showYear ? 0 : 2);
  let y = M + (H - total) / 2 - (c.showYear ? 2.5 : 0);
  for (const r of rows) {
    y += r.size * 1.3;
    pen.push(...fit(r.text, cx, y, r.size, r.font, maxW));
    y += gap;
  }
  if (c.showYear) pen.push(...strokeText(String(year), cx, M + H - 3.2, 3.0, 'futural', 'middle'));
  pen.push(...placementDots());
  return { pen, cut: cardOutline() };
}

// ---------------------------------------------------------------- SVG output
const f2 = (v: number) => (Math.round(v * 100) / 100).toString();

function sliver(p: Polyline, half: number): string {
  const pts: [number, number][] = [];
  for (let i = 0; i < p.length; i += 2) {
    const q: [number, number] = [p[i], p[i + 1]];
    const last = pts[pts.length - 1];
    if (!last || Math.hypot(q[0] - last[0], q[1] - last[1]) > 0.005) pts.push(q);
  }
  if (pts.length < 2) return '';
  const l: [number, number][] = [], r: [number, number][] = [];
  for (let i = 0; i < pts.length; i++) {
    const a = pts[Math.max(0, i - 1)], b = pts[Math.min(pts.length - 1, i + 1)];
    let dx = b[0] - a[0], dy = b[1] - a[1];
    const len = Math.hypot(dx, dy) || 1; dx /= len; dy /= len;
    const nx = -dy * half, ny = dx * half;
    const ex = i === 0 ? -dx * half : i === pts.length - 1 ? dx * half : 0;
    const ey = i === 0 ? -dy * half : i === pts.length - 1 ? dy * half : 0;
    l.push([pts[i][0] + ex + nx, pts[i][1] + ey + ny]);
    r.push([pts[i][0] + ex - nx, pts[i][1] + ey - ny]);
  }
  return 'M' + [...l, ...r.reverse()].map(([x, y]) => `${f2(x)},${f2(y)}`).join('L') + 'Z';
}

const ring = (p: Polyline) => {
  let d = '';
  for (let i = 0; i < p.length; i += 2) d += `${i ? 'L' : 'M'}${f2(p[i])},${f2(p[i + 1])}`;
  return d + 'Z';
};

/** Rotate a landscape card (mm) so the sheet stands upright on the mat, then shift it right by `dx` mm. */
const upright = (p: Polyline, dx: number) => p.map((v, i) => (i % 2 === 0 ? (SH + 1 - p[i + 1] + dx) : p[i - 1]) * MM);

function toSvg(cards: Card[], widthMm: number, heightMm: number): string {
  const cut = cards.map((c, i) => c.cut.map(p => ring(upright(p, i * PAIR_GAP))).join('')).join('');
  const pen = cards.map((c, i) => c.pen.map(p => sliver(upright(p, i * PAIR_GAP), PEN_HW)).join('')).join('');
  return `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="${(widthMm / 25.4).toFixed(4)}in" height="${(heightMm / 25.4).toFixed(4)}in" viewBox="0 0 ${f2(widthMm * MM)} ${f2(heightMm * MM)}">
<g id="CUT"><path d="${cut}" fill="#f4efe6" stroke="none"/></g>
<g id="WRITE_Pen"><path d="${pen}" fill="#1a1a1a" stroke="none"/></g>
</svg>
`;
}

export interface Card5Options {
  year: number;
  weekStart: 'mon' | 'sun';
  pairs: boolean;
  stand: boolean;
  cover: CoverOptions;
}

/** Landscape preview geometry (mm) for on-screen cards. */
export function previewCards(o: Card5Options): { key: string; label: string; card: Card }[] {
  const out: { key: string; label: string; card: Card }[] = [];
  if (o.cover.enabled) out.push({ key: '00', label: 'Cover', card: coverCard(o.year, o.cover) });
  for (let m = 0; m < 12; m++) out.push({ key: String(m + 1).padStart(2, '0'), label: title(MONTHS[m]), card: monthCard(o.year, m, o.weekStart) });
  return out;
}

export function card5Sheets(o: Card5Options, standSvgs?: { penAndCut: string; cutOnly: string }): Sheet[] {
  const cards = previewCards(o);
  const sheets: Sheet[] = [];
  const one = 'Sheet upright in the top-left corner of the mat.';
  const two = 'Left sheet in the top-left corner; right sheet with its left edge on the 5.8 cm mark, tops level.';
  if (o.pairs) {
    for (let i = 0; i < cards.length; i += 2) {
      const a = cards[i], b = cards[i + 1];
      if (!b) {
        sheets.push({ key: a.key, label: a.label, kind: 'single', note: one, fileName: `${o.year}_${a.key}_${a.label}_5x14.svg`,
          svg: toSvg([a.card], SH + 1, SW + 1) });
        continue;
      }
      sheets.push({ key: `${a.key}-${b.key}`, label: `${a.label} + ${b.label}`, kind: 'pair', note: two,
        fileName: `${o.year}_${a.key}-${b.key}_${a.label}_and_${b.label}_5x14_pair.svg`,
        svg: toSvg([a.card, b.card], PAIR_GAP + SH + 1, SW + 1) });
    }
  } else {
    for (const a of cards) sheets.push({ key: a.key, label: a.label, kind: 'single', note: one,
      fileName: `${o.year}_${a.key}_${a.label}_5x14.svg`, svg: toSvg([a.card], SH + 1, SW + 1) });
  }
  if (o.stand && standSvgs) {
    sheets.push({ key: 'stand', label: 'Stand (no glue)', kind: 'stand', svg: standSvgs.penAndCut,
      fileName: 'Stand_no_glue_6x4in_sheet.svg', note: '6 x 4 in sheet in the top-left corner, short side across the mat.' });
  }
  return sheets;
}

/** Path data for previews (landscape, mm). */
export const linesPath = (lines: Polyline[]) => lines.map(p => {
  let d = '';
  for (let i = 0; i < p.length; i += 2) d += `${i ? 'L' : 'M'}${f2(p[i])},${f2(p[i + 1])}`;
  return d;
}).join('');
