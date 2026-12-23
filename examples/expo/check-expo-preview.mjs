const { EXPO_PREVIEW_URL, EXPO_PREVIEW_SUBDOMAIN, STATICBOX_EXPECTED_SHA, STATICBOX_API_KEY } = process.env;

async function check() {
  if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(EXPO_PREVIEW_SUBDOMAIN ?? '')) {
    throw new Error('Set EXPO_PREVIEW_SUBDOMAIN to your Expo Hosting preview subdomain.');
  }
  if (!/^[a-f0-9]{40}$/.test(STATICBOX_EXPECTED_SHA ?? '')) {
    throw new Error('The workflow needs the full Git commit SHA.');
  }
  if (!/^(?:sb|gb)_[A-Za-z0-9_-]{24,80}$/.test(STATICBOX_API_KEY ?? '')) {
    throw new Error('Save a StaticBox API key in the Expo preview environment.');
  }

  const isPreview = new RegExp(`^${EXPO_PREVIEW_SUBDOMAIN}--[a-z0-9]+(?:-[a-z0-9]+)*\\.expo\\.app$`);
  const preview = URL.canParse(EXPO_PREVIEW_URL ?? '') ? new URL(EXPO_PREVIEW_URL) : null;
  if (preview?.protocol !== 'https:' || preview.port || preview.username || preview.password ||
      !isPreview.test(preview.hostname)) {
    throw new Error('Deploy to an HTTPS preview for the configured Expo project.');
  }

  const response = await fetch('https://staticbox.co/api/browser/read', {
    method: 'POST',
    redirect: 'error',
    headers: { Authorization: `Bearer ${STATICBOX_API_KEY}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ url: preview.href, format: 'text', max_chars: 50_000 }),
    signal: AbortSignal.timeout(90_000),
  });
  if (response.status === 402 || response.status === 403) {
    const reason = (await response.json().catch(() => null))?.error;
    if (reason === 'registration_required' || reason === 'claim_required') {
      throw new Error('The first 5 minutes of this StaticBox browser are over. Open https://staticbox.co/box in the web browser you created it with and enter your email to go on free for 7 days, no card needed. The key stays the same.');
    }
    if (response.status === 402) throw new Error('The free or paid time of this StaticBox browser has ended. Open https://staticbox.co/box to keep it.');
  }
  if (!response.ok) throw new Error(`StaticBox returned HTTP ${response.status}.`);

  const page = await response.json();
  if (!Number.isInteger(page?.status) || page.status < 200 || page.status >= 300) {
    throw new Error('The Expo preview did not return a successful HTTP status.');
  }
  const finalUrl = URL.canParse(page.url ?? '') ? new URL(page.url) : null;
  if (finalUrl?.origin !== preview.origin || finalUrl.username || finalUrl.password) {
    throw new Error('The page redirected outside the Expo deployment.');
  }
  if (typeof page.content !== 'string' || !page.content.includes(STATICBOX_EXPECTED_SHA)) {
    throw new Error('The expected commit is missing from the first 50,000 characters of visible text.');
  }
  console.log(`Chrome found the deployed commit. HTTP ${page.status}.`);
}

try {
  await check();
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}
