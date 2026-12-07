import React, { useEffect, useMemo, useState } from 'react';
import posthog from 'posthog-js';
import {
  CricutOptions, DEFAULT_OPTIONS, generateCards, cardToCricutSvg, penPathData, PAGE, CricutCard, ThemeData,
} from '../utils/cricut/generator';
import { THEMES, themeById } from '../utils/cricut/themes';
import { makeZip } from '../utils/cricut/zip';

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

const CricutStudio: React.FC<Props> = ({ onBack }) => {
  const [opts, setOpts] = useState<CricutOptions>(DEFAULT_OPTIONS);
  const [view, setView] = useState<'stack' | 'cards'>('stack');
  const [front, setFront] = useState(0);
  const [themeData, setThemeData] = useState<ThemeData | null>(null);
  const theme = themeById(opts.theme);

  useEffect(() => {
    let live = true;
    setThemeData(null);
    theme.load().then(d => { if (live) setThemeData(d); });
    return () => { live = false; };
  }, [theme.id]);

  const cards = useMemo(() => (themeData ? generateCards(opts, themeData) : []), [opts, themeData]);

  const set = <K extends keyof CricutOptions>(k: K, v: CricutOptions[K]) => setOpts(o => ({ ...o, [k]: v }));
  const setCover = <K extends keyof CricutOptions['cover']>(k: K, v: CricutOptions['cover'][K]) =>
    setOpts(o => ({ ...o, cover: { ...o.cover, [k]: v } }));

  const downloadAll = () => {
    const files = cards.map(c => ({ name: c.fileName, content: cardToCricutSvg(c) }));
    files.push({ name: 'HOW-TO-CUT.txt', content: HOW_TO_TEXT });
    download(makeZip(files), `CalCraft_Cricut_${theme.id}_${opts.year}.zip`);
    posthog.capture('cricut_download_all', { theme: theme.id, year: opts.year, cover: opts.cover.enabled, lines: opts.writingLines });
  };
  const downloadOne = (c: CricutCard) => {
    download(new Blob([cardToCricutSvg(c)], { type: 'image/svg+xml' }), c.fileName);
    posthog.capture('cricut_download_one', { theme: theme.id, card: c.key });
  };

  const safeFront = Math.max(0, Math.min(front, cards.length - 1));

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
          <div className="p-3 rounded-lg bg-indigo-50 text-[11px] text-slate-700 leading-relaxed">
            <strong className="block text-slate-800 mb-1">3D stacked desk calendar</strong>
            12 cards for the <strong>Cricut Joy</strong> (4 × 6 in, fits the 4.5 × 6.5 in mat). Stack them
            January in front to December at the back and each month adds a layer to the scene. Remove a month
            as it ends and the next layer comes forward.
          </div>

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

          <div className="space-y-2">
            <Label>Year</Label>
            <input type="number" value={opts.year} min={2000} max={2100}
              onChange={e => set('year', parseInt(e.target.value) || opts.year)}
              className="w-full px-2 py-1 text-xs bg-white border border-slate-200 rounded" />
          </div>

          <div className="space-y-2">
            <Label>Week starts on</Label>
            <div className="flex bg-slate-200 p-1 rounded-md">
              {(['mon', 'sun'] as const).map(w => (
                <button key={w} onClick={() => set('weekStart', w)}
                  className={`flex-1 px-2 py-1 text-[10px] font-black uppercase rounded ${opts.weekStart === w ? 'bg-white text-indigo-600 shadow' : 'text-slate-500'}`}>
                  {w === 'mon' ? 'Monday' : 'Sunday'}
                </button>
              ))}
            </div>
          </div>

          <div className="space-y-2">
            <Label>Writing lines at the bottom: {opts.writingLines}</Label>
            <input type="range" min={0} max={5} value={opts.writingLines}
              onChange={e => set('writingLines', parseInt(e.target.value))}
              className="w-full h-1 bg-slate-200 rounded-lg appearance-none cursor-pointer accent-indigo-600" />
          </div>

          <div className="space-y-2 p-3 rounded-lg border border-slate-200">
            <label className="flex items-center gap-2 text-xs font-bold text-slate-700">
              <input type="checkbox" checked={opts.cover.enabled} onChange={e => setCover('enabled', e.target.checked)}
                className="accent-indigo-600" />
              Add a greeting cover card
            </label>
            {opts.cover.enabled && (
              <div className="space-y-2 pt-1">
                <input value={opts.cover.line1} onChange={e => setCover('line1', e.target.value)} placeholder="Happy"
                  className="w-full px-2 py-1 text-xs bg-white border border-slate-200 rounded" />
                <input value={opts.cover.line2} onChange={e => setCover('line2', e.target.value)} placeholder="Birthday"
                  className="w-full px-2 py-1 text-xs bg-white border border-slate-200 rounded" />
                <input value={opts.cover.name} onChange={e => setCover('name', e.target.value)} placeholder="Name"
                  className="w-full px-2 py-1 text-xs bg-white border border-slate-200 rounded" />
                <label className="flex items-center gap-2 text-[11px] text-slate-600">
                  <input type="checkbox" checked={opts.cover.showYear} onChange={e => setCover('showYear', e.target.checked)}
                    className="accent-indigo-600" />
                  Show the year on the cover
                </label>
                <p className="text-[10px] text-slate-400">Balloons, bunting and a cake are drawn around your text.</p>
              </div>
            )}
          </div>

          <button onClick={downloadAll} disabled={!themeData}
            className="w-full px-3 py-2 bg-slate-900 text-white text-xs font-black rounded hover:bg-indigo-600 transition-all">
            {themeData ? `Download all ${cards.length} cards (ZIP)` : 'Loading theme…'}
          </button>

          <details className="text-[11px] text-slate-600 leading-relaxed">
            <summary className="cursor-pointer font-black text-slate-700 text-xs">How to cut in Design Space</summary>
            <ol className="list-decimal pl-4 space-y-1 mt-2">
              <li>Upload → Upload Image → pick a card's SVG. It should read about 10.2 cm (4 in) wide; don't resize.</li>
              <li>Open the group in the Layers panel. Set the <strong>striped drawing layer</strong> to Operation → <strong>Pen</strong>; keep the outline on <strong>Basic Cut</strong>.</li>
              <li>Select both layers and click <strong>Attach</strong>.</li>
              <li>Make → On Mat → 4.5 × 6.5 in. Material: <strong>Medium Cardstock 80 lb (216 gsm)</strong> for 180–220 gsm sheets.</li>
              <li>Load the Joy pen when asked; it draws first, then asks you to swap to the blade and cuts.</li>
              <li>Line up the card bottoms and stand the stack in a card holder. Thin foam tape between a few cards adds depth.</li>
            </ol>
          </details>
        </div>
      </aside>

      <main className="flex-grow p-4 md:p-8 overflow-auto">
        <div className="flex items-center gap-2 mb-6">
          {(['stack', 'cards'] as const).map(v => (
            <button key={v} onClick={() => setView(v)}
              className={`px-3 py-1.5 text-xs font-black rounded-full ${view === v ? 'bg-indigo-600 text-white' : 'bg-white text-slate-600 hover:bg-indigo-50'}`}>
              {v === 'stack' ? 'Stacked preview' : 'All cards'}
            </button>
          ))}
        </div>

        {!themeData ? (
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
              const piece = c.key === '00' ? 'Greeting cover' : theme.labels[parseInt(c.key) - 1];
              return (
                <div key={c.key} className="bg-white rounded-lg shadow-sm p-2 flex flex-col">
                  <CardPreview card={c} className="w-full" />
                  <div className="mt-2 flex items-center justify-between gap-2">
                    <div className="min-w-0">
                      <div className="text-xs font-black text-slate-700 truncate">{c.label}</div>
                      <div className="text-[10px] text-slate-400 truncate">{piece}</div>
                    </div>
                    <button onClick={() => downloadOne(c)} title={`Download ${c.fileName}`}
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

Assembly: stack January in front and December at the back (cover card in front of January),
line up the bottoms and stand them in a card holder. Remove each month as it ends and the
next layer of the scene comes forward.

Made with CalCraft - https://calcrafts.in
`;

export default CricutStudio;
