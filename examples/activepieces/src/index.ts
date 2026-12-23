import {
  createAction,
  createPiece,
  PieceAuth,
  Property,
} from '@activepieces/pieces-framework';
import { PieceCategory } from '@activepieces/shared';

const baseUrl = 'https://staticbox.co';

const staticboxAuth = PieceAuth.SecretText({
  displayName: 'StaticBox API key',
  description: 'Open the [StaticBox setup guide](https://staticbox.co/docs#1-get-a-key-one-call) and use the trial command to create a key. Paste the returned key here.',
  required: true,
  async validate({ auth }) {
    try {
      const response = await requestStaticBox('/api/me', auth);
      if (response.ok) return { valid: true };
      return { valid: false, error: response.status === 401
        ? 'StaticBox did not recognize this key.'
        : `StaticBox could not verify the key (HTTP ${response.status}).` };
    } catch {
      return { valid: false, error: 'Could not reach StaticBox. Try connecting again.' };
    }
  },
});

const checkPageMetadata = {
  audience: 'both',
  classification: 'WRITE',
  aiMetadata: {
    description: 'Use for a browser smoke test on a page you have permission to check. This navigates the active tab in the connected browser.',
    idempotent: false,
  },
} as const;

const checkPage = createAction({
  ...checkPageMetadata,
  name: 'check_page',
  displayName: 'Check a Page',
  description: 'Check a page for errors, failed requests, broken images, and horizontal overflow.',
  auth: staticboxAuth,
  props: {
    url: Property.ShortText({
      displayName: 'Page URL',
      description: 'Enter the full URL of a page you have permission to check, such as https://example.com/.',
      required: true,
    }),
  },
  async run({ auth, propsValue }) {
    const url = URL.canParse(propsValue.url) ? new URL(propsValue.url) : undefined;
    if (!url || !['http:', 'https:'].includes(url.protocol) || url.username || url.password) {
      throw new Error('Enter a full HTTP or HTTPS page URL without a username or password.');
    }

    const response = await requestStaticBox('/api/browser/check_page', auth.secret_text, {
      method: 'POST',
      body: JSON.stringify({ url: url.href }),
    });
    if (response.status === 402 || response.status === 403) {
      const reason = (await response.json().catch(() => null))?.error;
      if (reason === 'registration_required' || reason === 'claim_required') {
        throw new Error('The first 5 minutes of this StaticBox browser are over. Open https://staticbox.co/box in the web browser you created it with and enter your email to go on free for 7 days, no card needed. The key stays the same.');
      }
      if (response.status === 402) throw new Error('The free or paid time of this StaticBox browser has ended. Open https://staticbox.co/box to keep it.');
    }
    if (!response.ok) {
      throw new Error(`StaticBox could not check the page (HTTP ${response.status}).`);
    }

    const result: PageCheck = await response.json();
    return {
      url: result.url,
      title: result.title,
      status: result.status,
      console_error_count: result.console_errors.length,
      failed_request_count: result.bad_requests.length,
      broken_image_count: result.broken_images.length,
      problems: result.problems.join('\n'),
    };
  },
});

function requestStaticBox(path: string, key: string, init: RequestInit = {}) {
  return fetch(`${baseUrl}${path}`, {
    ...init,
    headers: {
      Authorization: `Bearer ${key.trim()}`,
      'Content-Type': 'application/json',
    },
    redirect: 'error',
    signal: AbortSignal.timeout(90_000),
  });
}

type PageCheck = {
  url: string;
  title: string;
  status: number;
  console_errors: string[];
  bad_requests: string[];
  broken_images: string[];
  problems: string[];
};

export const staticbox = createPiece({
  displayName: 'StaticBox',
  description: 'Run a staging page check in persistent cloud Chrome.',
  logoUrl: 'https://staticbox.co/favicon.svg',
  minimumSupportedRelease: '0.94.0',
  categories: [PieceCategory.DEVELOPER_TOOLS],
  authors: ['NimoRotem'],
  auth: staticboxAuth,
  actions: [checkPage],
  triggers: [],
});
