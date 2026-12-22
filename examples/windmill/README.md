# Check a staging release from Windmill

After your deployment step, open a staged page in Chrome and verify that it shows the expected release marker. Windmill can use a failed check to stop the flow before promotion.

1. Open [StaticBox pipeline setup](https://staticbox.co/staging?ref=windmill_staging#pipeline), choose **Open pipeline setup**, then **Create pipeline key**. Add your email in the box to keep it for the free seven-day trial. After that, it's $5 per month per browser. Save the key as a Windmill secret variable such as `f/ci/staticbox_api_key`.
2. Create a TypeScript (Bun) script in Windmill and paste [check-release.ts](check-release.ts).
3. Set `page_url` to the final HTTPS preview page you operate, `allowed_host` to its exact hostname, `expected_text` to a visible marker such as the deployed commit SHA, and `secret_path` to the path of the Windmill secret variable.
4. Run the script with the current marker. Add the script after deployment in a flow and pass the marker from the deployment step.

The script returns the HTTP status when it finds the marker. It fails if the page returns an error, redirects to a different hostname, or lacks the marker. Use a separate box for CI to keep its tabs out of your interactive session. [Windmill secrets](https://www.windmill.dev/docs/core_concepts/variables_and_secrets) · [StaticBox browser documentation](https://staticbox.co/docs)
