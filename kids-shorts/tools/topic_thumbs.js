// Topic thumbnails for long videos already uploaded: the episode's own drawings (see thumbnail.js), marathons included.
// Usage: node tools/topic_thumbs.js <batch_dir> <thumb_dir>  -> <thumb_dir>/<video id>.jpg
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { renderThumbnail, findEpisode, marathonThumbEp } = require('../thumbnail');

(async () => {
  const [dir, out] = process.argv.slice(2);
  const batch = JSON.parse(fs.readFileSync(path.join(dir, 'batch.json'), 'utf8'));
  fs.mkdirSync(out, { recursive: true });
  let browser = null;
  for (const v of batch.videos.filter(v => v.long)) {
    let ep = null;
    if (v.id.startsWith('marathon-')) {
      const label = v.title.split(' Marathon')[0];
      const n = (v.compiled || []).length || (v.description.match(/^\d+:\d\d (?!Intro)/gm) || []).length;
      ep = marathonThumbEp(v.id, label, n, v.compiled || []);
    } else if ((ep = findEpisode(v.id))) {
      ep = { ...ep, id: v.id.startsWith('episode-') ? ep.id : v.id };
    }
    if (!ep) continue; // marble mixes, bedtime, compilations: keep the thumbnail they have
    browser = browser || await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
    await renderThumbnail(ep, path.join(out, v.id + '.jpg'), browser);
    console.log('thumbnail', v.id);
  }
  if (browser) await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
