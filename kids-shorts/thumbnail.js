// Episode thumbnails (1280x720 JPEG) for YouTube: the headline on the left, the episode's own topic drawings big on the right, the pals in front.
// Usage: node thumbnail.js <episode.json> <out.jpg>
const fs = require('fs');
const path = require('path');

// "ABC Adventures: Letters K to O" -> headline "ABC Adventures", sub "Letters K to O"
function thumbText(ep) {
  const m = ep.title.match(/^(.*?[!?:])\s*(.*)$/);
  const head = (m ? m[1] : ep.title).replace(/:$/, '').trim();
  let sub = m && m[2];
  if (!sub) { // the first things it teaches, as many as fit on the ribbon
    const learn = ep.learn || [];
    sub = learn.slice(0, 2).join(' • ');
    if (sub.length > 38) sub = learn[0] || '';
  }
  return { head, sub };
}

// the drawings that show the topic: ep.thumbArt if set, else the props shown most often (letter cards only in ABC episodes), else a song's prop
function topicArt(ep, n = 3) {
  if (ep.thumbArt) return ep.thumbArt.slice(0, n);
  const count = new Map();
  for (const b of ep.beats || []) for (const a of b.do || []) if (a && typeof a.show === 'string') count.set(a.show, (count.get(a.show) || 0) + 1);
  let keys = [...count.entries()].sort((a, b) => b[1] - a[1]).map(([k]) => k);
  if (!/ABC|letter/i.test(ep.title)) keys = keys.filter(k => !k.startsWith('abc-'));
  if (!keys.length && ep.prop) keys = [ep.prop];
  return keys.slice(0, n);
}

// episode scripts by id (batch ids: episode-<id> for the first stories, the id itself for the rest)
let EPS = null;
function findEpisode(id) {
  if (!EPS) {
    EPS = new Map();
    for (const dir of ['episodes', 'home', 'series', 'trips', 'songs']) {
      const d = path.join(__dirname, dir);
      if (!fs.existsSync(d)) continue;
      for (const f of fs.readdirSync(d).filter(f => f.endsWith('.json'))) {
        try { const ep = JSON.parse(fs.readFileSync(path.join(d, f), 'utf8')); if (ep.id) EPS.set(dir === 'episodes' ? 'episode-' + ep.id : ep.id, ep); } catch (e) { /* not a script */ }
      }
    }
  }
  return EPS.get(id) || EPS.get('episode-' + id);
}

// draw each art key with the episode scene's own drawing code; returns [{ markup, bbox }]
const artPages = new WeakMap();
async function drawTopicArt(keys, browser) {
  if (!keys.length) return [];
  let page = artPages.get(browser);
  if (!page) {
    page = await browser.newPage();
    await page.goto('file://' + path.join(__dirname, 'scenes', 'episode.html'));
    artPages.set(browser, page);
  }
  return page.evaluate(keys => keys.map(k => {
    try {
      const g = drawArt(artOf(k), document.getElementById('s'));
      const b = g.getBBox(); const markup = g.innerHTML; g.remove();
      return b.width && b.height ? { key: k, markup, bbox: [b.x, b.y, b.width, b.height] } : null;
    } catch (e) { return null; } // not a drawing the episode scene knows (e.g. some song props)
  }).filter(Boolean), keys);
}

async function renderThumbnail(ep, out, browser) {
  const own = !browser;
  browser = browser || await require('playwright').chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
  const { head, sub } = thumbText(ep);
  const hue = [...ep.id].reduce((h, c) => (h * 31 + c.charCodeAt(0)) % 360, 7);
  const art = await drawTopicArt(ep.art || topicArt(ep), browser);
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  await page.goto('file://' + path.join(__dirname, 'scenes', 'thumbnail.html') + `?title=${encodeURIComponent(head)}&sub=${encodeURIComponent(sub)}&hue=${hue}${ep.id.startsWith('home-') ? '&cast=mama' : ''}`);
  await page.evaluate(art => window.renderThumb(art), art);
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: out, type: 'jpeg', quality: 90 });
  await page.close(); if (own) await browser.close();
  return out;
}

// a marathon: '<Label> Marathon!' as the headline, the episode count below, one drawing from each of the first episodes; Mama & Milo marathons (marathon-home-*) show Mama and Milo
const marathonThumbEp = (id, label, n, compiled = []) => ({
  id: id.startsWith('marathon-home-') ? `home-${id}` : id,
  title: `${label.replace(/^Doodle Pals /, '')} Marathon! ${n} Episodes in a Row`,
  art: [...new Set(compiled.map(c => findEpisode(c)).filter(Boolean).map(e => topicArt(e, 1)[0]).filter(Boolean))].slice(0, 3),
});

module.exports = { renderThumbnail, thumbText, topicArt, findEpisode, marathonThumbEp };

if (require.main === module) {
  const [epFile, out] = process.argv.slice(2);
  renderThumbnail(require(path.resolve(epFile)), out).then(o => console.log('wrote', o)).catch(e => { console.error(e); process.exit(1); });
}
