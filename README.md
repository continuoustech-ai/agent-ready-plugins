# agent-ready-plugins

Plugins for Kanvi (by AgentsAI), for Claude Code (Claude), Antigravity (Gemini) and Codex (GPT). This repository
holds only plugin files (and one build script for the OpenAI upload): no server code, no secrets.

**Website:** https://api.kanvi.agentsai.in (what it is, the docs at `/docs`, your API key at `/keys`).

| Plugin | What it does |
| --- | --- |
| `kanvi` | Finds plumbers, HVAC companies and electricians in Texas: the skill (how to handle a request) and the connection to the directory's MCP server (`/mcp` on the API service, five tools) |

```
.claude-plugin/marketplace.json                       the catalogue: lists the plugins in this repository (Claude Code, Codex)
plugins/kanvi/
  .claude-plugin/plugin.json                          Claude Code: name, version, listing details (icon, privacy, terms, docs)
  assets/icon.png                                     the listing icon for Claude and OpenAI (1024 x 1024 PNG)
  assets/logo.png                                     Antigravity: the listing logo (1024 x 1024 PNG, 10% transparent padding)
  .mcp.json                                           Claude Code: the MCP server URL; sign-in (OAuth), no key
  .antigravity-plugin/plugin.json                     Antigravity: name, version, logo, suggested prompts
  mcp_config.json                                     Antigravity: the MCP server URL; sign-in (OAuth), no key
  plugin.json                                         Codex: name, version, listing details (Agent Plugins format)
  mcp.json                                            Codex: the MCP server URL; ChatGPT (the OpenAI upload): sign-in (OAuth, DCR)
  skills/kanvi/SKILL.md                               the skill (all three apps): the rules for every trade
  skills/kanvi/home-services.md                       the skill: plumbing, HVAC, electrical (read when needed)
  skills/kanvi/visit-businesses.md                    the skill: businesses the person goes to (read when needed)
claude/kanvi/                                         the Claude plugin directory submission (Claude files only)
  .claude-plugin/plugin.json                          same as plugins/kanvi's, but the icon is .claude-plugin/icon.png
  .claude-plugin/icon.png                             the listing icon (512 x 512 PNG)
  .mcp.json, README.md, skills/kanvi/                 copies of plugins/kanvi's (README without Antigravity)
```

`claude/kanvi/` exists because the Claude plugin directory accepts only Claude's own files from an unverified
organization: Codex's `mcp.json` (its OAuth block) blocks a submission of `plugins/kanvi`. Submit the folder link
`https://github.com/continuoustech-ai/agent-ready-plugins/tree/main/claude/kanvi`. The catalogue still lists
`plugins/kanvi`, because Codex reads the same catalogue.

All three apps use the same skill and the same server; only the manifest and the way you connect differ (Claude,
Antigravity and ChatGPT: sign-in; Codex: an API key). Each
app reads only its own files: Antigravity ignores `plugin.json` and `mcp.json`, and Codex uses them instead of
Claude's `.mcp.json`.

## Install in Claude Code

You need: Claude Code and an email address. No API key: you sign in.

1. If you added the server by hand before (`claude mcp add agent-ready-directory ...`, `... agents-ai ...` or
   `... kanvi ...`), remove it: `claude mcp remove agent-ready-directory` (or `agents-ai`, or `kanvi`).
2. In a Claude Code session:

```
/plugin marketplace add continuoustech-ai/agent-ready-plugins
/plugin install kanvi@continuoustech
```

3. Sign in: `/mcp`, select `plugin:kanvi:kanvi` (it shows as needing authentication), **Authenticate**. Your browser
   opens: sign in with your email (we send a link), accept the terms and allow Claude Code. 30 calls a minute and
   1,000 a day for the account.
4. Turn on updates: `/plugin`, then **Marketplaces**, select `continuoustech`, **Enable auto-update**.
5. Check: `/mcp` lists `plugin:kanvi:kanvi` as connected. Then ask, for example:
   "My water heater is leaking, I'm in 78704".

### Use an API key instead (developers)

The plugin signs in; it does not take a key. To use a key (`ard_...`, made at https://api.kanvi.agentsai.in/keys,
shown **once**), add the server yourself:

```
claude mcp add --transport http kanvi-key https://api.kanvi.agentsai.in/mcp --header "Authorization: Bearer ard_..."
```

To keep the skill as well, install the plugin too and turn off its server (`/mcp`, select `plugin:kanvi:kanvi`,
**Disable**), so the tools do not show twice.

### Troubleshooting (Claude Code)

- **Catalogue renamed to `continuoustech`:** it was `agents-ai`, and updates no longer reach that name. Run
  `/plugin uninstall kanvi@agents-ai`, `/plugin marketplace remove agents-ai`, then the two commands in step 2, sign
  in again (step 3) and turn on auto-update (step 4).
- **1.8.0:** the skill's reconnect steps name no app (they point to the docs); nothing to do. Auto-update gets it;
  otherwise `/plugin marketplace update continuoustech`.
- **1.7.2:** the skill no longer contains setup steps (they are in the docs, "Set up the skill"). Auto-update gets it;
  otherwise `/plugin marketplace update continuoustech`.
- **Sign-in instead of a key (1.7.1):** the plugin no longer asks for an API key; you sign in (step 3). After the
  update, `/mcp`, select `plugin:kanvi:kanvi`, **Authenticate** once. The key you entered before is no longer used by
  the plugin (it still works for a server you add yourself, above).
- **1.6.1:** the skill describes the new result order (in the place, then nearby, then businesses serving the area
  from farther away). Auto-update gets it; otherwise `/plugin marketplace update continuoustech`.
- **New address (1.6.0):** the server is now `https://api.kanvi.agentsai.in/mcp`. With auto-update on, nothing to do;
  otherwise `/plugin marketplace update continuoustech`, then restart Claude Code. The old address keeps working.
- **Renamed to Kanvi (1.5.0):** the plugin was `agent-ready-directory` from the marketplace `agent-ready`. Remove the old one and install the new one:
  `/plugin uninstall agent-ready-directory@agent-ready`, `/plugin marketplace remove agent-ready`, then the two commands
  in step 2, and sign in (step 3). A server you added by hand: `claude mcp remove agent-ready-directory`. Installed a
  pre-release `agents-ai@agents-ai`? `/plugin uninstall agents-ai@agents-ai` first.
- **`bad_token`, or `/mcp` shows the server as needing authentication again:** the sign-in expired or was removed.
  `/mcp`, select `plugin:kanvi:kanvi`, **Authenticate**.
- **`terms_required`:** you signed in but have not accepted the terms. Accept them at
  https://api.kanvi.agentsai.in/keys, then try again.
- **The tools show twice:** you also have a hand-made server (`kanvi` or `kanvi-key`); remove it with
  `claude mcp remove <name>`, or turn off the plugin's server in `/mcp`.
- **`daily_limit`:** the account used today's calls (30 a minute, 1,000 a day); they reset at 00:00 UTC.

## Install in Antigravity (Gemini)

You need: the Antigravity CLI (`agy`) and an email address. No API key: you sign in.

1. Install the CLI if you do not have it (Windows PowerShell: `irm https://antigravity.google/cli/install.ps1 | iex`;
   other systems: Antigravity's Getting Started page). Open a new terminal and check: `agy --version`.
2. Get this repository and install the plugin from its folder:

```
git clone https://github.com/continuoustech-ai/agent-ready-plugins.git
agy plugin install agent-ready-plugins/plugins/kanvi
```

3. Sign in: run `agy`, type `/plugin`, expand `kanvi` under **Installed** and choose **Sign in**. Your browser opens:
   sign in with your email (we send a link), accept the terms and allow Antigravity. (Desktop app: Customizations,
   **Installed**, **MCP Servers**, `kanvi`, **Authenticate**.) 30 calls a minute and 1,000 a day for the account.
   Until you sign in, the skill is there but Kanvi's tools are not.
4. Check: `agy plugin list` shows `kanvi` as enabled. Pick a Gemini model, then ask, for example:
   "My water heater is leaking, I'm in 78704". Antigravity may ask you to approve each tool call until you allow the
   tools.
5. Updates: there is no auto-update from this repository. `git pull` in your copy, then
   `agy plugin uninstall kanvi` and install again (step 2).
6. Sign-in instead of a key (1.8.0): the plugin no longer asks for an API key. `git pull`, uninstall and install
   again (step 5), then sign in (step 3). Your key still works for a server you add yourself (below).
7. New address (1.6.0): the server is now `https://api.kanvi.agentsai.in/mcp`. `git pull`, then uninstall and
   install again (step 5). The old address keeps working.
8. Renamed to Kanvi (1.5.0): the old plugin was `agent-ready-directory` (or `agents-ai` in a pre-release). After
   `git pull`, run `agy plugin uninstall agent-ready-directory` (or `agents-ai`), then install the new folder
   (step 2) and sign in (step 3).

### Use an API key instead (developers, Antigravity)

The plugin signs in; it does not take a key. To use a key (`ard_...`, made at https://api.kanvi.agentsai.in/keys,
shown **once**), add the server yourself:

```
agy mcp add --header "Authorization: Bearer ard_..." kanvi-key https://api.kanvi.agentsai.in/mcp
```

## Install in Codex (GPT)

You need: Node.js 18 or later, a ChatGPT account (or an OpenAI API key), and an API key (`ard_...`) from
https://api.kanvi.agentsai.in/keys.

In the Codex CLI the plugin gives the skill, but it cannot ask for the API key, so you add the server once yourself
(step 4). The plugin's own server entry stays unused, so the tools do not show twice.

1. Install Codex and sign in: `npm install -g @openai/codex`, then `codex login`.
   Windows PowerShell: if `codex` fails with "running scripts is disabled on this system", use `codex.cmd` instead of
   `codex` everywhere below, or allow local scripts once: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.
2. Add this catalogue and install the plugin:

```
codex plugin marketplace add continuoustech-ai/agent-ready-plugins
codex plugin add kanvi@continuoustech
```

3. Save your key in the environment variable `ARD_API_KEY`. Windows: `setx ARD_API_KEY "ard_..."`, then close every
   VS Code window and terminal and open a new one. macOS or Linux: add `export ARD_API_KEY="ard_..."` to `~/.zshrc`
   or `~/.bashrc` and open a new terminal.
4. Add the server (once), in a terminal that has the key:

```
codex mcp add kanvi --url https://api.kanvi.agentsai.in/mcp --bearer-token-env-var ARD_API_KEY
```

5. Check: start `codex`, type `/mcp`: `kanvi` shows as connected (5 tools). Then ask, for example:
   "My water heater is leaking, I'm in 78704".
6. Updates: `codex plugin marketplace upgrade continuoustech`, then `codex plugin add kanvi@continuoustech`.
7. New address (1.6.0): the server is now `https://api.kanvi.agentsai.in/mcp`. A server added by hand before keeps
   working on the old address; to move it, `codex mcp remove kanvi`, then step 4 again.
8. Renamed to Kanvi (1.5.0): the old names were `agent-ready-directory` (plugin and server) and `agent-ready`
   (catalogue). Remove them: `codex plugin remove agent-ready-directory@agent-ready`,
   `codex plugin marketplace remove agent-ready`, `codex mcp remove agent-ready-directory`; then steps 2 and 4.
   The key in `ARD_API_KEY` stays. A pre-release installed as `agents-ai@agents-ai`: also
   `codex plugin remove agents-ai@agents-ai` and `codex mcp remove agents-ai`.

### Troubleshooting (Codex)

- **Catalogue renamed to `continuoustech`:** it was `agents-ai`. Run `codex plugin remove kanvi@agents-ai` and
  `codex plugin marketplace remove agents-ai`, then step 2. The server you added (step 4) and your key stay.
- **`/mcp` shows `kanvi: failed`; F2 shows "Environment variable ARD_API_KEY ... is not set":**
  Codex keeps a background service running between sessions, and it started before your key was set. In a terminal
  where the key is set (`if ($env:ARD_API_KEY) { "ok" }` in PowerShell), quit Codex, run
  `codex app-server daemon stop`, then start `codex` again.
- **The key is set but a VS Code terminal does not see it:** VS Code terminals copy the environment VS Code started
  with. Close every VS Code window and open it again, or load it into this terminal (PowerShell):
  `$env:ARD_API_KEY = [Environment]::GetEnvironmentVariable("ARD_API_KEY", "User")`.
- **`bad_key`:** the key is mistyped or revoked; make a new one at
  https://api.kanvi.agentsai.in/keys and set it again (step 3).
- **Uninstall:** `codex plugin remove kanvi@continuoustech`, `codex plugin marketplace remove continuoustech`,
  `codex mcp remove kanvi`.

Note (all apps): the `report_issue` tool writes a real report to the directory's database. When testing it, say it is
a test.

## Change and release (maintainers)

Same flow as our other repositories: a branch, a pull request to `main`, the lead merges.

1. Edit the files. The skill's source is the directory repository (`agent/skill/kanvi/`: `SKILL.md`,
   `home-services.md`, `visit-businesses.md`); copy all three into `plugins/kanvi/skills/kanvi/` and
   `claude/kanvi/skills/kanvi/` unchanged, never edit them only here. The skill's `version` (in `SKILL.md`) must match the directory's `main`:
   plugins and the website (`/SKILL.md`) then give users the same skill.
2. **Raise `version`** in all four manifests, `.claude-plugin/plugin.json`, `.antigravity-plugin/plugin.json` and
   `plugin.json` in `plugins/kanvi/`, and `claude/kanvi/.claude-plugin/plugin.json` (for example 1.5.0 -> 1.6.0). Without a new version, Claude Code and Codex users keep their old copy.
3. Check from the repository root:
   - `claude plugin validate .` (the marketplace; the last line reads `Validation passed`)
   - `claude plugin validate --strict claude/kanvi` (the directory submission; it must report nothing)
   - `diff -r plugins/kanvi/skills claude/kanvi/skills` and `diff plugins/kanvi/.mcp.json claude/kanvi/.mcp.json`
     (both must print nothing)
   - `claude plugin validate --strict plugins/kanvi` (the plugin, with the plugin directory's own checks; it must
     report nothing)
   - `agy plugin validate plugins/kanvi` (passes with three expected warnings: Antigravity ignores
     Claude's `.mcp.json` and Codex's `plugin.json` and `mcp.json`)
4. Try it before the pull request: in Claude Code, in a new folder, `/plugin marketplace add <path to this
   repository>`, install, ask a few questions; in Antigravity, `agy plugin install <path>/plugins/kanvi`,
   turn it on, ask the same questions; in Codex, `codex plugin marketplace add <path to this repository>`,
   `codex plugin add kanvi@continuoustech`, ask the same questions.
5. Pull request; the lead merges.
6. Claude Code users get it through auto-update, or with `/plugin marketplace update continuoustech` and then
   `/reload-plugins`. Antigravity users pull and reinstall (see above). Codex users run
   `codex plugin marketplace upgrade continuoustech` and install again.

Also raise `version` when the server URL or the sign-in or key setting changes, and change it in `.mcp.json` (both folders), `mcp_config.json`
and `mcp.json` (and in the Codex install command above).

## OpenAI plugin directory (maintainers)

OpenAI takes a ZIP uploaded to its plugin portal, not this repository. Build it from the repository root:

```
python scripts/build_openai_zip.py
```

It writes `dist/kanvi-<version>-openai.zip` (`dist/` is not committed) with only OpenAI's files at the archive root:
`plugin.json`, `mcp.json`, `skills/`, `assets/icon.png`. It leaves out the Claude and Antigravity files (manifests,
`assets/logo.png`) and the plugin's `README.md` (Claude and Antigravity install steps), and writes `/` in paths
(PowerShell 5.1's `Compress-Archive` writes `\`, which the portal rejects). It stops on a listing field over OpenAI's
limits, and when the skill's `version` differs from the plugin's (copy the skill first). Raise `version` before each
new upload; the portal refuses a version it already has.

## Official MCP Registry (maintainers)

`server.json` lists the server in the official MCP Registry (https://registry.modelcontextprotocol.io) as
`in.agentsai/kanvi`: only the name, a description and the live URL (`https://api.kanvi.agentsai.in/mcp`), no code.
Aggregators such as Glama, PulseMCP and GitHub's MCP list read it from there. It does not list us in Claude, ChatGPT
or Gemini; those take their own submissions.

- **Name:** `in.agentsai` is our domain `agentsai.in` reversed. The registry lets only the owner of that domain
  publish under it, proven by a DNS TXT record on `agentsai.in`. The name cannot be changed once published.
- **Key:** an Ed25519 key pair. The private key is kept outside every repository (the lead's machine and the team's
  secret store, never committed); its public half is the TXT record
  `v=MCPv1; k=ed25519; p=<public key>` on `agentsai.in` (the root, not a subdomain). Leave that record in place.
- **Publish or update** (raise `version` in `server.json` first, from this folder):
  1. `mcp-publisher validate`
  2. `mcp-publisher login dns --domain agentsai.in --private-key <private key in hex>`
  3. `mcp-publisher publish`
  4. Check: `curl "https://registry.modelcontextprotocol.io/v0.1/servers?search=in.agentsai/kanvi"`
- Raise the version and publish again when the server URL or the description changes.
