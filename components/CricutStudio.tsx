import React, { useEffect, useMemo, useState } from 'react';
import posthog from 'posthog-js';
import {
  CricutOptions, DEFAULT_OPTIONS, generateCards, cardToCricutSvg, penPathData, PAGE, CricutCard, ThemeData,
} from '../utils/cricut/generator';
import { THEMES, themeById } from '../utils/cricut/themes';
import { makeZip } from '../utils/cricut/zip';
import { card5Sheets, previewCards, linesPath, CARD5_SIZE, Sheet, CoverOptions } from '../utils/cricut/card5x14';

type StandSvgs = { penAndCut: string; cutOnly: string };
const loadStand = () => import('../utils/cricut/data/stand5x14.json').then(m => ((m as any).default ?? m) as StandSvgs);

const MATERIAL = 'Medium Cardstock - 80 lb (216 gsm)';

/** job.json read by the Mac helper (calcraft-joy-helper.py). */
const jobJson = (title: string, sheets: { file: string; label: string; note: string; pen?: boolean }[]) =>
  JSON.stringify({ app: 'CalCraft Cricut Studio', title, material: MATERIAL, sheets }, null, 2);

const Card5Preview: React.FC<{ pen: number[][]; cut: number[][]; className?: string }> = ({ pen, cut, className }) => (
  <svg viewBox={`0 0 ${CARD5_SIZE.SW + 1} ${CARD5_SIZE.SH + 1}`} className={className}>
    <rect x={0.5} y={0.5} width={CARD5_SIZE.SW} height={CARD5_SIZE.SH} fill="#ffffff" stroke="#cbd5e1" strokeWidth={0.3} strokeDasharray="1.5 1" />
    <path d={linesPath(cut)} fill="#fbf8f2" stroke="#e0301e" strokeWidth={0.3} />
    <path d={linesPath(pen)} fill="none" stroke="#1f2937" strokeWidth={0.28} strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

interface Props {
  onBack: () => void;
}

const download = (blob: Blob, name: string) => {
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = name;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 2000);
};

const CardPreview: React.FC<{ card: CricutCard; className?: string }> = ({ card, className }) => (
  <svg viewBox={`0 0 ${PAGE.W} ${PAGE.H}`} className={className}>
    <path d={card.cut} fill="#fbf8f2" stroke="#e0301e" strokeWidth={0.8} />
    <path d={penPathData(card)} fill="none" stroke="#1f2937" strokeWidth={0.9} strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

const StackPreview: React.FC<{ cards: CricutCard[]; front: number }> = ({ cards, front }) => {
  // Cards before `front` have been used up and are removed; the rest stack with `front` on top.
  const visible = cards.slice(front);
  return (
    <svg viewBox={`-4 -4 ${PAGE.W + 8} ${PAGE.H + 8}`} className="w-full max-w-sm mx-auto drop-shadow-xl">
      {[...visible].reverse().map((c, i) => (
        <g key={c.key}>
          <path d={c.cut} fill={i === visible.length - 1 ? '#fffdf8' : '#f6f1e7'} stroke="#c9b9a6" strokeWidth={0.8} />
          <path d={penPathData(c)} fill="none" stroke="#222" strokeWidth={0.9} strokeLinecap="round" strokeLinejoin="round" />
        </g>
      ))}
    </svg>
  );
};

const Label: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <label className="text-[10px] font-bold text-slate-500 uppercase">{children}</label>
);

const Seg: React.FC<{ value: string; options: [string, string][]; onChange: (v: string) => void }> = ({ value, options, onChange }) => (
  <div className="flex bg-slate-200 p-1 rounded-md">
    {options.map(([v, l]) => (
      <button key={v} onClick={() => onChange(v)}
        className={`flex-1 px-2 py-1 text-[10px] font-black uppercase rounded ${value === v ? 'bg-white text-indigo-600 shadow' : 'text-slate-500'}`}>
        {l}
      </button>
    ))}
  </div>
);

const CricutStudio: React.FC<Props> = ({ onBack }) => {
  const [opts, setOpts] = useState<CricutOptions>(DEFAULT_OPTIONS);
  const [view, setView] = useState<'stack' | 'cards'>('stack');
  const [front, setFront] = useState(0);
  const [themeData, setThemeData] = useState<ThemeData | null>(null);
  const [stand, setStand] = useState<StandSvgs | null>(null);
  const theme = themeById(opts.theme);
  const isCard5 = opts.format === 'card5x14';

  useEffect(() => {
    let live = true;
    setThemeData(null);
    theme.load().then(d => { if (live) setThemeData(d); });
    return () => { live = false; };
  }, [theme.id]);

  useEffect(() => {
    if (isCard5 && opts.stand && !stand) loadStand().then(setStand);
  }, [isCard5, opts.stand, stand]);

  const cards = useMemo(() => (themeData ? generateCards(opts, themeData) : []), [opts, themeData]);
  const card5 = useMemo(() => (isCard5 ? previewCards(opts) : []), [opts, isCard5]);
  const sheets5 = useMemo<Sheet[]>(() => (isCard5 ? card5Sheets(opts, stand ?? undefined) : []), [opts, isCard5, stand]);

  const set = <K extends keyof CricutOptions>(k: K, v: CricutOptions[K]) => setOpts(o => ({ ...o, [k]: v }));
  const setCover = <K extends keyof CoverOptions>(k: K, v: CoverOptions[K]) =>
    setOpts(o => ({ ...o, cover: { ...o.cover, [k]: v } }));

  const setFormat = (f: CricutOptions['format']) => {
    setOpts(o => ({ ...o, format: f, cover: { ...o.cover, art: f === 'card5x14' && o.cover.art === 'party' ? 'cats' : o.cover.art } }));
    setView(f === 'card5x14' ? 'cards' : 'stack');
    posthog.capture('cricut_format', { format: f });
  };

  const ready = isCard5 ? (!opts.stand || !!stand) : !!themeData;
  const fileCount = isCard5 ? sheets5.length : cards.length;
  const zipName = isCard5 ? `CalCraft_Cricut_5x14_${opts.year}` : `CalCraft_Cricut_${theme.id}_${opts.year}`;

  const downloadAll = () => {
    let files: { name: string; content: string }[];
    let job: string;
    if (isCard5) {
      files = sheets5.map(sh => ({ name: sh.fileName, content: sh.svg }));
      job = jobJson(`${opts.year} 5 x 14 cm card calendar`, sheets5.map(sh => ({ file: sh.fileName, label: sh.label, note: sh.note, pen: true })));
      files.push({ name: 'HOW-TO-CUT.txt', content: HOW_TO_5X14 });
    } else {
      files = cards.map(c => ({ name: c.fileName, content: cardToCricutSvg(c) }));
      job = jobJson(`${opts.year} ${theme.name} stacked calendar`, cards.map(c => ({
        file: c.fileName, label: c.label, pen: true, note: 'Card in the top-left corner of the 4.5 x 6.5 in mat.',
      })));
      files.push({ name: 'HOW-TO-CUT.txt', content: HOW_TO_TEXT });
    }
    files.push({ name: 'job.json', content: job });
    download(makeZip(files), `${zipName}.zip`);
    posthog.capture('cricut_download_all', { format: opts.format, theme: theme.id, year: opts.year, cover: opts.cover.enabled });
  };
  const downloadOne = (name: string, svg: string) => {
    download(new Blob([svg], { type: 'image/svg+xml' }), name);
    posthog.capture('cricut_download_one', { format: opts.format, file: name });
  };

  const safeFront = Math.max(0, Math.min(front, cards.length - 1));
  const artOptions: [string, string][] = isCard5
    ? [['cats', 'Two cats'], ['frame', 'Frame'], ['none', 'Text only']]
    : [['party', 'Party'], ['cats', 'Two cats'], ['frame', 'Frame'], ['none', 'Text only']];

  return (
    <div className="min-h-screen flex flex-col md:flex-row bg-slate-100 font-sans">
      <aside className="w-full md:w-72 h-auto md:h-screen md:sticky top-0 bg-white border-r border-slate-200 shadow-xl z-20 flex flex-col">
        <div className="p-4 border-b bg-indigo-50/30 flex items-center justify-between">
          <h1 className="text-lg font-black text-slate-800 flex items-center gap-2">
            <span className="bg-indigo-600 text-white p-1 rounded-lg text-sm">CC</span>
            <span>Cricut Studio</span>
          </h1>
          <button onClick={onBack} className="text-[10px] font-black uppercase text-slate-500 hover:text-indigo-600">
            ← Designer
          </button>
        </div>

        <div className="flex-grow overflow-y-auto p-4 space-y-5">
          <div className="space-y-2">
            <Label>Calendar style</Label>
            <Seg value={opts.format} onChange={v => setFormat(v as CricutOptions['format'])}
              options={[['stacked', '3D stacked'], ['card5x14', '5 × 14 cards']]} />
          </div>

          <div className="p-3 rounded-lg bg-indigo-50 text-[11px] text-slate-700 leading-relaxed">
            {isCard5 ? (
              <>
                <strong className="block text-slate-800 mb-1">5 × 14 cm card calendar</strong>
                One month per card for the <strong>Cricut Joy</strong>, drawn with the pen and cut <strong>2 mm inside</strong> a
                sheet you've already cut to 5 × 14 cm, so the edges come out clean. Two sheets per mat, plus a no-glue stand.
              </>
            ) : (
              <>
                <strong className="block text-slate-800 mb-1">3D stacked desk calendar</strong>
                12 cards for the <strong>Cricut Joy</strong> (4 × 6 in, fits the 4.5 × 6.5 in mat). Stack them
                January in front to December at the back and each month adds a layer to the scene.
              </>
            )}
          </div>

          {!isCard5 && (
            <div className="space-y-2">
              <Label>Theme</Label>
              {Array.from(new Set(THEMES.map(t => t.group))).map(group => (
                <div key={group} className="space-y-1">
                  <div className="text-[10px] font-bold text-slate-400">{group}</div>
                  <div className="grid grid-cols-2 gap-2">
                    {THEMES.filter(t => t.group === group).map(t => (
                      <button key={t.id} onClick={() => { set('theme', t.id); setFront(0); posthog.capture('cricut_theme', { theme: t.id }); }}
                        className={`rounded-md overflow-hidden border-2 text-left transition-all ${opts.theme === t.id ? 'border-indigo-600 shadow' : 'border-transparent hover:border-indigo-200'}`}>
                        <img src={`./cricut-themes/${t.id}.jpg`} alt={t.name} className="w-full block" loading="lazy" />
                        <div className={`px-1.5 py-1 text-[10px] font-black ${opts.theme === t.id ? 'bg-indigo-600 text-white' : 'bg-slate-50 text-slate-600'}`}>{t.name}</div>
                      </button>
                    ))}
                  </div>
                </div>
              ))}
            </div>
          )}

          <div className="space-y-2">
            <Label>Year</Label>
            <input type="number" value={opts.year} min={2000} max={2100}
              onChange={e => set('year', parseInt(e.target.value) || opts.year)}
              className="w-full px-2 py-1 text-xs bg-white border border-slate-200 rounded" />
          </div>

          <div className="space-y-2">
            <Label>Week starts on</Label>
            <Seg value={opts.weekStart} onChange={v => set('weekStart', v as 'mon' | 'sun')} options={[['mon', 'Monday'], ['sun', 'Sunday']]} />
          </div>

          {!isCard5 ? (
            <div className="space-y-2">
              <Label>Writing lines at the bottom: {opts.writingLines}</Label>
              <input type="range" min={0} max={5} value={opts.writingLines}
                onChange={e => set('writingLines', parseInt(e.target.value))}
                className="w-full h-1 bg-slate-200 rounded-lg appearance-none cursor-pointer accent-indigo-600" />
            </div>
          ) : (
            <div className="space-y-2">
              <label className="flex items-center gap-2 text-xs font-bold text-slate-700">
                <input type="checkbox" checked={opts.pairs} onChange={e => set('pairs', e.target.checked)} className="accent-indigo-600" />
                Two cards per mat
              </label>
              <label className="flex items-center gap-2 text-xs font-bold text-slate-700">
                <input type="checkbox" checked={opts.stand} onChange={e => set('stand', e.target.checked)} className="accent-indigo-600" />
                Add the no-glue stand (6 × 4 in sheet)
              </label>
            </div>
          )}

          <div className="space-y-2 p-3 rounded-lg border border-slate-200">
            <label className="flex items-center gap-2 text-xs font-bold text-slate-700">
              <input type="checkbox" checked={opts.cover.enabled} onChange={e => setCover('enabled', e.target.checked)}
                className="accent-indigo-600" />
              Add a custom cover card
            </label>
            {opts.cover.enabled && (
              <div className="space-y-2 pt-1">
                <textarea value={opts.cover.message} onChange={e => setCover('message', e.target.value)} rows={isCard5 ? 2 : 3}
                  placeholder={'Happy\nBirthday'}
                  className="w-full px-2 py-1 text-xs bg-white border border-slate-200 rounded resize-none" />
                <p className="text-[10px] text-slate-400 -mt-1">One line per row, up to {isCard5 ? 2 : 3} rows.</p>
                <input value={opts.cover.name} onChange={e => setCover('name', e.target.value)} placeholder="Name"
                  className="w-full px-2 py-1 text-xs bg-white border border-slate-200 rounded" />
                <Label>Lettering</Label>
                <Seg value={opts.cover.font} onChange={v => setCover('font', v as CoverOptions['font'])} options={[['script', 'Script'], ['print', 'Print']]} />
                <Label>Art</Label>
                <div className="grid grid-cols-2 gap-1">
                  {artOptions.map(([v, l]) => (
                    <button key={v} onClick={() => setCover('art', v as CoverOptions['art'])}
                      className={`px-2 py-1 text-[10px] font-black rounded border ${opts.cover.art === v ? 'border-indigo-600 bg-indigo-50 text-indigo-700' : 'border-slate-200 text-slate-500'}`}>
                      {l}
                    </button>
                  ))}
                </div>
                <label className="flex items-center gap-2 text-[11px] text-slate-600">
                  <input type="checkbox" checked={opts.cover.showYear} onChange={e => setCover('showYear', e.target.checked)}
                    className="accent-indigo-600" />
                  Show the year on the cover
                </label>
              </div>
            )}
          </div>

          <button onClick={downloadAll} disabled={!ready}
            className="w-full px-3 py-2 bg-slate-900 text-white text-xs font-black rounded hover:bg-indigo-600 transition-all">
            {ready ? `Download all ${fileCount} files (ZIP)` : 'Loading…'}
          </button>

          <details className="text-[11px] text-slate-600 leading-relaxed" open>
            <summary className="cursor-pointer font-black text-slate-700 text-xs">Let your Mac run Design Space for you</summary>
            <p className="mt-2">
              The <strong>CalCraft Joy helper</strong> takes the ZIP and drives Design Space sheet by sheet: upload, set the
              writing to Pen, Attach, Make and pick the material. You load each mat and press Enter; it clicks Go.
            </p>
            <ol className="list-decimal pl-4 space-y-1 mt-2">
              <li><a href="./calcraft-joy-helper.py" download className="text-indigo-600 font-bold underline">Download the helper</a> (macOS).</li>
              <li>In Terminal, once: <code className="bg-slate-100 px-1 rounded">pip3 install pyobjc-framework-ApplicationServices pyobjc-framework-Quartz</code></li>
              <li>Allow Terminal under System Settings → Privacy &amp; Security → Accessibility.</li>
              <li>Open Design Space with a blank canvas and the Joy connected, then run:<br />
                <code className="bg-slate-100 px-1 rounded break-all">python3 ~/Downloads/calcraft-joy-helper.py ~/Downloads/{zipName}.zip</code></li>
            </ol>
            <p className="mt-2 text-slate-400">Cricut doesn't let other apps talk to the Joy, so the helper clicks through Design Space like you would. If Design Space changes a screen, it stops and says which step to finish by hand.</p>
          </details>

          <details className="text-[11px] text-slate-600 leading-relaxed">
            <summary className="cursor-pointer font-black text-slate-700 text-xs">Or cut by hand in Design Space</summary>
            <ol className="list-decimal pl-4 space-y-1 mt-2">
              <li>Upload → Upload Image → pick an SVG. Don't resize it.</li>
              <li>Open the group in the Layers panel. Set the <strong>writing layer</strong> to Operation → <strong>Pen</strong>; keep the outline on <strong>Basic Cut</strong>.</li>
              <li>Select both layers and click <strong>Attach</strong>.</li>
              <li>Make → On Mat. Material: <strong>Medium Cardstock 80 lb (216 gsm)</strong> for 180–220 gsm sheets.</li>
              {isCard5 && <li>Sheets stand upright: left sheet in the top-left corner; for pairs, the right sheet's left edge on the <strong>5.8 cm</strong> mark.</li>}
              <li>The Joy draws first, then asks you to swap to the blade and cuts.</li>
            </ol>
          </details>
        </div>
      </aside>

      <main className="flex-grow p-4 md:p-8 overflow-auto">
        {!isCard5 && (
          <div className="flex items-center gap-2 mb-6">
            {(['stack', 'cards'] as const).map(v => (
              <button key={v} onClick={() => setView(v)}
                className={`px-3 py-1.5 text-xs font-black rounded-full ${view === v ? 'bg-indigo-600 text-white' : 'bg-white text-slate-600 hover:bg-indigo-50'}`}>
                {v === 'stack' ? 'Stacked preview' : 'All cards'}
              </button>
            ))}
          </div>
        )}

        {isCard5 ? (
          <div className="space-y-6">
            <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-4">
              {card5.map(c => (
                <div key={c.key} className="bg-white rounded-lg shadow-sm p-2">
                  <Card5Preview pen={c.card.pen} cut={c.card.cut} className="w-full" />
                  <div className="mt-1 text-xs font-black text-slate-700">{c.label}</div>
                </div>
              ))}
            </div>
            <div className="bg-white rounded-lg shadow-sm p-3">
              <Label>Files to cut ({sheets5.length})</Label>
              <ul className="mt-2 divide-y divide-slate-100">
                {sheets5.map((sh, i) => (
                  <li key={sh.key} className="py-2 flex items-center justify-between gap-3">
                    <div className="min-w-0">
                      <div className="text-xs font-black text-slate-700">{i + 1}. {sh.label}</div>
                      <div className="text-[10px] text-slate-400">{sh.note}</div>
                    </div>
                    <button onClick={() => downloadOne(sh.fileName, sh.svg)}
                      className="px-2 py-1 text-[10px] font-black bg-slate-100 hover:bg-indigo-50 rounded flex-shrink-0">SVG</button>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        ) : !themeData ? (
          <div className="text-center text-xs text-slate-400 py-24">Loading {theme.name}…</div>
        ) : view === 'stack' ? (
          <div className="max-w-md mx-auto space-y-4">
            <StackPreview cards={cards} front={safeFront} />
            <div className="bg-white rounded-lg p-3 shadow-sm space-y-2">
              <Label>{theme.name} · front card: {cards[safeFront]?.label}</Label>
              <input type="range" min={0} max={cards.length - 1} value={safeFront}
                onChange={e => setFront(parseInt(e.target.value))}
                className="w-full h-1 bg-slate-200 rounded-lg appearance-none cursor-pointer accent-indigo-600" />
              <p className="text-[10px] text-slate-400">Slide to see the stack as the months are removed.</p>
            </div>
          </div>
        ) : (
          <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 xl:grid-cols-6 gap-4">
            {cards.map(c => {
              const piece = c.key === '00' ? 'Custom cover' : theme.labels[parseInt(c.key) - 1];
              return (
                <div key={c.key} className="bg-white rounded-lg shadow-sm p-2 flex flex-col">
                  <CardPreview card={c} className="w-full" />
                  <div className="mt-2 flex items-center justify-between gap-2">
                    <div className="min-w-0">
                      <div className="text-xs font-black text-slate-700 truncate">{c.label}</div>
                      <div className="text-[10px] text-slate-400 truncate">{piece}</div>
                    </div>
                    <button onClick={() => downloadOne(c.fileName, cardToCricutSvg(c))} title={`Download ${c.fileName}`}
                      className="px-2 py-1 text-[10px] font-black bg-slate-100 hover:bg-indigo-50 rounded flex-shrink-0">
                      SVG
                    </button>
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </main>
    </div>
  );
};

const HOW_TO_5X14 = `CalCraft - Cricut Joy 5 x 14 cm card calendar

Cut your 200-220 gsm card into 5 x 14 cm sheets first. Each SVG cuts the card 2 mm inside the sheet,
so the edges come out clean. Two tiny pen dots in the sheet corners keep Design Space's placement exact.

Fastest: run the CalCraft Joy helper on this ZIP (see the Cricut Studio page) and it does steps 1-4 for you.

By hand, for each SVG in Cricut Design Space:
1. Upload > Upload Image > choose the SVG. Don't resize it.
2. Expand the group in the Layers panel. Set the writing layer to Operation > Pen; keep the outline on Basic Cut.
3. Select both layers and click Attach.
4. Make > On Mat. Material: Medium Cardstock 80 lb (216 gsm).
5. Sheets stand upright (14 cm down the mat). Single: top-left corner.
   Pair: left sheet in the top-left corner, right sheet with its left edge on the 5.8 cm mark, tops level.
6. Load the Joy pen when asked; it draws first, then cuts.

Stand: cut Stand_no_glue_6x4in_sheet.svg from a 6 x 4 in sheet (top-left corner, short side across).
Crease all 5 fold lines, fold the tent, push the 3 bottom tabs through the slots where the floor meets the
sloping face, stand the lip up, wrap the paw strip over it and tuck its 2 tabs into the lip slots.

Made with CalCraft - https://calcrafts.in
`;

const HOW_TO_TEXT = `CalCraft - Cricut Joy stacked 3D calendar

Each SVG is one card (4 in wide, fits the Cricut Joy 4.5 x 6.5 in mat) with two layers:
  CUT        - card outline with its scene piece      -> Basic Cut
  WRITE_Pen  - month, dates, lines and scene details  -> Pen

In Cricut Design Space, for each card:
1. Upload > Upload Image > choose the SVG. It should read about 10.2 cm (4 in) wide - don't resize.
2. Expand the group in the Layers panel. Select the striped drawing layer and set Operation to Pen.
   Leave the plain outline layer on Basic Cut.
3. Select both layers and click Attach.
4. Make > On Mat > 4.5 x 6.5 in. Material: Medium Cardstock 80 lb (216 gsm) for 180-220 gsm sheets.
5. Load the Joy pen when asked. The Joy draws first, then asks you to swap to the Fine-Point Blade and cuts.

Fastest: run the CalCraft Joy helper on this ZIP (see the Cricut Studio page) and it does steps 1-4 for you.

Assembly: stack January in front and December at the back (cover card in front of January),
line up the bottoms and stand them in a card holder. Remove each month as it ends and the
next layer of the scene comes forward.

Made with CalCraft - https://calcrafts.in
`;

export default CricutStudio;
