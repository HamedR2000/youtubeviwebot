// Build a long (16:9) episode: voices + music + timeline, then render frames and mux.
// Usage: node longvideo.js episodes/01-birthday.json out/ep.mp4 [--preview t1,t2,...] [--fps 30]
// Needs KOKORO_DIR (narration model) like daily.js.
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const path = require('path');
const fs = require('fs');

// The vertical Short of an episode: the hook (everything before the theme song), then the beats after the song
// until ~40-55 s, cut on beat edges. Returns [[from, to], ...] in episode time.
function shortSegments(tl, min = 40, max = 55) {
  const songAt = tl.beats.findIndex(b => b.do.some(a => a.song));
  const segs = []; let total = 0;
  if (songAt > 0) { segs.push([0, tl.beats[songAt].start]); total = tl.beats[songAt].start; }
  for (let i = songAt + 1; i < tl.beats.length && total < min; i++) {
    const b = tl.beats[i], len = (tl.beats[i + 1] ? tl.beats[i + 1].start : tl.duration) - b.start;
    if (total + len > max) break;
    const lastSeg = segs[segs.length - 1];
    if (lastSeg && Math.abs(lastSeg[1] - b.start) < 0.01) lastSeg[1] += len; else segs.push([b.start, b.start + len]);
    total += len;
  }
  return segs;
}

// short: true renders that 9:16 Short (with a 'watch the full episode' end card) instead of the 16:9 episode
async function buildEpisode(episodeFile, outFile, { fps = 30, preview = null, browser = null, short = false } = {}) {
  const work = outFile.replace(/\.mp4$/, '') + '.work';
  fs.mkdirSync(work, { recursive: true });
  execFileSync('python3', [path.join(__dirname, 'audio', 'episode_audio.py'), episodeFile, work], { stdio: 'inherit' });
  const timeline = JSON.parse(fs.readFileSync(path.join(work, 'timeline.json'), 'utf8'));

  const own = !browser;
  browser = browser || await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
  // several pages render frames side by side (each page has its own renderer process), then the frames are written in order
  const nPages = preview ? 1 : Math.max(1, Number(process.env.RENDER_PAGES || Math.min(4, require('os').cpus().length)));
  const pages = [];
  for (let k = 0; k < nPages; k++) {
    const pg = await browser.newPage({ viewport: short ? { width: 1080, height: 1920 } : { width: 1920, height: 1080 } });
    await pg.goto('file://' + path.join(__dirname, 'scenes', 'episode.html') + (short ? '?v=1' : ''));
    pages.push(pg);
  }
  const page = pages[0];
  const segs = short ? shortSegments(timeline) : [[0, timeline.duration]];
  const outLen = segs.reduce((a, [f, e]) => a + e - f, 0);
  const srcTime = T => { let o = 0; for (const [f, e] of segs) { if (T < o + e - f) return f + T - o; o += e - f; } return segs[segs.length - 1][1]; };
  // audio of the cut: each piece with a 40 ms fade at its edges, then a fade-out at the end
  const audioFilter = short ? segs.map(([f, e], i) => `[1:a]atrim=${f.toFixed(3)}:${e.toFixed(3)},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st=${(e - f - 0.04).toFixed(3)}:d=0.04[s${i}]`).join(';')
    + `;${segs.map((_, i) => `[s${i}]`).join('')}concat=n=${segs.length}:v=0:a=1,afade=t=out:st=${(outLen - 1.5).toFixed(3)}:d=1.5,loudnorm=I=-14:TP=-1.0:LRA=9[a]` : null;
  for (const pg of pages) { await pg.evaluate(() => document.fonts.ready); await pg.evaluate(tl => window.setup(tl), timeline); }

  if (preview) {
    for (const t of preview) {
      await page.evaluate(x => window.render(x), t);
      await page.screenshot({ path: outFile.replace(/\.mp4$/, `-${t}s.png`) });
    }
  } else {
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
      '-i', path.join(work, 'audio.wav'), '-vf', 'eq=saturation=1.18:contrast=1.04', '-c:v', 'libx264', '-preset', 'medium', '-tune', 'animation', '-crf', '17', '-pix_fmt', 'yuv420p',
      '-movflags', '+faststart', ...(short ? ['-filter_complex', audioFilter, '-map', '0:v', '-map', '[a]'] : ['-af', 'loudnorm=I=-14:TP=-1.0:LRA=9']), '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-shortest', outFile], { stdio: ['pipe', 'inherit', 'inherit'] });
    const frames = Math.round(outLen * fps);
    const shot = async (pg, i) => {
      await pg.evaluate(([x, k]) => { window.render(x); if (window.endCard) window.endCard(k); }, [srcTime(i / fps), short ? ((i / fps) - (outLen - 3)) / 0.4 : 0]);
      return pg.screenshot({ type: 'jpeg', quality: 95 });
    };
    for (let i0 = 0; i0 < frames; i0 += nPages) {
      const bufs = await Promise.all(pages.slice(0, Math.min(nPages, frames - i0)).map((pg, k) => shot(pg, i0 + k)));
      for (let k = 0; k < bufs.length; k++) {
        if (!ff.stdin.write(bufs[k])) await new Promise(r => ff.stdin.once('drain', r));
        if ((i0 + k) % 900 === 0) console.log(`  frame ${i0 + k}/${frames}`);
      }
    }
    ff.stdin.end();
    const code = await new Promise(r => ff.on('close', r));
    if (code !== 0) throw new Error('ffmpeg failed');
  }
  for (const pg of pages) await pg.close(); if (own) await browser.close();
  return short ? { ...timeline, segs, duration: outLen, srcTime } : timeline;
}

module.exports = { buildEpisode, shortSegments };

if (require.main === module) {
  const a = process.argv.slice(2);
  const pv = a.includes('--preview') ? a[a.indexOf('--preview') + 1].split(',').map(Number) : null;
  buildEpisode(a[0], a[1], { preview: pv }).then(tl => console.log(`done: ${tl.title} (${tl.duration.toFixed(1)}s)`)).catch(e => { console.error(e); process.exit(1); });
}
