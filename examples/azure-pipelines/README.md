# StaticBox Staging Check for Azure Pipelines

Open the deployed page in hosted Chrome and check that it displays the expected release marker. Add the check after your staging deploy step. The check uses a StaticBox you control, including any staging login you kept in that browser.

## Run the check in a pipeline

1. [Open pipeline setup in StaticBox](https://staticbox.co/staging?ref=azure_pipelines#pipeline) and create a project key.
2. In Azure Pipelines, save the key as a secret variable named `STATICBOX_API_KEY`.
3. Copy [staticbox-staging-check.yml](https://github.com/staticbox-co/staticbox/blob/main/examples/azure-pipelines/staticbox-staging-check.yml) beside your pipeline. Add this as a step after the staging deployment in a Linux agent job.

```yaml
- template: staticbox-staging-check.yml
  parameters:
    allowedHost: staticbox.co
    pageUrl: https://staticbox.co/staging/demo
    expectedText: Page loaded
```

The example checks the public StaticBox demo. For your release, set the actual staging hostname and HTTPS page, then use a case-sensitive release identifier visible on the page. The step fails for an unsuccessful page response, a final URL outside the allowed host, or a missing marker in the first 50,000 characters of visible page text. It needs outbound HTTPS access to StaticBox and the pinned check source on GitHub.

## Use the packaged task

Install the StaticBox Staging Check extension in your Azure DevOps organization, then add this step after deployment. The extension is free to install and requires an active StaticBox browser. [StaticBox plans and trial](https://staticbox.co/staging?ref=azure_pipelines#pipeline)

```yaml
- task: StaticBoxStagingCheck@1
  inputs:
    allowedHost: staticbox.co
    pageUrl: https://staticbox.co/staging/demo
    expectedText: Page loaded
  env:
    STATICBOX_API_KEY: $(STATICBOX_API_KEY)
```

The packaged task includes the verified check source. It sends the key only to StaticBox and needs outbound HTTPS access to `staticbox.co`.

Maintainers can rebuild the VSIX with `bash package-extension.sh` and run the task mapping tests with `node --test task.test.cjs`.
