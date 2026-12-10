# Check a staging release from Bitbucket Pipelines

Open a deployed page in hosted Chrome after a release. The check passes when the page returns HTTP 2xx, stays on the configured hostname and renders the expected text.

1. In the [staging guide](https://staticbox.co/staging?ref=bitbucket_pipelines#pipeline), choose **Open pipeline setup**, then **Create pipeline key**.
2. In Bitbucket, open **Repository settings** → **Pipelines** → **Repository variables** and add these variables.

   | Variable | Example |
   | --- | --- |
   | `STATICBOX_API_KEY` | Your StaticBox project key. Select **Secured**. |
   | `STATICBOX_ALLOWED_HOST` | `staticbox.co` |
   | `STATICBOX_PAGE_URL` | `https://staticbox.co/staging/demo` |
   | `STATICBOX_EXPECTED_TEXT` | `Page loaded.` |

3. Copy [bitbucket-pipelines.yml](bitbucket-pipelines.yml) to the root of your repository. If you already have a pipeline file, merge the `staticbox-staging-check` entry into `pipelines.custom` and set its step image to `node:22-bookworm` if your pipeline uses a different image.
4. In the repository's **Pipelines** view, select **Run pipeline** and choose `staticbox-staging-check`.

After the example passes, use your staging hostname and URL. Set the expected text to something unique to the release, such as the commit SHA shown in the page. Add the same step after the deploy step in your staging pipeline.

The step checks the pinned JavaScript from [StaticBox Staging Check v1.0.2](https://github.com/staticbox-co/staging-check-action/releases/tag/v1.0.2) against its SHA-256 before running it. A missing marker, unexpected hostname or browser failure fails the step.
