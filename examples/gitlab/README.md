# Check a staging page from GitLab CI

Add a smoke test that opens your deployment in StaticBox Chrome, checks the HTTP status and optional page title, and shows the result in GitLab’s Tests tab.

## Try the first check

1. Open [StaticBox pipeline setup](https://staticbox.co/staging?ref=gitlab_ci#pipeline), choose **Open pipeline setup**, then **Create pipeline key**. Add your email in the box to keep it for the free seven-day trial. After that, it's $5 per month per browser.
2. In your GitLab project’s **Settings → CI/CD → Variables**, add the key as a masked variable called `STATICBOX_API_KEY`. Use a protected variable if the job runs only on protected branches or tags.
3. Add this to `.gitlab-ci.yml`. The remote include uses GitLab 17.9 or later.

```yaml
include:
  - remote: 'https://raw.githubusercontent.com/staticbox-co/staticbox/gitlab-v0.1.0/examples/gitlab/staging-check.yml'
    integrity: 'sha256-PnphQaa5nJzfPE+p2hniuz9v8TxGq4BEO1pOTyMoYRE='

staging-page-check:
  extends: .staticbox-staging-check
  variables:
    STATICBOX_TARGET_URL: 'https://example.com/'
    STATICBOX_EXPECTED_TITLE: 'Example Domain'
```

Run the pipeline. Open **Tests** to see **Staging page check**. The job fails when the page, configured status, or title check fails.

## Check a deployment

Set `STATICBOX_TARGET_URL` to a page you manage that StaticBox can reach. Use your post-deploy stage or set `needs` to your deployment job. `STATICBOX_EXPECTED_STATUS` defaults to `200`. Set `STATICBOX_EXPECTED_TITLE` to require the exact browser title. Leave it unset to check the status alone.

For an older self-managed GitLab instance, copy the pinned template into your repository and include it with `local`. The same job produces the JUnit report on both a pass and a failure. [Template source](staging-check.yml) · [GitLab unit test reports](https://docs.gitlab.com/ci/testing/unit_test_reports/)
