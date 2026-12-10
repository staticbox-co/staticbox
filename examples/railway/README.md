# Verify a Railway staging deploy in Chrome

Run a GitHub Actions browser check when Railway reports a successful staging deploy. The check confirms the staging page renders the commit that just shipped.

## Set up

1. Connect the Railway staging service to this GitHub repository. On a staging page, render the full [Railway commit SHA](https://docs.railway.com/variables/reference#git-variables) from `RAILWAY_GIT_COMMIT_SHA` as visible text. Use the value from the running deployment so an old release returns an old SHA.
2. Start a [StaticBox trial](https://staticbox.co/start?ref=railway_staging_check). Open **Connect agent**, create a key for this workflow and store it as the Actions secret `STATICBOX_API_KEY`. If staging requires sign-in, sign in once in this box.
3. Under **Settings → Secrets and variables → Actions → Variables**, set `STATICBOX_STAGING_HOST` to the exact hostname you operate, and `STATICBOX_STAGING_URL` to the final HTTPS page that renders the SHA. For example, set them to `staging.example.com` and `https://staging.example.com/release`. Set `RAILWAY_STAGING_ENVIRONMENT` if your GitHub deployment environment is named something other than `staging`.
4. Copy [staging-check.yml](staging-check.yml) to `.github/workflows/railway-staging-check.yml` in the repository. Run **Check Railway staging** once from the Actions tab with the commit SHA currently displayed on the staging page.

After that, [Railway’s GitHub deployment status](https://docs.railway.com/cli/deploying#post-deployment-actions) starts the check on success for the selected environment. The check uses the configured staging URL and compares its visible text to the deployed SHA. A failing status, an unexpected host or a missing marker fails the workflow.

Use a dedicated StaticBox for CI so the workflow can open its staging page without interrupting someone’s browser session. See the [GitHub Marketplace action](https://github.com/marketplace/actions/staticbox-staging-check) for its inputs and behavior.
