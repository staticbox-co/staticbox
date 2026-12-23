import { mkdirSync, writeFileSync } from 'node:fs';

const host = (process.env.STATICBOX_STAGING_HOST ?? '').trim().toLowerCase();
const marker = (process.env.RELEASE_MARKER ?? '').trim();
const key = (process.env.STATICBOX_API_KEY ?? '').trim();
const maxChars = 50_000;

function approvedPage(value) {
  if (!URL.canParse(value ?? '')) return null;
  const url = new URL(value);
  return url.protocol === 'https:' && url.hostname === host && !url.port &&
      !url.username && !url.password
    ? url
    : null;
}

async function checkRelease() {
  if (!/^(?:[a-z0-9-]+\.)+[a-z][a-z0-9-]+$/.test(host) || !marker) {
    throw new Error('Set the staging hostname and the visible release marker.');
  }
  const target = approvedPage(process.env.STAGING_URL);
  if (!target) throw new Error('Use the final HTTPS URL on the configured staging hostname.');
  if (!/^(?:sb|gb)_[a-zA-Z0-9_-]{24,80}$/.test(key)) {
    throw new Error('Set the StaticBox API key as a Jenkins Secret text credential.');
  }

  let response;
  try {
    response = await fetch('https://staticbox.co/api/browser/read', {
      method: 'POST',
      redirect: 'error',
      headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({ url: target.href, format: 'text', max_chars: maxChars }),
      signal: AbortSignal.timeout(90_000),
    });
  } catch {
    throw new Error('Could not reach StaticBox.');
  }
  if (response.status === 402 || response.status === 403) {
    const reason = (await response.json().catch(() => null))?.error;
    if (reason === 'registration_required' || reason === 'claim_required') {
      throw new Error('The first 5 minutes of this StaticBox browser are over. Open https://staticbox.co/box in the web browser you created it with and enter your email to go on free for 7 days, no card needed. The key stays the same.');
    }
    if (response.status === 402) throw new Error('The free or paid time of this StaticBox browser has ended. Open https://staticbox.co/box to keep it.');
  }
  if (!response.ok) throw new Error(`StaticBox returned HTTP ${response.status}.`);
  const page = await response.json().catch(() => null);
  if (!Number.isInteger(page?.status) || page.status < 200 || page.status >= 300) {
    throw new Error('The staging page did not return a successful HTTP status.');
  }
  if (!approvedPage(page.url)) throw new Error('The page redirected outside the configured host.');
  if (typeof page.content !== 'string' || !page.content.includes(marker)) {
    throw new Error('Could not find the release marker in the first 50,000 characters of visible text.');
  }
  return page.status;
}

function writeResult(message, failed) {
  const escapes = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' };
  const safeMessage = message.replace(/[&<>"]/g, character => escapes[character]);
  const result = failed ? `<failure message="${safeMessage}"/>` : `<system-out>${safeMessage}</system-out>`;
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<testsuite name="StaticBox staging" tests="1" failures="${Number(failed)}" errors="0">
  <testcase classname="staticbox.staging" name="Release marker in Chrome">${result}</testcase>
</testsuite>
`;
  mkdirSync('staticbox-results', { recursive: true });
  writeFileSync('staticbox-results/junit.xml', xml);
}

let status;
try {
  status = await checkRelease();
} catch (error) {
  writeResult(error.message, true);
  console.error(error.message);
  process.exitCode = 1;
}
if (status !== undefined) {
  const message = `Chrome found the release marker. HTTP ${status}.`;
  writeResult(message, false);
  console.log(message);
}
