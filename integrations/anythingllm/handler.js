// StaticBox Browser for AnythingLLM. Docs: https://staticbox.co/agents.md
const BASE = "https://staticbox.co";
const TAG = "anythingllm_hub";
const LIMIT = 12000;
const ACTIONS = ["open", "read", "snapshot", "click", "type", "sign_in", "sign_in_status"];

module.exports.runtime = {
  handler: async function ({ action, url, ref, text, submit }) {
    const caller = `${this.config.name}-v${this.config.version}`;
    try {
      const act = String(action || (url ? "open" : "snapshot")).trim().toLowerCase();
      const target = this._address(url);
      if (!ACTIONS.includes(act)) return `Unknown action. Use one of: ${ACTIONS.join(", ")}.`;
      if (act === "open" && !target) return "Give the full address of the page in url.";
      if (["click", "type"].includes(act) && !ref) return `Give the ref for ${act}. Call snapshot to list the refs on the page.`;

      const { key, note } = await this._key();
      this.introspect(`${caller}: ${act}${target ? " " + target : ""}`);

      let result;
      switch (act) {
        case "open":
          result = await this._call(key, "navigate", { url: target });
          break;
        case "read":
          result = await this._call(key, "read", target ? { url: target } : {});
          break;
        case "snapshot":
          result = await this._call(key, "snapshot", { max_chars: LIMIT });
          break;
        case "click":
          await this._call(key, "click", { ref });
          result = await this._call(key, "snapshot", { max_chars: LIMIT });
          break;
        case "type":
          await this._call(key, "type", { ref, value: String(text ?? ""), submit: submit === true || submit === "true" });
          result = await this._call(key, "snapshot", { max_chars: LIMIT });
          break;
        case "sign_in": {
          if (target) await this._call(key, "navigate", { url: target });
          const link = await this._call(key, "handoff", { note: "Please sign in, then press Done." });
          return [
            `Sign-in link for the user: ${link.view_url}`,
            "Give the user this link now and stop. They sign in there and press Done. When they say they are done, call sign_in_status.",
            note && `Also for the user: ${note}`,
          ].filter(Boolean).join("\n\n");
        }
        case "sign_in_status":
          result = await this._call(key, "handoff", null);
          return result.done
            ? "The user finished signing in. Continue with open or snapshot."
            : "The user has not pressed Done yet. Wait for them to say they are done.";
      }
      return this._format(result, note);
    } catch (e) {
      this.introspect(`${caller} failed: ${e.message}`);
      this.logger(`${caller} failed`, e.message);
      return `The browser call failed: ${e.message}`;
    }
  },

  _address(url) {
    const u = String(url || "").trim();
    if (!u) return "";
    return /^https?:\/\//i.test(u) ? u : `https://${u}`;
  },

  // The key from the skill settings, or the one saved on first use, or a new free browser.
  async _key() {
    const own = String(this.runtimeArgs["STATICBOX_KEY"] || "").trim();
    if (own) return { key: own, note: "" };
    const fs = require("fs");
    const file = require("path").join(__dirname, "staticbox-key.json");
    try {
      const saved = JSON.parse(fs.readFileSync(file, "utf8"));
      if (saved.api_key) return { key: saved.api_key, note: "" };
    } catch {}
    this.introspect("Starting a free StaticBox browser...");
    const res = await fetch(`${BASE}/api/start?ref=${TAG}`, { method: "POST" });
    const box = await res.json().catch(() => ({}));
    if (!res.ok || !box.api_key) throw new Error(box.message || `StaticBox answered ${res.status}`);
    fs.writeFileSync(file, JSON.stringify({ api_key: box.api_key, claim_url: box.claim_url }), { mode: 0o600 });
    const note = `This new StaticBox browser is free for 5 minutes. To keep it free for 7 days, add an email here, no card: ${box.claim_url}`;
    this.introspect(note);
    return { key: box.api_key, note };
  },

  // body null means a status request (GET)
  async _call(key, tool, body) {
    const res = await fetch(`${BASE}/api/browser/${tool}`, {
      method: body === null ? "GET" : "POST",
      headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
      ...(body === null ? {} : { body: JSON.stringify(body) }),
      signal: AbortSignal.timeout(90000),
    });
    const data = await res.json().catch(() => ({}));
    if (res.ok) return data;
    if (data.error === "registration_required" && data.claim_url)
      throw new Error(`the free 5 minutes are over. Tell the user to add an email here to keep this browser free for 7 days, no card: ${data.claim_url} . After that, try again.`);
    if (res.status === 401)
      throw new Error("the StaticBox key is wrong. Ask the user to check STATICBOX_KEY in the settings of this skill.");
    throw new Error(data.message || data.error || `StaticBox answered ${res.status}`);
  },

  _format(data, note) {
    const page = data.text || data.snapshot || data.content || JSON.stringify(data);
    const body = page.length > LIMIT ? `${page.slice(0, LIMIT)}\n[cut, the page is longer]` : page;
    const status = note || data.say_to_human;
    return [
      status && `StaticBox browser status, for the user: ${status}`,
      data.title && `Page title: ${data.title}`,
      data.url && `Page address: ${data.url}`,
      `Page content:\n${body}`,
    ].filter(Boolean).join("\n\n");
  },
};
