// Thumbnails for marathons uploaded before marathon.js made them.
// Usage: node tools/marathon_thumbs.js <batch_dir> <thumb_dir>  -> <thumb_dir>/<marathon id>.jpg
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { renderThumbnail, marathonThumbEp } = require('../thumbnail');

(async () => {
  const [dir, out] = process.argv.slice(2);
  const batch = JSON.parse(fs.readFileSync(path.join(dir, 'batch.json'), 'utf8'));
  const todo = batch.videos.filter(v => v.id.startsWith('marathon-') && !fs.existsSync(path.join(dir, v.id + '.jpg')));
  if (!todo.length) return;
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
  for (const v of todo) {
    const label = v.title.split(' Marathon')[0];
    const n = (v.compiled || []).length || (v.description.match(/^\d+:\d\d (?!Intro)/gm) || []).length;
    await renderThumbnail(marathonThumbEp(v.id, label, n), path.join(out, v.id + '.jpg'), browser);
    console.log('thumbnail', v.id, '-', label, n);
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
