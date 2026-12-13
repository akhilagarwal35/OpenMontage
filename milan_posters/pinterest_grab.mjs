// Open public Pinterest "ideas" pages in a real browser (like a normal visitor) and list the poster images shown.
// Usage: node pinterest_grab.mjs out.json <url> [<url> ...]
import { createRequire } from 'module';
import fs from 'fs';
const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const [out, ...urls] = process.argv.slice(2);
const browser = await pw.chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 1600 } });
const all = [];
for (const url of urls) {
  try {
    await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
    await page.waitForTimeout(6000);
    const imgs = await page.$$eval('img', is => is.map(i => {
      const set = (i.srcset || '').split(',').map(s => s.trim().split(' ')[0]).filter(Boolean);
      return { src: set.length ? set[set.length - 1] : i.src, w: i.naturalWidth, h: i.naturalHeight };
    }).filter(x => x.src.includes('pinimg.com') && x.w >= 200 && x.h >= x.w));
    imgs.forEach((x, k) => { x.page = url; x.rank = k; });
    console.log(url, imgs.length);
    all.push(...imgs);
  } catch (e) { console.log('failed', url, e.message); }
}
fs.writeFileSync(out, JSON.stringify(all, null, 1));
await browser.close();
