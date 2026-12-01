// Build a Doodle Pals song video (16:9): audio/song_audio.py makes the soundtrack and the timeline,
// scenes/song.html draws it frame by frame.
// Usage: node song.js songs/01-bath-time.json out.mp4 [--preview t1,t2]   (needs KOKORO_DIR)
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const path = require('path');
const fs = require('fs');

// short: true makes a vertical 9:16 Short of the song's start (intro, chorus, first verse, chorus) with a
// 'watch the full song' end card; the soundtrack fades out at the cut.
async function buildSong(songFile, outFile, { fps = 30, preview = null, browser = null, short = false } = {}) {
  const work = outFile.replace(/\.mp4$/, '') + '.work';
  fs.mkdirSync(work, { recursive: true });
  execFileSync('python3', [path.join(__dirname, 'audio', 'song_audio.py'), songFile, work], { stdio: 'inherit' });
  const timeline = JSON.parse(fs.readFileSync(path.join(work, 'timeline.json'), 'utf8'));
  const wav = path.join(work, 'audio.wav');
  const choruses = timeline.sections.filter(s => s.kind === 'chorus');
  const end = short ? Math.min(58, (choruses[1] || choruses[0]).end + 0.3) : timeline.duration;
  const own = !browser;
  browser = browser || await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
  const page = await browser.newPage({ viewport: short ? { width: 1080, height: 1920 } : { width: 1920, height: 1080 } });
  await page.goto('file://' + path.join(__dirname, 'scenes', 'song.html') + (short ? '?v=1' : ''));
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(([tl, e]) => { if (e) window.SHORT_END = e; window.setup(tl); }, [timeline, short ? end : 0]);
  if (preview) {
    for (const t of preview) { await page.evaluate(x => window.render(x), t); await page.screenshot({ path: outFile.replace(/\.mp4$/, `-${t}s.png`) }); }
  } else {
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', short ? 'mjpeg' : 'png', '-i', '-', '-i', wav,
      '-vf', 'eq=saturation=1.18:contrast=1.04', '-c:v', 'libx264', '-preset', 'medium', '-tune', 'animation', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-af', (short ? `atrim=0:${end},afade=t=out:st=${(end - 1.7).toFixed(2)}:d=1.7,` : '') + 'loudnorm=I=-14:TP=-1.0:LRA=9', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-shortest', outFile],
      { stdio: ['pipe', 'inherit', 'inherit'] });
    const frames = Math.round(end * fps);
    for (let i = 0; i < frames; i++) {
      await page.evaluate(x => window.render(x), i / fps);
      const buf = await page.screenshot(short ? { type: 'jpeg', quality: 95 } : { type: 'png' });  // 9:16 PNG frames were 2 s each in CI
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (i % 900 === 0) console.log(`  frame ${i}/${frames}`);
    }
    ff.stdin.end();
    if (await new Promise(r => ff.on('close', r)) !== 0) throw new Error('ffmpeg failed');
  }
  await page.close(); if (own) await browser.close();
  return short ? { ...timeline, duration: end } : timeline;
}

module.exports = { buildSong };

if (require.main === module) {
  const a = process.argv.slice(2), flag = (k, d) => a.includes(k) ? a[a.indexOf(k) + 1] : d;
  const pv = flag('--preview', null);
  buildSong(a[0], a[1], { preview: pv && pv.split(',').map(Number) })
    .then(tl => console.log(`done: ${tl.title} (${tl.duration.toFixed(1)}s)`)).catch(e => { console.error(e); process.exit(1); });
}
