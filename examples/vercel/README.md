# Check a Vercel preview in Chrome

Run a browser check after Vercel deploys your staging branch. The workflow confirms that the preview page shows the full commit SHA from the deployment event.

1. Connect your Vercel project to GitHub. On a page in a preview branch you control, render the full `VERCEL_GIT_COMMIT_SHA` as visible text. Use the value from the deployed build so an older preview shows its own commit. [Vercel system environment variables](https://vercel.com/docs/environment-variables/system-environment-variables)
2. [Start a StaticBox trial](https://staticbox.co/start?ref=vercel_preview_check). Open **Connect agent** in your box and create a key. Save the key in the GitHub repository as the Actions secret `STATICBOX_API_KEY`. Use a dedicated box for CI. For a preview behind Vercel Authentication, sign in to Vercel in that box first.
3. Add these values under **Settings → Secrets and variables → Actions → Variables** in the GitHub repository.

   | Variable | Value |
   | --- | --- |
   | `STATICBOX_VERCEL_PROJECT_ID` | The project ID from the Vercel project's General settings |
   | `STATICBOX_VERCEL_PREVIEW_BRANCH` | The exact branch to check, such as `staging` |
   | `STATICBOX_STAGING_HOST` | The exact hostname of your [Vercel branch URL](https://vercel.com/docs/deployments/generated-urls#generated-from-git) or your branch's custom domain |
   | `STATICBOX_STAGING_URL` | The final HTTPS URL on that host that renders the commit SHA |

4. Copy [preview-check.yml](preview-check.yml) to `.github/workflows/vercel-preview-check.yml` on your default branch. From **Actions → Check Vercel preview**, run it once with the commit SHA currently shown on the preview page.

When Vercel reports a successful Preview deployment for that project and branch, the workflow opens the configured preview page and checks the new commit. A page error, unexpected hostname or missing commit fails the check. [Vercel deployment events](https://vercel.com/docs/git/vercel-for-github) · [StaticBox GitHub Action](https://github.com/marketplace/actions/staticbox-staging-check)
