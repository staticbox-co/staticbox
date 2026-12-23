import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { join } from 'node:path';
import puppeteer from 'puppeteer-core';

const exampleUrl = 'https://example.com/';
const mode = process.argv[2];

if (!['open', 'resume'].includes(mode)) throw new Error('Usage: node reconnect.mjs open|resume');
const apiKey = process.env.STATICBOX_KEY || savedKey() || (await startFree());

const browser = await puppeteer.connect({
  browserWSEndpoint: 'wss://staticbox.co/cdp',
  headers: { Authorization: `Bearer ${apiKey}` },
  defaultViewport: null,
}).catch(explain);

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

function savedKey() {
  try {
    return readFileSync(join(homedir(), '.config', 'staticbox', 'key'), 'utf8').trim();
  } catch {
    return undefined;
  }
}

async function startFree() {
  const response = await fetch('https://staticbox.co/api/start?ref=puppeteer_reconnect', { method: 'POST' });
  if (!response.ok) throw new Error(`StaticBox returned HTTP ${response.status}. Try again in a moment.`);
  const { api_key: key, claim_url: link } = await response.json();
  const folder = join(homedir(), '.config', 'staticbox');
  mkdirSync(folder, { recursive: true, mode: 0o700 });
  writeFileSync(join(folder, 'key'), key + '\n', { mode: 0o600 });
  console.log(`Your browser is running, free for 5 minutes. Watch it here, and add an email there to keep it free for 7 days, no card:\n${link}\n`);
  return key;
}

async function explain(error) {
  const response = await fetch('https://staticbox.co/api/me', { headers: { Authorization: `Bearer ${apiKey}` } }).catch(() => undefined);
  const account = await response?.json().catch(() => undefined);
  const link = account?.claim_url;
  console.error(link ? `The free minutes are over. Add an email to keep this browser free for 7 days, no card: ${link}` : account?.say_to_human || error.message);
  process.exit(1);
}
