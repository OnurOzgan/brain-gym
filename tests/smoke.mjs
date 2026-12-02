// Smoke test: data files parse and look sane, and the app opens every tab without errors.
import { chromium } from 'playwright';
import fs from 'node:fs';
const fail = [];
const J = f => { try { return JSON.parse(fs.readFileSync(`data/${f}.json`, 'utf8')); } catch (e) { fail.push(`${f}.json: ${e.message}`); return null; } };
for (const f of ['gk','en','wf','rs','es','ar','sb','nw']) {
  const qs = J(f); if (!Array.isArray(qs)) continue;
  qs.forEach((q, i) => {
    const okLen = q.o && (q.o.length === 4 || (q.o.length === 3 && q.o.join() === 'True,False,Cannot say'));
    if (!q.q || !okLen || new Set(q.o).size !== q.o.length || !(q.a >= 0 && q.a < q.o.length) || !q.en || !q.tr) fail.push(`${f}.json #${i}: bad question`);
  });
}
const b = J('brief');
if (b && (!b.date || !Array.isArray(b.items) || !b.items.length)) fail.push('brief.json: missing date/items');
for (const f of ['rr','dl','rd','tl','wg','hl','bn','nw-archive']) J(f);

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
page.on('pageerror', e => fail.push('page error: ' + e.message));
await page.goto('http://localhost:8080/');
await page.evaluate(() => localStorage.setItem('braingym_v1', JSON.stringify({ welcomed: true, stats: {} })));
await page.reload(); await page.waitForTimeout(2500);
for (const tab of ['today','play','learn','think','progress']) {
  await page.evaluate(t => goTab(t), tab); await page.waitForTimeout(400);
  const n = await page.evaluate(() => (document.querySelector('#app main')?.innerText || '').trim().length);
  if (n < 40) fail.push(`tab ${tab}: looks empty`);
}
await page.evaluate(() => settingsScreen()); await page.waitForTimeout(300);
await browser.close();
if (fail.length) { console.error('SMOKE TEST FAILED\n' + fail.join('\n')); process.exit(1); }
console.log('Smoke test passed');
