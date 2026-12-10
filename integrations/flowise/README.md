# StaticBox staging checks in Flowise

Run a staging smoke check in Chrome from a Flowise Agentflow V2 workflow. The result includes the page title and HTTP status, plus console errors, failed requests, broken images and elements wider than the viewport. The workflow runs without a language model.

1. [Start a StaticBox trial](https://staticbox.co/start?ref=flowise_staging) and open your browser. Choose **Connect agent** to create a key for Flowise.
2. Import [`staticbox-staging-check.json`](staticbox-staging-check.json) in **Agentflows**. In **Check Staging in Chrome**, create or select an **HTTP Bearer Token** credential containing the StaticBox key. Paste only the key, without the `Bearer` prefix.
3. Save the flow and run it once. The included sample should show **Staging example** and page status **200**.
4. In the HTTP node's JSON body, replace the sample `url` with a staging page you control. Run the flow after a deployment to check the rendered page.

The workflow calls `POST https://staticbox.co/api/browser/check_page` using the browser assigned to the key. Keep the key in Flowise Credentials and restrict the flow to your workspace so only your team can use the browser. The exported workflow contains no credential values.

The StaticBox trial is seven days. Keeping the browser costs $5/month. See the [StaticBox staging guide](https://staticbox.co/staging) for editor integration and deployment checks.

The template uses node definitions from the [Flowise example workflows](https://github.com/FlowiseAI/Flowise/tree/flowise%403.1.4/packages/server/marketplaces/agentflowsv2), distributed under the [Flowise license](https://github.com/FlowiseAI/Flowise/blob/flowise%403.1.4/LICENSE.md).
