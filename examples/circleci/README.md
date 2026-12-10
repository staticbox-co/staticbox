# Check a staging deployment from CircleCI

Open the deployed page in hosted Chrome and check for its release marker before the workflow promotes the build.

1. In the [staging guide](https://staticbox.co/staging?ref=circleci_orb#pipeline), choose **Open pipeline setup**, then **Create pipeline key**. The trial lasts seven days. After that, a browser costs $5 per month.
2. Add the key as the CircleCI project or restricted context variable `STATICBOX_API_KEY`.
3. Add the URL below to the organization's [URL orb allow list](https://circleci.com/docs/orbs/use/managing-url-orbs-allow-lists/).
4. Add `staticbox/check` after your deploy step in a Linux job with Node.js 22, curl and coreutils. If you put it in a separate job, make that job require the deploy job.

```yaml
version: 2.1
orbs:
  staticbox: https://raw.githubusercontent.com/staticbox-co/staticbox/refs/tags/circleci-v1.0.0/examples/circleci/orb.yml

jobs:
  check-staging:
    docker:
      - image: cimg/node:22.18
    steps:
      - staticbox/check:
          allowed-host: staticbox.co
          page-url: https://staticbox.co/staging/demo
          expected-text: "Staging example"

workflows:
  staging:
    jobs:
      - check-staging
```

Run the example, then set your staging page URL, its exact hostname and the marker published by your deploy. The command requires an HTTP 2xx result on the configured host and a literal match in the first 50,000 characters of visible page text. The log shows the result. Use a dedicated browser for CI when your checks may overlap with interactive work.
