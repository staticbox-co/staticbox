# StaticBox for n8n

Open web pages and check deployments from a self-hosted n8n workflow or AI Agent. Each workflow uses your existing StaticBox browser profile, so it can reuse your saved sessions across runs.

## Install

Download `n8n-nodes-staticbox-0.1.0.tgz` from the [StaticBox n8n release](https://github.com/staticbox-co/staticbox/releases/tag/n8n-v0.1.0). Install it from the `nodes` directory inside your n8n data directory, then restart n8n. For Docker, run this as the n8n user inside the container with access to the downloaded file.

```sh
mkdir -p ~/.n8n/nodes
cd ~/.n8n/nodes
npm install --legacy-peer-deps /path/to/n8n-nodes-staticbox-0.1.0.tgz
```

## Credentials

[Start a seven-day StaticBox trial](https://staticbox.co/start?ref=n8n_node) or open your existing box. In the StaticBox dashboard, choose **Connect** and create an agent key. In n8n, create a **StaticBox API** credential, paste the key, and save it.

## Try a page check

Import [Check a page with StaticBox](examples/check-page.json) into n8n and choose your StaticBox API credential on the StaticBox node. Run it to check `https://example.com/`, then replace that URL with a deployment you manage. You can use the returned `status`, `title`, and `problems` fields to decide whether a deployment passed.

| Operation | Result |
| --- | --- |
| Check Page | HTTP status, title, console errors, failed requests, broken images, and horizontal overflow |
| Get Box Status | Plan, browser status, and box details |
| Open URL | Final URL, HTTP status, title, and accessibility snapshot |
| Stop Browser | Stops the running browser and keeps the box profile |

You can also add StaticBox as a tool to an n8n AI Agent. Set the operation you want to enable and choose the credential on that tool. Use a separate StaticBox for workflows that need to run browser actions concurrently.

The node is MIT-licensed. StaticBox has a seven-day trial and costs $5 per month after the trial if you keep the box. [API documentation](https://staticbox.co/docs) · [Support](mailto:hello@staticbox.co)
