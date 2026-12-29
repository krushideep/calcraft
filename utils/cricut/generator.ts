// Cricut Joy "stacked 3D" desk calendar.
// 12 cards (4 in wide) that stack Jan (front) -> Dec (back); each month carries one piece of the
// chosen theme's scene (see themes.ts). Every SVG has two layers: CUT (Basic Cut) and WRITE_Pen (Pen / Draw).
import common from './data/common.json';
import { strokeText, textWidth, Polyline, HersheyFont } from './hershey';
import type { CoverOptions } from './card5x14';
import cats from './data/cats.json';

export interface CricutOptions {
  format: 'stacked' | 'card5x14'; // 3D stacked 4 x 6 in cards, or 5 x 14 cm cards on pre-cut sheets
  theme: string;                 // theme id from themes.ts (stacked only)
  year: number;
  weekStart: 'mon' | 'sun';
  writingLines: number;          // 0-5 blank lines at the bottom of each card (stacked only)
  pairs: boolean;                // 5 x 14: two sheets per mat
  stand: boolean;                // 5 x 14: include the no-glue stand
  cover: CoverOptions;
}

export interface CricutCard {
  key: string;                   // "00".."12"
  label: string;                 // "Cover", "January", ...
  fileName: string;
  pen: Polyline[];
  cut: string;                   // SVG path data
}

export const DEFAULT_OPTIONS: CricutOptions = {
  theme: 'mountains',
  year: new Date().getMonth() >= 9 ? new Date().getFullYear() + 1 : new Date().getFullYear(),
  weekStart: 'mon',
  writingLines: 5,
  format: 'stacked',
  pairs: true,
  stand: true,
  cover: { enabled: false, message: 'Happy\nBirthday', name: '', font: 'script', art: 'party', showYear: true },
};

const { W, T, CARD_H, H } = common as { W: number; T: number; CARD_H: number; H: number };

export type ThemeData = { months: { pen: number[][]; cut: string }[] };
export const PAGE = { W, H, T, CARD_H };

const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August',
  'September', 'October', 'November', 'December'];

/** Text that shrinks to fit `maxWidth`. */
function fitText(text: string, x: number, y: number, size: number, font: HersheyFont, maxWidth: number) {
  const w = textWidth(text, size, font);
  const s = w > maxWidth ? size * (maxWidth / w) : size;
  return strokeText(text, x, y, s, font, 'middle');
}

function monthGrid(year: number, month: number, weekStart: 'mon' | 'sun'): number[][] {
  const first = new Date(year, month, 1).getDay();          // 0 = Sunday
  const offset = weekStart === 'mon' ? (first + 6) % 7 : first;
  const days = new Date(year, month + 1, 0).getDate();
  const weeks: number[][] = [];
  let week: number[] = new Array(offset).fill(0);
  for (let d = 1; d <= days; d++) {
    week.push(d);
    if (week.length === 7) { weeks.push(week); week = []; }
  }
  if (week.length) { while (week.length < 7) week.push(0); weeks.push(week); }
  return weeks;
}

function cardText(opts: CricutOptions, month: number): Polyline[] {
  const pen: Polyline[] = [];
  pen.push(...strokeText(MONTHS[month], W / 2, T + 42, 22, 'scripts', 'middle'));
  pen.push(...strokeText(String(opts.year), W / 2, T + 58, 8, 'futural', 'middle'));
  const days = opts.weekStart === 'mon' ? ['M', 'T', 'W', 'T', 'F', 'S', 'S'] : ['S', 'M', 'T', 'W', 'T', 'F', 'S'];
  const x0 = 36, cw = (W - 72) / 6;
  days.forEach((d, i) => pen.push(...strokeText(d, x0 + i * cw, T + 80, 7.5, 'futuram', 'middle')));
  monthGrid(opts.year, month, opts.weekStart).forEach((wk, r) =>
    wk.forEach((d, c) => {
      if (d) pen.push(...strokeText(String(d), x0 + c * cw, T + 99 + r * 17, 8.5, 'futural', 'middle'));
    }));
  const n = Math.max(0, Math.min(5, Math.round(opts.writingLines)));
  for (let i = 0; i < n; i++) {
    const y = T + 206 + i * 16;
    pen.push([24, y, W - 24, y]);
  }
  return pen;
}

type Art = { w: number; h: number; lines: number[][] };
const placeArt = (a: Art, x: number, bottom: number, h: number): Polyline[] => {
  const k = h / a.h;
  return a.lines.map(l => l.map((v, i) => (i % 2 === 0 ? x + v * k : bottom - h + v * k)));
};

function roundedFrame(x0: number, y0: number, x1: number, y1: number, r: number): Polyline {
  const p: number[] = [];
  const arc = (cx: number, cy: number, a0: number) => {
    for (let i = 0; i <= 8; i++) { const a = a0 + (Math.PI / 2) * (i / 8); p.push(cx + r * Math.cos(a), cy + r * Math.sin(a)); }
  };
  arc(x1 - r, y0 + r, -Math.PI / 2); arc(x1 - r, y1 - r, 0); arc(x0 + r, y1 - r, Math.PI / 2); arc(x0 + r, y0 + r, Math.PI);
  p.push(p[0], p[1]);
  return p;
}

/** Cover art + text. `party` keeps the balloons/bunting/cake layout; the others free up the card. */
function coverText(opts: CricutOptions): Polyline[] {
  const c = opts.cover;
  const pen: Polyline[] = [];
  const msgFont: HersheyFont = c.font === 'script' ? 'scriptc' : 'futuram';
  const nameFont: HersheyFont = c.font === 'script' ? 'scriptc' : 'futuram';
  const lines = c.message.split('\n').map(t => t.trim()).filter(Boolean).slice(0, 3);
  const name = c.font === 'print' ? c.name.trim().toUpperCase() : c.name.trim();
  if (c.art === 'party') {
    const ys = lines.length <= 2 ? [T + 92, T + 132] : [T + 80, T + 112, T + 144];
    lines.forEach((t, i) => pen.push(...fitText(t, W / 2, ys[i], lines.length <= 2 ? 30 : 24, msgFont, 180)));
    if (name) pen.push(...fitText(name, W / 2, T + 186, 40, nameFont, 190));
  } else {
    const catsOn = c.art === 'cats';
    if (catsOn) {
      const h = 96, l = cats.left as Art, r = cats.right as Art;
      pen.push(...placeArt(l, 18, T + CARD_H - 18, h));
      pen.push(...placeArt(r, W - 18 - (r.w * h) / r.h, T + CARD_H - 18, h));
    }
    if (c.art === 'frame') pen.push(roundedFrame(14, T + 14, W - 14, T + CARD_H - 14, 10));
    const rows = [...lines.map(t => ({ t, s: 28, f: msgFont })), ...(name ? [{ t: name, s: 38, f: nameFont }] : [])];
    const height = rows.reduce((a, r) => a + r.s * 1.25, 0) + 10 * Math.max(0, rows.length - 1);
    const area = catsOn ? 170 : CARD_H - 40;
    let y = T + 20 + Math.max(0, (area - height) / 2);
    for (const r of rows) { y += r.s * 1.25; pen.push(...fitText(r.t, W / 2, y, r.s, r.f, catsOn ? 230 : 220)); y += 10; }
  }
  if (c.showYear) pen.push(...strokeText(String(opts.year), W / 2, T + CARD_H - (c.art === 'frame' ? 24 : 12), 7, 'futural', 'middle'));
  return pen;
}

const toPolylines = (flat: number[][]): Polyline[] => flat.map(p => p.slice());

export function generateCards(opts: CricutOptions, theme: ThemeData): CricutCard[] {
  const cards: CricutCard[] = [];
  const shared = common as { cover: number[][]; card: string };
  if (opts.cover.enabled) {
    cards.push({
      key: '00', label: 'Cover', fileName: `${opts.year}_00_Cover.svg`,
      pen: [...(opts.cover.art === 'party' ? toPolylines(shared.cover) : []), ...coverText(opts)], cut: shared.card,
    });
  }
  theme.months.forEach((m, i) => {
    const key = String(i + 1).padStart(2, '0');
    cards.push({
      key, label: MONTHS[i], fileName: `${opts.year}_${key}_${MONTHS[i]}.svg`,
      pen: [...toPolylines(m.pen), ...cardText(opts, i)], cut: m.cut,
    });
  });
  return cards;
}

// ---------------------------------------------------------------- SVG output

const f2 = (v: number) => (Math.round(v * 100) / 100).toString();

/**
 * Cricut Design Space throws away open, stroke-only lines when it imports an SVG.
 * So each pen line becomes a hair-thin filled outline (0.08 pt wide); the Joy pen traces both edges on top of each other.
 */
function sliver(p: Polyline, half = 0.04): string {
  const pts: [number, number][] = [];
  for (let i = 0; i < p.length; i += 2) {
    const q: [number, number] = [p[i], p[i + 1]];
    const last = pts[pts.length - 1];
    if (!last || Math.hypot(q[0] - last[0], q[1] - last[1]) > 0.01) pts.push(q);
  }
  if (pts.length < 2) return '';
  const left: [number, number][] = [], right: [number, number][] = [];
  for (let i = 0; i < pts.length; i++) {
    const a = pts[Math.max(0, i - 1)], b = pts[Math.min(pts.length - 1, i + 1)];
    let dx = b[0] - a[0], dy = b[1] - a[1];
    const len = Math.hypot(dx, dy) || 1;
    dx /= len; dy /= len;
    let nx = -dy * half, ny = dx * half;
    if (i === 0) { left.push([pts[0][0] - dx * half + nx, pts[0][1] - dy * half + ny]); right.push([pts[0][0] - dx * half - nx, pts[0][1] - dy * half - ny]); continue; }
    if (i === pts.length - 1) { left.push([pts[i][0] + dx * half + nx, pts[i][1] + dy * half + ny]); right.push([pts[i][0] + dx * half - nx, pts[i][1] + dy * half - ny]); continue; }
    left.push([pts[i][0] + nx, pts[i][1] + ny]);
    right.push([pts[i][0] - nx, pts[i][1] - ny]);
  }
  const ring = [...left, ...right.reverse()];
  return 'M' + ring.map(([x, y]) => `${f2(x)},${f2(y)}`).join('L') + 'Z';
}

/** The file to upload to Design Space. */
export function cardToCricutSvg(card: CricutCard): string {
  const pd = card.pen.map(p => sliver(p)).join('');
  return `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="${f2(W / 72)}in" height="${(H / 72).toFixed(3)}in" viewBox="0 0 ${W} ${H}">
<g id="CUT"><path d="${card.cut}" fill="#f4efe6" stroke="none"/></g>
<g id="WRITE_Pen"><path d="${pd}" fill="#1a1a1a" fill-rule="nonzero" stroke="none"/></g>
</svg>
`;
}

/** Path data of pen lines as strokes, for on-screen previews. */
export function penPathData(card: CricutCard): string {
  return card.pen.map(p => {
    let d = `M${f2(p[0])},${f2(p[1])}`;
    for (let i = 2; i < p.length; i += 2) d += `L${f2(p[i])},${f2(p[i + 1])}`;
    return d;
  }).join('');
}
