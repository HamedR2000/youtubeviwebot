// Marble race Shorts ("Who wins?") and their long compilation.
// buildMarble: one vertical Short from a model in marble/models.js (scenes/marble.html + audio/marble_audio.py).
// buildMarbleMix: a 16:9 video of several races in a row (each vertical race framed on a blurred copy of itself).
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const { renderTopic, getTimeline } = require('./render');
const { appendOutro } = require('./outro');
const MODELS = require('./marble/models.js');

const SCENE = path.join(__dirname, 'scenes', 'marble.html');
const dur = f => Number(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).toString().trim());

async function buildMarble(id, mp4, { browser }) {
  const work = mp4.replace(/\.mp4$/, '') + '.work';
  fs.mkdirSync(work, { recursive: true });
  const tl = await getTimeline(SCENE, id, browser);
  if (!tl) throw new Error('no race for ' + id);
  const tlFile = path.join(work, 'timeline.json'), wav = path.join(work, 'race.wav'), raw = path.join(work, 'raw.mp4');
  fs.writeFileSync(tlFile, JSON.stringify(tl));
  execFileSync('python3', [path.join(__dirname, 'audio', 'marble_audio.py'), tlFile, wav], { stdio: 'inherit' });
  const sounds = JSON.parse(fs.readFileSync(wav.replace(/\.wav$/, '.json'), 'utf8')).sounds;
  await renderTopic({ scene: SCENE, topic: id, out: raw, audio: wav, browser });
  // YouTube plays everything at about -14 LUFS: match the other videos
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', raw, '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
    '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-movflags', '+faststart', mp4]);
  fs.rmSync(work, { recursive: true, force: true });
  const subs = tl.says.flatMap(s => s.count
    ? ['Three!', 'Two!', 'One!', 'Go!'].map((w, k) => ({ text: w, start: tl.count[k], end: tl.count[k] + 0.7 }))
    : [{ text: s.text, start: s.at, end: s.at + Math.max(1, s.text.length * 0.08) }]);
  subs.sort((a, b) => a.start - b.start).forEach((s, k) => { if (subs[k + 1]) s.end = Math.min(s.end, subs[k + 1].start); });
  return { tl, sounds, subs, model: MODELS.find(m => m.id === id) };
}

const SHAPE_WORD = { triangle: 'triangles', circle: 'circles', square: 'squares', star: 'stars', hexagon: 'hexagons', heart: 'hearts', diamond: 'diamonds' };
const listOf = xs => xs.length < 2 ? xs.join('') : xs.slice(0, -1).join(', ') + ' and ' + xs[xs.length - 1];

function marbleLearn(model) {
  return ['colors', 'shapes', `counting to ${model.marbles.length}`, 'guessing and waiting'];
}

// the opening frame of the side panels for the 16:9 compilation (transparent PNG over the blurred race)
async function sidePanel(browser, out, { n, total, model }) {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  const dots = model.marbles.map(c => `<i style="background:${{ Red: '#FF4D4D', Orange: '#FF9A2E', Yellow: '#FFD21F', Green: '#2ECC71', Blue: '#3D8BFF', Purple: '#A55EEA', Pink: '#FF7EC8', White: '#F4F6FF', Brown: '#B07443' }[c]}"></i>`).join('');
  const html = out.replace(/\.png$/, '.html');
  fs.writeFileSync(html, `<html><head><style>
    @font-face { font-family: Fredoka; font-weight: 700; src: url(file://${path.join(__dirname, 'node_modules/@fontsource/fredoka/files/fredoka-latin-700-normal.woff2')}); }
    html,body{margin:0;width:1920px;height:1080px;background:transparent;font-family:Fredoka,sans-serif;font-weight:700}
    .p{position:absolute;top:0;width:656px;height:1080px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px;color:#fff;text-align:center}
    .l{left:0}.r{right:0}
    .big{font-size:96px;color:#FFD21F;-webkit-text-stroke:10px #1B1E3D;paint-order:stroke fill}
    .mid{font-size:64px;-webkit-text-stroke:8px #1B1E3D;paint-order:stroke fill;padding:0 40px;line-height:1.1}
    .dots i{display:inline-block;width:70px;height:70px;border-radius:50%;border:6px solid #1B1E3D;margin:0 8px}
  </style></head><body>
    <div class="p l"><div class="big">RACE ${n}</div><div class="mid">${model.title}</div><div class="mid" style="font-size:44px">${n} of ${total}</div></div>
    <div class="p r"><div class="big">WHO WINS?</div><div class="dots">${dots}</div><div class="mid">Pick a color!</div></div>
  </body></html>`);
  await page.goto('file://' + path.resolve(html)); // a file page, so the local font loads
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: out, omitBackground: true });
  await page.close();
}

async function buildMarbleMix({ ids, DATE, OUT, browser, outroMp4, outroSubs }) {
  const id = `marblemix-${DATE}`, mp4 = path.join(OUT, id + '.mp4'), work = path.join(OUT, id + '.work');
  fs.mkdirSync(work, { recursive: true });
  const parts = [], subs = [], chapters = [], races = [];
  let t = 0;
  for (const [k, mid] of ids.entries()) {
    const short = path.join(work, `${k}.mp4`), wide = path.join(work, `${k}-wide.mp4`), png = path.join(work, `${k}.png`);
    const r = await buildMarble(mid, short, { browser });
    await sidePanel(browser, png, { n: k + 1, total: ids.length, model: r.model });
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', short, '-i', png, '-filter_complex',
      '[0:v]split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=28:2,eq=brightness=-0.12[bg];' +
      '[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0[v1];[v1][1:v]overlay=0:0,fps=30,format=yuv420p,setsar=1[v]',
      '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-ac', '2', wide]);
    const d = dur(wide);
    chapters.push({ t, title: `Race ${k + 1}: ${r.model.title}` });
    for (const s of r.subs) subs.push({ text: s.text, start: s.start + t, end: s.end + t });
    races.push(r); parts.push(wide); t += d;
    console.log(`[marblemix] ${k + 1}/${ids.length} ${mid} ${d.toFixed(1)}s`);
  }
  const list = path.join(work, 'list.txt');
  fs.writeFileSync(list, parts.map(p => `file '${path.resolve(p)}'`).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-vf', 'fps=30,format=yuv420p,setsar=1',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-ac', '2', '-movflags', '+faststart', mp4]);
  fs.rmSync(work, { recursive: true, force: true });
  if (outroMp4) { appendOutro(mp4, outroMp4); for (const s of outroSubs) subs.push({ ...s, start: s.start + t, end: s.end + t }); }
  return { id, mp4, subs, chapters, races, duration: dur(mp4) };
}

module.exports = { buildMarble, buildMarbleMix, sidePanel, marbleLearn, SHAPE_WORD, listOf, MODELS };
