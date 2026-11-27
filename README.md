> **Fork notice:** This is a fork of
> [taylorwilsdon/google_workspace_mcp](https://github.com/taylorwilsdon/google_workspace_mcp)
> with a handful of additions (multi-account stdio sessions, delegated Gmail
> write tools, retry/backoff hardening). All credit for the server belongs to
> the upstream project; use it for the canonical releases, PyPI package, and
> documentation. This fork is maintained independently and is not published
> to PyPI or the MCP registry.

<div align="center">

# <span style="color:#cad8d9">Google Workspace MCP Server</span> <img src="https://github.com/user-attachments/assets/b89524e4-6e6e-49e6-ba77-00d6df0c6e5c" width="80" align="right" />

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/downloads/)
[![PyPI](https://img.shields.io/pypi/v/workspace-mcp.svg)](https://pypi.org/project/workspace-mcp/)
[![PyPI Downloads](https://static.pepy.tech/personalized-badge/workspace-mcp?period=total&units=NONE&left_color=GREY&right_color=BLUE&left_text=pypi+downloads)](https://pepy.tech/projects/workspace-mcp)
[![MCP Toplist](https://mcptoplist.com/badge/glama%2Ftaylorwilsdon%2Fgoogle_workspace_mcp.svg)](https://mcptoplist.com/server/glama%2Ftaylorwilsdon%2Fgoogle_workspace_mcp)
[![Website](https://img.shields.io/badge/Website-workspacemcp.com-green.svg)](https://workspacemcp.com/?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=badge-website)

*Full natural language control over Google Calendar, Drive, Gmail, Docs, Sheets, Slides, Forms, Tasks, Contacts, and Chat through all MCP clients, AI assistants and developer tools.*
*Includes a full featured CLI & Code Mode for use with tools like Claude Code and Codex!*

**The fastest, most feature-complete Google Workspace MCP server** is in a class of it's own: it can do things that Google's own tooling and the built in integrations with Claude and ChatGPT can't come close to with multi-user support, rich fine-grained editing tools and the most extensive coverage of any Workspace AI integration in existence. 

By leveraging native OAuth 2.1, stateless deployment capability and external auth server & gateway passthrough auth support, it's also the only Workspace MCP you can host for your whole organization centrally & securely! Supports all free Google accounts & Google Workspace plans with expanded app options like Chat & Spaces.

</div>

<p align="center">
  <a href="https://workspacemcp.com/docs?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=hero-docs">
    <img src="https://img.shields.io/badge/Read%20the%20Docs-0969DA?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Read the Docs">
  </a><a href="https://workspacemcp.com/quick-start?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=hero-quickstart">
    <img src="https://img.shields.io/badge/Quick%20Start-2EA44F?style=for-the-badge" alt="Quick Start Guide">
  </a>
</p>

<div align="center">
<a href="https://www.pulsemcp.com/servers/taylorwilsdon-google-workspace">
<img width="375" src="https://github.com/user-attachments/assets/0794ef1a-dc1c-447d-9661-9c704d7acc9d" align="center"/>
</a>
</div>

<div align="center">
<a href="https://workspacemcp.com/workspace-mcp-cloud?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=hero-cloud"><img width="400" height="53" alt="workspace-cloud" src="https://github.com/user-attachments/assets/349a6bab-c83a-4254-be2e-4ac6a9e8b3e5" /></a>
</div>

---

**See it in action:**
<div align="center">
  <video width="400" src="https://github.com/user-attachments/assets/a342ebb4-1319-4060-a974-39d202329710"></video>
</div>

---

## What It Does

Workspace MCP connects AI assistants to all twelve major Google Workspace services - 120+ tools behind a single MCP server, with OAuth 2.1 multi-user auth, three progressive tool tiers, read-only mode, a full CLI, and stateless container deployment. It runs locally over stdio for legacy clients and remotely over streamable HTTP with full implementation of the latest MCP spec.

The README covers just enough to get you running, with extensive documentation on the website:

| Where to go | What you'll find |
|:---|:---|
| **[Quick&nbsp;Start](https://workspacemcp.com/quick-start?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=nav-quickstart)** | Google Cloud setup, credentials, and client connection with screenshots |
| **[Full&nbsp;Documentation](https://workspacemcp.com/docs?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=nav-docs)** | Every tool, parameter, and auth mode |
| **[Advanced&nbsp;Deployment](https://workspacemcp.com/docs/deployment?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=nav-deployment)** | Reverse proxy & nginx config, origin validation, credential store backends (GCS/CMEK), [trusted-gateway identity](https://workspacemcp.com/docs/deployment/gateway-identity?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=nav-gateway-identity), and the complete environment variable reference |
| **[Client&nbsp;Setup&nbsp;Guides](https://workspacemcp.com/guides?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=nav-guides)** | Claude Desktop/web Connectors, ChatGPT Developer Mode, and more |
| **[FAQ&nbsp;&&nbsp;Troubleshooting](https://workspacemcp.com/welcome/faq?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=nav-faq)** | Enabling Google APIs, OAuth errors, redirect URIs, Google Chat setup, client quirks |

## <span style="color:#adbcbc">Security & Compliance</span>

<table>
<tr>
<td valign="top" width="50%">

**For Security Teams**

By default, this server sends no data anywhere except Google's APIs, on behalf of the authenticated user, using your own OAuth client credentials. There is no usage reporting, analytics, license server, or SaaS dependency outside optional OTel support for your own usage.

- **Fully open source** — every line is auditable in this repo
- **Your OAuth client, your GCP project** — credentials never leave your environment & you control scopes
- **You control the network** — deploy behind your reverse proxy, in your VPC, on your own terms
- **Stateless mode** — zero disk writes for locked-down container environments
- **Sensitive path blocking** — local file reads default to the managed attachment directory, and `validate_file_path()` also blocks `.env` and `.env.*` files, the server's own credentials directory, and common credential stores such as `~/.ssh/` and `~/.aws/` as a best-effort backstop if `ALLOWED_FILE_DIRS` is broadened

Full dependency tree in `pyproject.toml`, pinned in `uv.lock`.

</td>
<td valign="top" width="50%">

**For Legal & Procurement**

This project is [MIT licensed](LICENSE) — 

- **Use commercially without restriction** — build products, sell services, deploy internally
- **Fork, embed, redistribute** — MIT requires only attribution
- **No CLA** — contributions remain under MIT
- **No built-in telemetry to disclose** — optional tracing is off unless you configure it
- **No network effects** — the server never contacts any endpoint you didn't configure
- **Standard dependency licenses** — MIT, Apache 2.0, and BSD throughout the dependency chain; no copyleft, no AGPL
</td>
</tr>
</table>

## Services

<table width="100%" align="center">
<tr>
<td align="center" width="25%">
<h3>📧</h3><a href="https://workspacemcp.com/gmail?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=services-gmail"><b>Gmail</b></a><br>
<sub>55 tools - search, send, draft,<br>labels, filters, attachments</sub>
</td>
<td align="center" width="25%">
<h3>📁</h3><a href="https://workspacemcp.com/google-drive?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=services-google-drive"><b>Drive</b></a><br>
<sub>20 tools - search, create, share,<br>import Office files</sub>
</td>
<td align="center" width="25%">
<h3>📅</h3><a href="https://workspacemcp.com/google-calendar?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=services-google-calendar"><b>Calendar</b></a><br>
<sub>11 tools - events, sharing, free/busy,<br>Out of Office, Focus Time</sub>
</td>
<td align="center" width="25%">
<h3>📝</h3><a href="https://workspacemcp.com/google-docs?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=services-google-docs"><b>Docs</b></a><br>
<sub>19 tools - edit, style, tables,<br>tabs, comments, export</sub>
</td>
</tr>
<tr>
<td align="center" width="25%">
<h3>📊</h3><a href="https://workspacemcp.com/google-sheets?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=services-google-sheets"><b>Sheets</b></a><br>
<sub>16 tools - ranges, tables,<br>formatting, conditional rules</sub>
</td>
<td align="center" width="25%">
<h3>🖼️</h3><a href="https://workspacemcp.com/google-slides?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=services-google-slides"><b>Slides</b></a><br>
<sub>6 tools - create, read, batch update,<br>slide images, comments</sub>
</td>
<td align="center" width="25%">
<h3>📋</h3><a href="https://workspacemcp.com/google-forms?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=services-google-forms"><b>Forms</b></a><br>
<sub>6 tools - build forms, publish,<br>read responses</sub>
</td>
<td align="center" width="25%">
<h3>✅</h3><a href="https://workspacemcp.com/google-tasks?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=services-google-tasks"><b>Tasks</b></a><br>
<sub>6 tools - tasks & lists<br>with hierarchy</sub>
</td>
</tr>
<tr>
<td align="center" width="25%">
<h3>👤</h3><a href="https://workspacemcp.com/google-contacts?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=services-google-contacts"><b>Contacts</b></a><br>
<sub>9 tools - people, groups,<br>batch operations</sub>
</td>
<td align="center" width="25%">
<h3>💬</h3><a href="https://workspacemcp.com/google-chat?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=services-google-chat"><b>Chat</b></a><br>
<sub>8 tools - spaces, messages,<br>search, reactions</sub>
</td>
<td align="center" width="25%">
<h3>🔍</h3><a href="https://workspacemcp.com/google-search?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=services-google-search"><b>Custom Search</b></a><br>
<sub>2 tools - programmable<br>web search</sub>
</td>
<td align="center" width="25%">
<h3>⚡</h3><a href="https://workspacemcp.com/google-apps-script?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=services-google-apps-script"><b>Apps Script</b></a><br>
<sub>11 tools - write, deploy,<br>run & debug scripts</sub>
</td>
</tr>
</table>

Counts show this fork's complete catalog per service: auth tools excluded, the seven delegated Gmail tools included. A running server lists fewer when filters apply.

Each page lists every tool with its tier, parameters, required scopes, and example prompts. The [complete reference](https://workspacemcp.com/docs?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=services-docs-all) covers all twelve in one place.

> 💬 **Google Chat** needs a one-time Chat app configuration and a Workspace account - see the [Chat setup FAQ](https://workspacemcp.com/welcome/faq?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=services-chat-faq).

## About this fork

This is an independent fork of [taylorwilsdon/google_workspace_mcp](https://github.com/taylorwilsdon/google_workspace_mcp). It adds the Gmail management tools that upstream does not ship. Everything else is upstream, apart from a few small callability edits: a server instructions block (writes are live unless `--read-only`; params are snake_case, `file_url` is accepted for `create_drive_file`'s `fileUrl`), `Args:` sections on the docs and comment tools so every parameter carries a description, and a final `Capped at N` line on list tools that stopped at their cap (search_docs, list_docs_in_folder, comments, revisions, activity, Gmail history).

Added tools live in `gmail/gmail_extended_tools.py` (41 tools):

- Trash: `trash_gmail_message`, `untrash_gmail_message`, `trash_gmail_thread`, `untrash_gmail_thread`. Messages and threads are never deleted for good, and the `https://mail.google.com/` scope is never requested. That is a deliberate choice.
- Drafts: `list_gmail_drafts`, `get_gmail_draft`, `update_gmail_draft`, `delete_gmail_draft`, `send_gmail_draft`. `update_gmail_draft` edits the draft in place and reports the headers Gmail stored. Attachments and reply headers always survive; a new `body` replaces the text and HTML parts, and without one they stay as they are. An explicit subject is always kept as given, even inside a thread.
- Threads and labels: `list_gmail_threads`, `modify_gmail_thread_labels`, `get_gmail_label`, `get_gmail_filter`.
- Mailbox: `get_gmail_profile`, `list_gmail_accounts`, `watch_gmail_mailbox`, `stop_gmail_mailbox_watch`.
- Catch-up and bulk actions: `list_gmail_history`, `summarize_gmail_messages`, `modify_gmail_messages_by_query`, `apply_gmail_filter_to_existing_mail`.
- Settings: vacation responder, IMAP, POP, display language, auto-forwarding (get and update for each).
- Forwarding addresses (list, get, create, delete) and send-as aliases (list, get, create, update, delete, verify).

At `--tool-tier extended` the fork loads trash, drafts, threads, the label, filter and profile lookups, `get_gmail_vacation_settings`, `list_gmail_history` and `modify_gmail_messages_by_query`, plus upstream's `get_gmail_threads_content_batch` and `batch_modify_gmail_message_labels`. Everything else above needs `--tool-tier complete`.

### Private and Workspace accounts in one server

Writes to auto-forwarding, forwarding addresses, and send-as aliases (7 tools) need the `gmail.settings.sharing` scope. The server only requests that scope when a service account is configured, so private OAuth accounts never see it on the consent screen. Google only grants it to a service account with domain-wide delegation, so they work on Workspace accounts served that way and on nothing else. The server handles this by itself:

- `list_gmail_accounts` reports every account with its type and what it can do, for example `me@gmail.com | private, oauth | core tools` and `<any mailbox>@firma.example | workspace, delegated | all tools`. Agents should call it first.
- The 7 tools check the account before any Google call. On an account that is not delegated they return a message that points to `list_gmail_accounts` instead of a 403 from Google.
- When no service account is configured at all, the 7 tools are removed at startup. With `--tools gmail` you then see 50 tools instead of 57.
- One server can hold OAuth credentials for private accounts and a delegated service account for Workspace domains at the same time. Set `GOOGLE_SERVICE_ACCOUNT_KEY_FILE`, `USER_GOOGLE_EMAIL`, and `DWD_ALLOWED_DOMAINS=firma.example`. Addresses in those domains use the service account. Any other address that has gone through `start_google_auth` uses its own OAuth credentials. Addresses with neither are rejected, as in upstream. Without `DWD_ALLOWED_DOMAINS` the service account serves every address, which is upstream's behaviour.

### Email allowlist

Set `WORKSPACE_ALLOWED_EMAILS` (comma separated) or put an `allowed.txt` file (one address per line, `#` comments allowed) in the credentials directory. Once either exists, accounts that are not listed cannot complete OAuth and cannot be impersonated through a service account. An empty list blocks every account. When neither exists the allowlist is off and the server behaves like upstream.

### Staying current with upstream

Open `mcp-google-workspace.code-workspace` (or the folder) in VS Code and allow automatic tasks once. On every open, the task `Upstream: check for updates` (`.vscode/tasks.json`) runs `scripts/check_upstream.py`, which fetches upstream. When new commits exist it writes and opens `UPSTREAM-UPDATE.md`, which holds a ready prompt you can paste into an AI chat to do the merge. You can also run it by hand: `python scripts/check_upstream.py`.

Manual flow:

```sh
git fetch upstream
git log --oneline main..upstream/main   # what is new
git merge upstream/main                 # clean as long as our changes stay additive
uv sync --frozen --group test
uv run --frozen pytest
```

### Fixes on top of upstream

- Several accounts in one stdio session. Upstream binds each MCP session to the first account whose token refreshes, so a second account fails an hour in with "Session already bound to a different user" and an endless sign-in loop. Now several legacy OAuth accounts share one stdio session: `user_google_email` selects the account on every call, and a refresh leaves an existing binding in place when a different account bound the session first, storing the newly refreshed account without rebinding.
- No surprise browser tabs. Only the `start_google_auth` tool opens a tab. A normal tool call that finds no credentials returns the sign-in URL in its error instead. `WORKSPACE_MCP_NO_BROWSER=1` turns the tab off for `start_google_auth` too.
- A network blip or a Google 5xx during token refresh returns an error for that one call. It no longer throws the stored token away and asks for a new sign-in. Only revoked or deleted grants do that.
- Rate limits are retried. A 429 or a 403 `rateLimitExceeded` waits 2, 4, then 8 seconds (or Google's `Retry-After`) before the call fails. Google refuses these before doing any work, so repeating is safe for writes too.
- One token refresh per account at a time. Parallel calls on the same account wait for the first refresh and reuse it.
- Credential files are written to a temp file and renamed, so a crash mid-write cannot truncate a token file.
- Sign-in works without a browser on the server. `start_google_auth` prints a URL. Open it on any machine and accept. The browser then lands on a `localhost` page that does not load. Copy that address and pass it to `complete_google_auth` (in the chat, or through `scripts/auth.py`, which asks for one paste per account). The server picks this mode by itself when it finds no browser: `SSH_CONNECTION` set, Linux without `DISPLAY`, or `WORKSPACE_MCP_NO_BROWSER=1`. On a desktop the tab still opens as before. A pasted link works once and for 10 minutes; the allowlist applies to it like to any other sign-in. `WORKSPACE_MCP_PORT` now beats a stray `PORT` variable for the callback port.
- API keys stay out of error text. A failed Google call used to return the full request URL to the caller, and `search_custom` puts `GOOGLE_PSE_API_KEY` in that URL. The query string now reads `?<query-redacted>`.
- Windows paths work in `file_path`. The Drive import tools rejected `C:\...` paths because the drive letter looked like a URL scheme.
- Downloaded attachments are kept for 24 hours (upstream: 1 hour), so a failed transfer can be retried, then deleted. Cleanup runs at server start (files left from earlier runs), every hour in the background, and on every attachment call, so old files go even when no tool runs.
- Large Gmail messages upload in chunks. Drafts and sends above 4 MiB use Gmail's resumable upload, so a 25 MB attachment no longer times out on a slow uplink.

### Files when the server runs on another machine

Installed locally, attachments take a file path and nothing else is needed. Behind MCPHub or any other remote host, the server cannot see the caller's disk, and MCP has no file upload yet. See [docs/REMOTE-FILES.md](docs/REMOTE-FILES.md): small files go in as base64 `content`, large ones through `scripts/mcp_file_call.py`, a one-file helper that sends the file without passing it through the model. A path the server cannot find now fails with a pointer to that guide.

### MCP protocol

This fork runs on FastMCP 4 and MCP SDK 2, as upstream does since v2.0. The same command, stdio or HTTP, answers both kinds of client:

- 2026-07-28: stateless. The client calls `server/discover`, then sends the version with every request. There is no `initialize` step.
- 2024-11-05 to 2025-11-25: the old `initialize` handshake. MCP Router and other older hosts use this.

For an agent calling the tools:

- Call `list_gmail_accounts` first. It names every stored account and what it can do.
- A failed call is a normal tool result with `isError: true` and a plain text body. Examples: `API error in search_gmail_messages: <HttpError 400 ...>`, or a list of missing or invalid arguments. URL query strings in that text read `?<query-redacted>`.
- An unknown tool name is a JSON-RPC error `-32602` (`Unknown tool: <name>`). It usually means the tool is not loaded with the current filters (`--tools`, tier, read-only, permissions, disabled tools). A tool excluded by the request's `X-MCP-Toolsets` / `X-MCP-Tools` headers returns an `Unknown tool` error result instead. Behind MCP Router the call never reaches this server: the router itself answers `-32600` ("Could not determine server for tool").
- Every tool carries `readOnlyHint`. `true` means the tool changes nothing, in Google or on disk. Sign-in and attachment downloads say `false` because they write local files.
- The server serves the bundled skill `managing-google-workspace` over the MCP Skills extension (`skills/list`, `skill://managing-google-workspace/SKILL.md`) on 2026-07-28 connections, so a client that supports skills needs no symlink. Older handshake clients see the same files through `resources/list`. The `evaluations/` folder stays out; it is test material, not agent guidance. If the folder is missing or invalid, the server logs the reason to stderr and starts without the skill.

After a merge, start the server in legacy OAuth with `--tools gmail` and no other filters, and check that the tool list still has 57 entries with a service account configured, or 50 without one (14 upstream Gmail tools, `start_google_auth`, `complete_google_auth`, and 41 or 34 from this fork). `tests/test_stdio_tool_listing.py` checks the 50 over a real stdio start, and `tests/gmail/test_gmail_extended_tools.py` pins the 41 fork tools and the 7 delegated ones.

Upstream behavior this fork keeps (since v1.27.0):

| Tool | Behavior |
|------|----------|
| `get_doc_content` | `preserve_context=True` includes links, chips, and document segments. Keep the default for editing indices. |
| `get_doc_as_markdown` | Preserves special characters in link destinations and code delimiters. |
| `manage_event` | Preserves explicit timestamp instants, validates timestamps and IANA zones, and reports saved times and elapsed duration. |
| `send_gmail_message` (also forwarding, with `forward_message_id`), `draft_gmail_message` | Converts bare newlines in caller HTML before composing signatures or quoted content. |
| `list_drive_items(resource_type="shared_drives", include_organizers=True)` | Fetches organizers one request at a time on the shared Google connection. |
| `get_script_activity(action="processes")` | With `script_id`, lists visible runs of that script, including other users' runs. |

Credential-free startup and read-only discovery smoke: `uv run --frozen pytest tests/test_stdio_tool_listing.py -s`. It starts the server, sends MCP `initialize`, `resources/list`, `resources/read` and `tools/list`, then checks a clean exit; it never calls a Google tool.

Read-only mode hides tools requiring Google write scopes. It does not itself hide sign-in and attachment downloads, because their writes affect local credentials or files, not Google account data; other filters (tier, OAuth 2.1, disabled tools) can.

## Quick Start

> Set credentials → pick a launch command → connect your client. Full walkthrough with screenshots: **[workspacemcp.com/quick-start](https://workspacemcp.com/quick-start?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=quickstart-hero)**

You'll need an OAuth client from [Google Cloud Console](https://console.cloud.google.com/) in a project with the Google APIs enabled for the services you plan to use. The docs have [one-click enable links for every API](https://workspacemcp.com/docs?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=quickstart-enable-apis#authentication) plus a single `gcloud services enable` command that covers them all, and the [quick start guide](https://workspacemcp.com/quick-start?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=quickstart-inline) walks through the whole setup in about five minutes.

> **Agentic OAuth clients:** this server only calls Google's REST APIs, so your OAuth client does not need Google's "Use this client for an AI-powered agent" setting. If your organization wants agent traffic labeled for admin controls, create a separate client with that setting enabled; it can't be changed on an existing client after November 12, 2026.

<table>
<tr>
<td valign="top" width="50%">

**Confidential Client**

```bash
# 1. Credentials
export GOOGLE_OAUTH_CLIENT_ID="..."
export GOOGLE_OAUTH_CLIENT_SECRET="..."

# 2. Launch - pick a tier
uvx workspace-mcp --tool-tier core       # essential tools
uvx workspace-mcp --tool-tier extended   # core + management ops
uvx workspace-mcp --tool-tier complete   # everything

# Or cherry-pick services
uvx workspace-mcp --tools gmail drive calendar
```

</td>
<td valign="top" width="50%">

**OAuth 2.1 (PKCE)**

```bash
# 1. Credentials - MCP clients connect with PKCE and no
#    secret, but Google still requires one server-side
export MCP_ENABLE_OAUTH21=true
export GOOGLE_OAUTH_CLIENT_ID="..."
export GOOGLE_OAUTH_CLIENT_SECRET="..."
#    Alternatively, point GOOGLE_CLIENT_SECRET_PATH at a client_secret.json
#    that contains the client id and secret (env vars take precedence).
export WORKSPACE_MCP_PORT=8000
export GOOGLE_OAUTH_REDIRECT_URI="http://localhost:${WORKSPACE_MCP_PORT}/oauth2callback"
export OAUTHLIB_INSECURE_TRANSPORT=1

# 2. Launch - OAuth 2.1 requires HTTP transport
uvx workspace-mcp --transport streamable-http --tool-tier core
```

</td>
</tr>
</table>

**Tool tiers** keep context windows lean: `core` is the essential set, `extended` adds management operations, `complete` loads everything. Combine with `--tools <service> ...`, `--read-only`, or per-service `--permissions`, and subtract individual tools with `--disabled-tools <name> ...` - details in the [server modes docs](https://workspacemcp.com/docs?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=tiers-server-modes#server-modes).

**Per-request toolsets** let HTTP clients sharing one server see different tools, using the same headers as the GitHub MCP server. `X-MCP-Toolsets` takes comma-separated service names (the `--tools` names, e.g. `gmail,drive`) and `X-MCP-Tools` takes comma-separated tool names (e.g. `search_gmail_messages`); when both are sent the request gets the union. Names ignore case and whitespace, unknown names match nothing, and a blank or missing header leaves the tool list unchanged. Headers only narrow what the server already loaded: a tool removed by the tier, `--tools`, `--read-only`, `--permissions` or `--disabled-tools` stays unavailable, and calls to tools outside the request's selection fail as unknown tools.

## Connect Your Client

**Claude Desktop, web & mobile** - run the server in HTTP mode and add it as a **Connector** (Settings → Connectors → Add custom connector). This is the recommended path; the [Connector guide](https://workspacemcp.com/guides/claude-connectors?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=clients-connectors) has step-by-step screenshots. Legacy stdio configuration remains available for clients without Connector support - see the [FAQ](https://workspacemcp.com/welcome/faq?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=clients-connectors-faq).

**Claude Code**

```bash
# Start the server in HTTP mode, then:
claude mcp add --transport http workspace-mcp http://localhost:8000/mcp

# Optional: install the bundled skill for better Workspace tool routing
ln -s "$(pwd)/skills/managing-google-workspace" ~/.claude/skills/managing-google-workspace
```

**ChatGPT** - connect via Developer Mode with the [ChatGPT guide](https://workspacemcp.com/guides/chatgpt-developer-mode?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=clients-chatgpt).

**VS Code, LM Studio, Open WebUI, and everything else** - any MCP client works over streamable HTTP (recommended) or stdio. Client-specific walkthroughs live in the [guides](https://workspacemcp.com/guides?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=clients-guides) and [FAQ](https://workspacemcp.com/welcome/faq?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=clients-guides-faq).

## CLI

`workspace-cli` lists and calls tools against a running server with encrypted, disk-backed OAuth token caching - authenticate once, script forever:

```bash
uv run workspace-cli list
uv run workspace-cli call search_gmail_messages query="is:unread" max_results=5
```

Install globally with `uv tool install .` from this repo. ⚠️ Don't use `uvx workspace-cli` - an abandoned PyPI package squats that name.

## Deployment & Advanced Configuration

Everything you need to run this in production lives in two places. The [documentation](https://workspacemcp.com/docs?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-docs) covers auth modes and server configuration:

- **[OAuth 2.1 multi-user auth](https://workspacemcp.com/docs?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-oauth21#authentication)** - bearer tokens, required for remote or shared HTTP endpoints
- **[Stateless container mode](https://workspacemcp.com/docs?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-stateless#authentication)** - zero disk writes for locked-down deployments
- **[OAuth proxy storage backends](https://workspacemcp.com/docs?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-proxy-storage#authentication)** - memory, disk, or Valkey/Redis for distributed setups
- **[External OAuth provider mode](https://workspacemcp.com/docs?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-external-oauth#authentication)** - bring your own auth server, validate bearer tokens only
- **[Service accounts with domain-wide delegation](https://workspacemcp.com/docs?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-service-accounts#authentication)** - per-request user impersonation with an optional domain allowlist
- **[Trusted-gateway identity](https://workspacemcp.com/docs/deployment/gateway-identity?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-gateway-identity)** - proxy-verified per-user isolation with Pomerium, Cloudflare Access, oauth2-proxy, or any JWKS-verifiable gateway
- **[OpenTelemetry tracing](https://workspacemcp.com/docs?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-otel#server-modes)** - optional, off unless you configure an OTLP endpoint
- **Docker** - `docker build -t workspace-mcp . && docker run -p 8000:8000 workspace-mcp`

The **[Advanced Deployment guide](https://workspacemcp.com/docs/deployment?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-advanced)** covers self-hosting specifics: reverse proxy setup with `WORKSPACE_EXTERNAL_URL` (including the nginx `Origin: null` consent workaround, the `WORKSPACE_MCP_ALLOW_NULL_ORIGIN_CONSENT` escape hatch, and the `Referrer-Policy` pitfall), origin validation and VS Code webview allowlisting, credential store backends (local directory or GCS with CMEK enforcement), and the **[complete environment variable reference](https://workspacemcp.com/docs/deployment?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-env-vars#environment-variables)**.

Production tuning is all environment variables; the names below link to their reference entries.

- **Google API requests:** [`WORKSPACE_MCP_GOOGLE_API_WORKERS`](https://workspacemcp.com/docs/deployment?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-env-vars#WORKSPACE_MCP_GOOGLE_API_WORKERS), [`WORKSPACE_MCP_GOOGLE_API_TIMEOUT_SECONDS`](https://workspacemcp.com/docs/deployment?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-env-vars#WORKSPACE_MCP_GOOGLE_API_TIMEOUT_SECONDS)
- **External OAuth token validation:** [`WORKSPACE_MCP_TOKEN_VALIDATION_WORKERS`](https://workspacemcp.com/docs/deployment?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-env-vars#WORKSPACE_MCP_TOKEN_VALIDATION_WORKERS), [`WORKSPACE_MCP_TOKEN_VALIDATION_CACHE_TTL`](https://workspacemcp.com/docs/deployment?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-env-vars#WORKSPACE_MCP_TOKEN_VALIDATION_CACHE_TTL)
- **Memory ceilings:** [`WORKSPACE_MCP_MAX_FILE_BYTES`](https://workspacemcp.com/docs/deployment?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-env-vars#WORKSPACE_MCP_MAX_FILE_BYTES), [`WORKSPACE_MCP_STATELESS_INLINE_MAX_BYTES`](https://workspacemcp.com/docs/deployment?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-env-vars#WORKSPACE_MCP_STATELESS_INLINE_MAX_BYTES), [`WORKSPACE_MCP_MAX_OFFICE_XML_BYTES`](https://workspacemcp.com/docs/deployment?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-env-vars#WORKSPACE_MCP_MAX_OFFICE_XML_BYTES)
- **Text returned per call:** `get_drive_file_content` returns long content a page at a time by default, so a long file does not fill the model's context. `WORKSPACE_MCP_MAX_CONTENT_CHARS` sets the page size (default `40000`; `0` returns whole content by default). Each page ends with a note giving the `offset` to read on from. This is only the default: a client can always pass `full_content=true` to get the whole file in one call. Text being read page by page is kept in memory for ten minutes so later pages are not downloaded again, within `WORKSPACE_MCP_PAGED_CONTENT_CACHE_BYTES` per process (default `33554432`, 32 MiB; `0` keeps nothing).
- **Sessions and health probes:** [`WORKSPACE_MCP_SESSION_IDLE_TIMEOUT`](https://workspacemcp.com/docs/deployment?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-env-vars#WORKSPACE_MCP_SESSION_IDLE_TIMEOUT), [`WORKSPACE_MCP_READINESS_TIMEOUT_SECONDS`](https://workspacemcp.com/docs/deployment?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-env-vars#WORKSPACE_MCP_READINESS_TIMEOUT_SECONDS)
- **Several instances behind a load balancer:** `WORKSPACE_MCP_STATELESS_HTTP=true` serves streamable HTTP without MCP sessions, so any instance can answer any request, including from clients on the older session-based protocol. Unlike `WORKSPACE_MCP_STATELESS_MODE`, it keeps the configured auth mode and persistence; state that must survive between requests (OAuth proxy storage, for example) needs a shared backend such as Valkey. `WORKSPACE_MCP_SESSION_IDLE_TIMEOUT` has no effect with it on.
- **DNS-rebinding protection:** `WORKSPACE_MCP_ALLOWED_HOSTS`, a comma-separated list of hostnames without ports (for example `workspace-mcp,10.0.0.5`). When set, requests whose `Host` is not loopback, listed, or the host of `WORKSPACE_EXTERNAL_URL` or an allowed origin get `403`, so include every name clients and health probes use. Unset, any `Host` is accepted.
- **Hosted servers without access to the caller's disk:** [`WORKSPACE_MCP_DISABLE_LOCAL_FILES`](https://workspacemcp.com/docs/deployment?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=deploy-env-vars#WORKSPACE_MCP_DISABLE_LOCAL_FILES)
  With local files disabled, `create_drive_file`, `update_drive_file` and the import tools offer `return_upload_url`: the caller PUTs the bytes to the returned URL. If the file sits in a cloud-mirrored folder (Drive for desktop), copy it to a local directory first, since mirrored paths can stall mid-upload.
- **OAuth 2.1 token refresh and lifetimes:** see [`.env.oauth21`](.env.oauth21)
- **OAuth 2.1 consent screen:** `WORKSPACE_MCP_OAUTH_PROXY_REQUIRE_CONSENT=remember` shows the OAuth proxy's consent screen once per browser for each MCP client instead of on every authorization; cross-site navigations are still prompted. The default, `always`, prompts every time. Any other value fails startup.
- **OAuth 2.1 Google account choice:** `WORKSPACE_MCP_OAUTH_PROXY_GOOGLE_PROMPT` sets the `prompt` the OAuth proxy sends to Google's authorization endpoint (default `consent`); external provider mode ignores it. `select_account consent` shows Google's account chooser, so a user signed in to Google with another account can pick the right one, and still returns a refresh token. The only other accepted value is `consent`; anything else fails startup.

**Server instructions:** `WORKSPACE_MCP_SERVER_INSTRUCTIONS` sets the `instructions` text the server returns when a client connects. Clients that defer tools behind a search step, such as Claude Code with tool search, see only tool names and these instructions until they search, so say what the server covers and when to use it, for example `This server is the user's Google Workspace (Gmail, Calendar, Drive). Use these tools for any email, calendar, or file request.` Put the most important sentence first, since clients may truncate (Claude Code keeps the first 2,048 characters). In single-user mode, the `USER_GOOGLE_EMAIL` account context follows this text.

**Upfront tools:** `WORKSPACE_MCP_ALWAYS_LOAD_TOOLS` takes comma-separated tool names (for example `search_gmail_messages,get_events`) and sets `_meta["anthropic/alwaysLoad"]: true` on them in `tools/list`, so Claude Code always loads them instead of deferring them behind tool search; other clients ignore the key. Each one costs context on every turn, so keep the list short. Unset, no tool is marked. A malformed entry fails startup; a name that matches no registered tool is logged and skipped.

For downloads, horizontally scaled or scale-to-zero HTTP deployments (Cloud Run, Kubernetes) can stage attachments in Google Cloud Storage instead of instance-local disk, whose `/attachments/{id}` URL may reach a different instance. Install the `gcs` extra and set `WORKSPACE_MCP_FILES_GCS_BUCKET` to a bucket name; objects are written under `WORKSPACE_MCP_FILES_GCS_PREFIX` (default `attachments`) and handed out as V4 signed URLs valid for one hour, which the client fetches straight from GCS. This also lets stateless mode return download URLs instead of inline files. stdio ignores the setting, since its client reads the local file path directly. The runtime service account needs object read and write access on the bucket — `roles/storage.objectUser`, or `roles/storage.objectCreator` plus `roles/storage.objectViewer` — and, without an exported private key, `roles/iam.serviceAccountTokenCreator` on itself so URLs can be signed through IAM. Read access is not optional: a signed URL carries the signer's authority, so without `storage.objects.get` the upload and the signing both succeed while the client's download fails with `403`. Objects are not deleted by the server, so add a bucket lifecycle rule that removes them after a few hours.

## Security Best Practices

By default this server sends no data anywhere except Google's APIs, using your own OAuth client credentials - no usage reporting, analytics, license server, or SaaS dependency. MIT licensed with no CLA, no dual licensing, and no copyleft in the dependency chain. The full security posture - scope minimization, sensitive-path blocking, stateless mode - is documented at [workspacemcp.com](https://workspacemcp.com/privacy?utm_source=github.com&utm_medium=referral&utm_campaign=readme&utm_content=security-privacy).

A few things worth internalizing before you connect an LLM to your email:

- **Prompt injection is real.** Emails, docs, and events can contain hidden instructions. Only connect trusted data to an LLM, and be deliberate about which write tools you enable.
- **Never commit** `.env`, `client_secret.json`, or `.credentials/` to source control.
- **Local file reads are sandboxed** to the managed attachment directory. Broaden with `ALLOWED_FILE_DIRS` only if you trust the client and its data sources, and keep it as narrow as possible. `.env`, `.env.*`, `~/.ssh/`, `~/.aws/`, the server's credentials directory, and similar paths are blocked as a backstop, but no blocklist can cover every secret on every machine: configure the server for your environment, set `WORKSPACE_MCP_DISABLE_LOCAL_FILES=true` if you don't need local reads, and ideally run it in a sandbox (a container or dedicated user) with nothing sensitive on disk.
- **Production** deployments should use HTTPS and OAuth 2.1.

## Development

```bash
uv sync --group dev    # install deps
uv run ruff check .    # lint
uv run pytest          # test
```

Single-file service modules live in `g<service>/`, tools are registered with `@server.tool` decorators, and tiers are defined in `core/tool_tiers.yaml`. PRs welcome.

## License

MIT - see [`LICENSE`](LICENSE). The license is 21 lines and says what it means.

_Workspace MCP is an independent open-source project and is not affiliated with, endorsed by, or sponsored by Google LLC. Google and Google Workspace are trademarks of Google LLC._

---

Validations:
[![MCP Badge](https://lobehub.com/badge/mcp/taylorwilsdon-google_workspace_mcp)](https://lobehub.com/mcp/taylorwilsdon-google_workspace_mcp)
