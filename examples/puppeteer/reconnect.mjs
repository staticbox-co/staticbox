import puppeteer from 'puppeteer-core';

const exampleUrl = 'https://example.com/';
const mode = process.argv[2];
const apiKey = process.env.STATICBOX_KEY;

if (!['open', 'resume'].includes(mode)) throw new Error('Usage: node reconnect.mjs open|resume');
if (!apiKey) throw new Error('Set STATICBOX_KEY to your StaticBox API key.');

const browser = await puppeteer.connect({
  browserWSEndpoint: 'wss://staticbox.co/cdp',
  headers: { Authorization: `Bearer ${apiKey}` },
  defaultViewport: null,
});

try {
  let page;
  if (mode === 'open') {
    page = await browser.newPage();
    const response = await page.goto(exampleUrl, { waitUntil: 'domcontentloaded' });
    if (!response?.ok()) throw new Error(`Example Domain returned HTTP ${response?.status() ?? 'unknown'}.`);
  } else {
    page = (await browser.pages()).find(tab => tab.url() === exampleUrl);
    if (!page) throw new Error('Example Domain tab not found. Run open first.');
  }
  console.log(`${page.url()} | ${await page.title()}`);
} finally {
  browser.disconnect();
}
