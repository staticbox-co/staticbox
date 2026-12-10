# Check an Expo Hosting preview in Chrome

When your `staging` branch changes, Expo deploys the web preview. The next job opens the unique deployment URL in Chrome and fails unless the page shows the commit that triggered the workflow.

1. [Connect your Expo project to GitHub](https://docs.expo.dev/eas/hosting/workflows/) and set its preview subdomain in Expo Hosting.
2. On the preview homepage, render the complete `process.env.EXPO_PUBLIC_RELEASE_SHA` as visible text. Expo bundles `EXPO_PUBLIC_` variables into the web app. Keep credentials in server-side variables. [Expo environment variables](https://docs.expo.dev/guides/environment-variables/)
3. [Start a StaticBox trial](https://staticbox.co/start?ref=expo_preview_check), then create a key under **Connect agent** in your box. Save `STATICBOX_API_KEY` as a server-side variable with **Secret** visibility in the Expo project's `preview` environment. [EAS variable visibility](https://docs.expo.dev/eas/environment-variables/#visibility-settings-for-environment-variables)
4. Copy [preview-check.yml](preview-check.yml) to `.eas/workflows/preview-check.yml` and [check-expo-preview.mjs](check-expo-preview.mjs) to `scripts/check-expo-preview.mjs`. In the YAML, set `EXPO_PREVIEW_SUBDOMAIN` to the part before `--` in your generated preview URL. For `my-app--a1b2c3.expo.app`, use `my-app`.
5. Push a commit to `staging` and open the workflow run in Expo. The second job reports the page's HTTP status if it finds the commit. Use a branch you control and protect it before enabling checks with live credentials.

The check uses Expo's per-deployment hostname. It fails if the page has an HTTP error, ends on another host, or omits the expected SHA. [Expo deploy job outputs](https://docs.expo.dev/eas/workflows/syntax/#deploy)
