import assert from 'node:assert/strict';
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { createServer } from 'node:http';
import { chromium } from 'playwright-core';

const html = readFileSync('evidence/index.html');
const server = createServer((request, response) => {
  if (request.url === '/webcraft-agent/?run=motion') {
    response.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
    response.end(html);
  } else {
    response.writeHead(404).end();
  }
});
await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
const url = 'http://127.0.0.1:' + server.address().port + '/webcraft-agent/';
const browser = await chromium.launch({ channel: 'chrome' });
try {
  const page = await browser.newPage({ viewport: { width: 1440, height: 940 }, reducedMotion: 'reduce' });
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  await page.route('**/*', route =>
    route.request().url() === url + '?run=motion' ? route.continue() : route.abort());
  await page.goto(url + '?run=motion');
  const skills = readdirSync('skills').filter(name => existsSync('skills/' + name + '/SKILL.md')).sort();
  const nodes = await page.locator('.node').evaluateAll(nodes => nodes.map(n => n.dataset.skill).sort());
  assert.deepEqual(nodes, skills);
  const runs = await page.evaluate(() => recordings);
  const covered = new Set();
  let total = 0;
  for (const [key, { events }] of Object.entries(runs)) {
    await page.selectOption('#capture', key);
    await page.click('#play');
    const displayed = await page.evaluate(() => frames.map((frame, index) => {
      seek(index);
      return [document.querySelector('.node.current').dataset.skill,
              document.querySelector('#explanation').textContent];
    }));
    assert.deepEqual(displayed, events.map(event => [event.name, event.text]));
    for (const event of events) if (event.kind === 'load') covered.add(event.name);
    total += events.length;
    await page.click('#exit');
  }
  assert.deepEqual([...covered].sort(), skills);
  for (const [name, width, height] of [['desktop', 1440, 940], ['mobile', 390, 844]]) {
    await page.setViewportSize({ width, height });
    await page.goto(url + '?run=motion');
    await page.click('#play');
    await page.click('#jump');
    await page.click('#next');
    assert.equal(await page.innerText('#current'), 'video-optimizer · load');
    await page.screenshot({ path: 'evidence/' + name + '.png', fullPage: true });
  }
  assert.deepEqual(errors, []);
  console.log(skills.length, 'skills,', Object.keys(runs).length, 'recordings,', total,
              'events checked. Desktop and mobile playback passed.');
} finally {
  await browser.close();
  server.close();
}
