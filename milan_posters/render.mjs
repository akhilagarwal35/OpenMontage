// Render output/<date>/pN/poster.html -> poster.jpg (2160x2700, 2x of 1080x1350)
// Usage: node render.mjs output/2026-12-13
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch { playwright = require('/opt/node22/lib/node_modules/playwright'); }
const dir = path.resolve(process.argv[2]);
const browser = await playwright.chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
for (const slot of fs.readdirSync(dir).filter(d => /^p\d+$/.test(d)).sort()) {
  const html = path.join(dir, slot, 'poster.html');
  if (!fs.existsSync(html)) { console.log('skip (no poster.html):', slot); continue; }
  await page.goto('file://' + html, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(400);
  const out = path.join(dir, slot, 'poster.jpg');
  await page.screenshot({ path: out, type: 'jpeg', quality: 92, clip: { x: 0, y: 0, width: 1080, height: 1350 } });
  const overflow = await page.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight]);
  console.log('rendered', out, overflow[0] > 1080 || overflow[1] > 1350 ? `WARNING page overflows: ${overflow}` : '');
}
await browser.close();
