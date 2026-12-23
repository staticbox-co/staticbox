import { getVariable } from "windmill-client";

/**
 * Check for a release marker on an authorized staging page in hosted Chrome.
 * @param page_url Final HTTPS URL of the staging page.
 * @param allowed_host Exact hostname of the staging site, e.g. staging.example.com.
 * @param expected_text Visible release marker such as the full deployed commit SHA.
 * @param secret_path Windmill secret variable path, e.g. f/ci/staticbox_api_key.
 */
export async function main(
  page_url: string,
  allowed_host: string,
  expected_text: string,
  secret_path: string,
) {
  const hostname = allowed_host.trim().toLowerCase();
  const marker = expected_text.trim();
  const path = secret_path.trim();
  if (!marker || !path) throw new Error("Enter the release marker and the Windmill secret variable path.");
  if (!/^(?:[a-z0-9-]+\.)+[a-z][a-z0-9-]+$/.test(hostname)) {
    throw new Error("Enter the exact staging hostname.");
  }

  function validPage(value: string) {
    const url = URL.canParse(value) ? new URL(value) : null;
    return url?.protocol === "https:" && url.hostname === hostname && !url.port &&
        !url.username && !url.password
      ? url.href
      : null;
  }

  const url = validPage(page_url);
  if (!url) throw new Error("Use an HTTPS URL on the allowed hostname.");
  const apiKey = (await getVariable(path))?.trim();
  if (!apiKey || !/^(?:sb|gb)_[A-Za-z0-9_-]{24,80}$/.test(apiKey)) {
    throw new Error("Save a StaticBox API key in the Windmill secret variable.");
  }

  const response = await fetch("https://staticbox.co/api/browser/read", {
    method: "POST",
    redirect: "error",
    headers: { Authorization: `Bearer ${apiKey}`, "Content-Type": "application/json" },
    body: JSON.stringify({ url, format: "text", max_chars: 50_000 }),
    signal: AbortSignal.timeout(90_000),
  });
  if (response.status === 401) throw new Error("StaticBox rejected the API key.");
  if (response.status === 402 || response.status === 403) {
    const reason = (await response.json().catch(() => null))?.error;
    if (reason === "registration_required" || reason === "claim_required") {
      throw new Error("The first 5 minutes of this StaticBox browser are over. Open https://staticbox.co/box in the web browser you created it with and enter your email to go on free for 7 days, no card needed. The key stays the same.");
    }
    if (response.status === 402) throw new Error("The free or paid time of this StaticBox browser has ended. Open https://staticbox.co/box to keep it.");
  }
  if (!response.ok) throw new Error(`StaticBox returned HTTP ${response.status}.`);

  const page = await response.json();
  if (!Number.isInteger(page?.status) || page.status < 200 || page.status >= 300) {
    throw new Error("The staging page did not return a successful HTTP status.");
  }
  if (!validPage(page.url)) throw new Error("The page redirected outside the allowed hostname.");
  if (typeof page.content !== "string" || !page.content.includes(marker)) {
    throw new Error("The release marker is missing from the first 50,000 characters of visible text.");
  }
  return { http_status: page.status, marker_found: true };
}
