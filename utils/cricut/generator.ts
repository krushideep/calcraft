// Cricut Joy "stacked 3D scenery" desk calendar.
// 12 cards (4 in wide) that stack Jan (front) -> Dec (back); each month carries one piece of a
// mountain landscape. Every SVG has two layers: CUT (Basic Cut) and WRITE_Pen (Pen / Draw).
import scene from './data/stacked-scenery.json';
import { strokeText, textWidth, Polyline, HersheyFont } from './hershey';

export interface CricutOptions {
  year: number;
  weekStart: 'mon' | 'sun';
  writingLines: number;          // 0-5 blank lines at the bottom of each card
  cover: {
    enabled: boolean;
    line1: string;               // e.g. "Happy"
    line2: string;               // e.g. "Birthday"
    name: string;                // e.g. "Shweta"
    showYear: boolean;
  };
}

export interface CricutCard {
  key: string;                   // "00".."12"
  label: string;                 // "Cover", "January", ...
  fileName: string;
  pen: Polyline[];
  cut: string;                   // SVG path data
}

export const DEFAULT_OPTIONS: CricutOptions = {
  year: new Date().getMonth() >= 9 ? new Date().getFullYear() + 1 : new Date().getFullYear(),
  weekStart: 'mon',
  writingLines: 5,
  cover: { enabled: false, line1: 'Happy', line2: 'Birthday', name: '', showYear: true },
};

const { W, T, CARD_H, H } = scene as { W: number; T: number; CARD_H: number; H: number };
export const PAGE = { W, H, T, CARD_H };

export const SCENE_PIECES = [
  'Picket fence', 'Cottage', 'Round tree', 'Pine trees', 'Rolling hill', 'Cypress trees',
  'Right mountain', 'Big centre mountain', 'Left mountain', 'Cloud & birds', 'Rising sun', 'Snowy peaks',
];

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

function coverText(opts: CricutOptions): Polyline[] {
  const { line1, line2, name, showYear } = opts.cover;
  const pen: Polyline[] = [];
  if (line1.trim()) pen.push(...fitText(line1.trim(), W / 2, T + 92, 30, 'scriptc', 180));
  if (line2.trim()) pen.push(...fitText(line2.trim(), W / 2, T + 132, 30, 'scriptc', 180));
  if (name.trim()) pen.push(...fitText(name.trim(), W / 2, T + 186, 40, 'scriptc', 190));
  if (showYear) pen.push(...strokeText(String(opts.year), W / 2, T + CARD_H - 12, 7, 'futural', 'middle'));
  return pen;
}

const toPolylines = (flat: number[][]): Polyline[] => flat.map(p => p.slice());

export function generateCards(opts: CricutOptions): CricutCard[] {
  const cards: CricutCard[] = [];
  const data = scene as { months: { pen: number[][]; cut: string }[]; cover: number[][]; card: string };
  if (opts.cover.enabled) {
    cards.push({
      key: '00', label: 'Cover', fileName: `${opts.year}_00_Cover.svg`,
      pen: [...toPolylines(data.cover), ...coverText(opts)], cut: data.card,
    });
  }
  data.months.forEach((m, i) => {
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
 * So each pen line becomes a hair-thin filled outline (0.5 pt wide); the Joy pen traces it as one line.
 */
function sliver(p: Polyline, half = 0.25): string {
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
