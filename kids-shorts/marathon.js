// Marathon: one long (~14 min while the channel has the 15 min upload limit) 16:9 video joining already-published
// long episodes of one kind (trips, Mama & Milo, Doodle Town, songs), taken from the Release files (no re-render).
// Each episode's end card is cut off; a title card opens the video and one end card closes it. Chapters per episode.
// Every other marathon is Mama & Milo; otherwise the kind rotates (the one whose last marathon is oldest goes next) and episodes least used in earlier marathons go first.
// Usage (CI): node marathon.js <releases-dir> <date> <out-dir> [kind]
//   <releases-dir>/<tag>/{batch.json,uploaded.json,<id>.mp4,<id>.srt}  (downloaded by the workflow)
// Writes <out-dir>/marathon-<kind>-<date>.{mp4,srt,json}; the json is the batch.json entry.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const path = require('path');
const fs = require('fs');
const { shot, ff, dur } = require('./compile');
const { renderOutro, OUTRO_SUBS } = require('./outro');
const { renderThumbnail, marathonThumbEp } = require('./thumbnail');

const END_CARD = 6.8; // seconds of end card at the end of every long video (outro.html DURATION)
const HARD_LIMIT = 14.5 * 60; // YouTube rejects videos over 15 min until the channel has "intermediate features"
const INTRO = 6;
// kind: [id prefix, label, title emoji, hashtag, what the child learns]
const KINDS = {
  trip: ['trip-', 'Doodle Pals Trips', '🚌', '#fieldtrip', 'places around the world, animals, new words, counting and songs'],
  home: ['home-', 'Mama & Milo', '🏠', '#mamaandmilo', 'everyday life, feelings, kindness, counting and songs'],
  town: ['town-', 'Doodle Town', '🏘️', '#doodletown', 'friendship, sharing, solving little problems, counting and songs'],
  song: ['song-', 'Doodle Pals Songs', '🎵', '#kidssongs', 'daily routines, action words and singing along'],
};

// 15 relevant hashtags from the start, like daily.js (YouTube drops all of them above 60; 15 is the safe maximum)
const KIND_TAGS = {
  trip: ['fieldtrip', 'virtualfieldtrip'], home: ['mamaandmilo', 'everydaylife', 'firstwords'],
  town: ['doodletown', 'cartoonseries'], song: ['kidssongs', 'songsforkids', 'singalong', 'toddlersongs'],
};
const STORY_TAGS = ['kidscartoon', 'cartoonforkids', 'toddlerlearning', 'preschoollearning', 'learnenglish', 'kidslearning', 'educationalvideos', 'kidsvideos', 'longvideoforkids', 'toddlervideos'];
function episodeHashtags(id) {
  for (const dir of ['trips', 'home', 'series', 'songs']) {
    const d = path.join(__dirname, dir);
    if (!fs.existsSync(d)) continue;
    for (const f of fs.readdirSync(d).filter(f => f.endsWith('.json'))) {
      try { const ep = JSON.parse(fs.readFileSync(path.join(d, f), 'utf8')); if (ep.id === id) return ep.hashtags || []; } catch (e) { /* not an episode */ }
    }
  }
  return [];
}
function marathonTags(kind, kindTag, ids) {
  const tag = w => '#' + String(w).toLowerCase().replace(/[^a-z0-9]/g, '');
  const ws = ['kidscartoon', kindTag, 'doodlepals', 'kidsmarathon', ...ids.flatMap(episodeHashtags), ...(KIND_TAGS[kind] || []), ...STORY_TAGS];
  return [...new Set(ws.map(tag).filter(t => t.length > 2))].slice(0, 15).join(' ');
}

function readSrt(f) {
  if (!fs.existsSync(f)) return [];
  const t = s => { const [h, m, r] = s.split(':'); const [sec, ms] = r.split(','); return +h * 3600 + +m * 60 + +sec + +ms / 1000; };
  return fs.readFileSync(f, 'utf8').split(/\n\n+/).map(b => b.trim().split('\n')).filter(l => l.length >= 3)
    .map(l => { const [a, b] = l[1].split(' --> '); return { start: t(a), end: t(b), text: l.slice(2).join(' ') }; });
}
function writeSrt(file, subs) {
  const ts = x => { const ms = Math.round(x * 1000); const p = (n, w = 2) => String(n).padStart(w, '0');
    return `${p(Math.floor(ms / 3600000))}:${p(Math.floor(ms / 60000) % 60)}:${p(Math.floor(ms / 1000) % 60)},${p(ms % 1000, 3)}`; };
  fs.writeFileSync(file, subs.sort((a, b) => a.start - b.start).map((s, i) => `${i + 1}\n${ts(s.start)} --> ${ts(s.end)}\n${s.text}\n`).join('\n'));
}
// "Let's Go to China! 🐼 China And The Great Wall for Kids | Doodle Pals" -> "Let's Go to China!"
const shortName = title => title.split('|')[0].replace(/[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{FE0F}\u{200D}].*$/u, '').trim();

(async () => {
  const [relDir, DATE, OUT] = process.argv.slice(2, 5).map((x, i) => i === 1 ? x : path.resolve(x));
  const want = process.argv[5];
  fs.mkdirSync(OUT, { recursive: true });
  // every published long episode we have the file of, with its title
  const have = {};
  for (const tag of fs.readdirSync(relDir).sort()) {
    const d = path.join(relDir, tag), up = path.join(d, 'uploaded.json'), bf = path.join(d, 'batch.json');
    if (!fs.existsSync(up) || !fs.existsSync(bf)) continue;
    const titles = Object.fromEntries((JSON.parse(fs.readFileSync(bf, 'utf8')).videos || []).map(v => [v.id, v.title]));
    for (const u of JSON.parse(fs.readFileSync(up, 'utf8'))) {
      const mp4 = path.join(d, u.id + '.mp4');
      if (fs.existsSync(mp4) && titles[u.id]) have[u.id] = { mp4, srt: path.join(d, u.id + '.srt'), title: titles[u.id], tag };
    }
  }
  // earlier marathons: when each kind last had one, how often each episode was used
  const kindLast = {}, epUses = {}, epLast = {};
  for (const tag of fs.readdirSync(relDir)) {
    const f = path.join(relDir, tag, 'batch.json');
    if (!fs.existsSync(f)) continue;
    for (const v of JSON.parse(fs.readFileSync(f, 'utf8')).videos || []) {
      const m = /^marathon-(\w+)-(\d{4}-\d{2}-\d{2})/.exec(v.id);
      if (!m || m[2] === DATE) continue;
      kindLast[m[1]] = [kindLast[m[1]] || '', m[2]].sort().pop();
      for (const id of v.compiled || []) { epUses[id] = (epUses[id] || 0) + 1; epLast[id] = [epLast[id] || '', m[2]].sort().pop(); }
    }
  }
  const avail = k => Object.keys(have).filter(id => id.startsWith(KINDS[k][0]));
  const kinds = (want ? [want] : Object.keys(KINDS)).filter(k => KINDS[k] && avail(k).length >= 2)
    .sort((a, b) => (kindLast[a] || '').localeCompare(kindLast[b] || '') || Object.keys(KINDS).indexOf(a) - Object.keys(KINDS).indexOf(b));
  if (!kinds.length) { console.log('[marathon] not enough published long episodes'); return; }
  // Mama & Milo marathons do best: every other marathon is Mama & Milo, the rest rotate
  const lastKind = Object.keys(kindLast).sort((a, b) => kindLast[b].localeCompare(kindLast[a]))[0];
  if (!want && lastKind && lastKind !== 'home' && kinds.includes('home')) kinds.unshift(...kinds.splice(kinds.indexOf('home'), 1));
  const kind = kinds[0], [, label, emoji, tagLine, learn] = KINDS[kind];
  // least used first, then least recently used, then the oldest episode; fill up to the limit
  const order = avail(kind).sort((a, b) => (epUses[a] || 0) - (epUses[b] || 0) || (epLast[a] || '').localeCompare(epLast[b] || '') || a.localeCompare(b));
  const room = HARD_LIMIT - INTRO - END_CARD - 2;
  const chosen = [];
  let est = 0;
  for (const id of order) { const len = dur(have[id].mp4) - END_CARD; if (est + len <= room) { chosen.push(id); est += len; } }
  if (chosen.length < 2) { console.log('[marathon] fewer than 2 episodes fit'); return; }
  chosen.sort(); // in episode order
  if (process.env.MARATHON_DRY) { console.log(`[marathon] ${kind}: ${chosen.join(' ')} ~${Math.round(est / 60)} min`); return; }

  const id = `marathon-${kind}-${DATE}`, work = path.join(OUT, id + '.work');
  fs.mkdirSync(work, { recursive: true });
  const browser = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
  const parts = [], subs = [], chapters = [];
  const names = chosen.map(e => shortName(have[e].title));

  const introWav = path.join(work, 'intro.wav'), introPng = path.join(work, 'intro.png'), introMp4 = path.join(work, 'intro.mp4');
  execFileSync('python3', [path.join(__dirname, 'audio', 'card_audio.py'), introWav, String(INTRO), `Hi friends! ${chosen.length} ${label} episodes in a row! Let's watch together!`], { stdio: 'inherit' });
  await shot(browser, { mode: 'intro', title: `${label} Marathon!`, sub: `${chosen.length} episodes in a row!`, hue: 200, ...(kind === 'home' ? { cast: 'mama' } : {}) }, introPng); // the names overflow the card
  await renderThumbnail(marathonThumbEp(id, label, chosen.length, chosen), path.join(OUT, `${id}.jpg`), browser);
  ff(['-loop', '1', '-framerate', '30', '-i', introPng, '-i', introWav, '-t', String(INTRO), '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '44100', '-ac', '2', introMp4]);
  parts.push(introMp4); subs.push(...JSON.parse(fs.readFileSync(introWav + '.subs.json', 'utf8')));
  chapters.push([0, 'Intro']);
  let at = dur(introMp4);
  for (const [i, e] of chosen.entries()) {
    const src = have[e], len = dur(src.mp4) - END_CARD, part = path.join(work, `${e}.mp4`);
    ff(['-i', src.mp4, '-t', String(len), '-vf', 'scale=1920:1080,setsar=1,fps=30,format=yuv420p', '-af', `afade=t=out:st=${Math.max(0, len - 0.6)}:d=0.6`,
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-c:a', 'aac', '-ar', '44100', '-ac', '2', part]);
    chapters.push([at, names[i]]);
    for (const s of readSrt(src.srt)) if (s.start < len) subs.push({ text: s.text, start: s.start + at, end: Math.min(s.end, len) + at });
    parts.push(part); at += dur(part);
    console.log(`  [marathon] ${i + 1}/${chosen.length} ${e}`);
  }
  const outroMp4 = path.join(work, 'outro.mp4');
  await renderOutro('landscape', outroMp4, { browser });
  parts.push(outroMp4); for (const s of OUTRO_SUBS) subs.push({ ...s, start: s.start + at, end: s.end + at });
  await browser.close();

  const list = path.join(work, 'list.txt');
  fs.writeFileSync(list, parts.map(p => `file '${p.replace(/'/g, "'\\''")}'`).join('\n'));
  const out = path.join(OUT, `${id}.mp4`);
  ff(['-f', 'concat', '-safe', '0', '-i', list, '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', '-r', '30',
    '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-ac', '2', '-movflags', '+faststart', out]);
  fs.rmSync(work, { recursive: true, force: true });
  writeSrt(path.join(OUT, `${id}.srt`), subs);

  const ts = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
  const realMin = Math.round(dur(out) / 60);
  const meta = {
    id, file: path.basename(out), captions: `${id}.srt`, thumbnail: `${id}.jpg`, long: true, compiled: chosen,
    title: [`${label} Marathon ${emoji} ${names.map(n => n.replace(/!$/, '')).join(' + ')} | ${realMin} Minutes for Kids`,
      `${label} Marathon ${emoji} ${chosen.length} Episodes in a Row | ${realMin} Minutes for Kids`].find(x => [...x].length <= 100) || `${label} Marathon ${emoji}`,
    description: [
      `${realMin} minutes of ${label}! ${chosen.length} episodes in a row, perfect for the big screen.`,
      '',
      `🎯 What your child learns: ${learn}.`,
      '',
      ...chapters.map(([s, n]) => `${ts(s)} ${n}`),
      '',
      'Gentle, original 2D animation in simple English for kids aged 2–6.',
      '',
      marathonTags(kind, tagLine, chosen),
    ].join('\n'),
    tags: [`${label.toLowerCase()} marathon`, 'kids cartoon', 'cartoons for toddlers', 'long video for kids', 'preschool learning', 'educational videos for kids', 'learn english for kids', 'Doodle Pals'],
    categoryId: '27', madeForKids: true,
  };
  fs.writeFileSync(path.join(OUT, `${id}.json`), JSON.stringify(meta, null, 2));
  console.log(`[marathon] ${id}: ${chosen.length} episodes, ${realMin} min`);
})().catch(e => { console.error(e); process.exit(1); });
