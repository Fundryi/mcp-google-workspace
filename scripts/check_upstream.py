"""Check whether upstream has new commits and write a hand-off prompt for an AI.

Runs on folder open through .vscode/tasks.json (open the folder or the
.code-workspace file in VS Code and allow automatic tasks once), or by hand:
    python scripts/check_upstream.py
Writes UPSTREAM-UPDATE.md (gitignored) when there is something to merge.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "UPSTREAM-UPDATE.md"

# Upstream files this fork edited. Additive lines only, but a conflict can still land here.
FORK_TOUCHED = [
    ".gitignore",
    ".python-version",
    "Dockerfile",
    "README.md",
    "auth/credential_store.py",
    "auth/google_auth.py",
    "auth/permissions.py",
    "auth/port_resolver.py",
    "auth/scopes.py",
    "auth/service_decorator.py",
    "core/attachment_storage.py",
    "core/camel_case_middleware.py",
    "core/comments.py",
    "core/log_formatter.py",
    "core/server.py",
    "core/tool_tiers.yaml",
    "core/utils.py",
    "gappsscript/apps_script_tools.py",
    "gcalendar/calendar_tools.py",
    "gchat/chat_tools.py",
    "gcontacts/contacts_tools.py",
    "gdocs/docs_tools.py",
    "gdrive/drive_helpers.py",
    "gdrive/drive_tools.py",
    "gmail/gmail_helpers.py",
    "gmail/gmail_tools.py",
    "gtasks/tasks_tools.py",
    "main.py",
    "pyproject.toml",
    "skills/managing-google-workspace/SKILL.md",
    "skills/managing-google-workspace/references/apps-script.md",
    "skills/managing-google-workspace/references/calendar.md",
    "skills/managing-google-workspace/references/chat.md",
    "skills/managing-google-workspace/references/contacts.md",
    "skills/managing-google-workspace/references/drive.md",
    "skills/managing-google-workspace/references/gmail.md",
    "skills/managing-google-workspace/references/server-options.md",
    "skills/managing-google-workspace/references/tasks.md",
    "tests/conftest.py",
    "tests/core/test_attachment_storage.py",
    "tests/core/test_camel_case_middleware.py",
    "tests/core/test_server_instructions.py",
    "tests/core/test_service_scope_isolation.py",
    "tests/core/test_toolset_headers.py",
    "tests/gappsscript/test_apps_script_tools.py",
    "tests/gchat/test_chat_tools.py",
    "tests/gcontacts/test_contacts_integration.py",
    "tests/gdrive/test_local_file_access.py",
    "tests/gtasks/test_tasks_tools.py",
    "tests/test_log_hygiene.py",
    "tests/test_skill_sync.py",
]

PROMPT = """Merge the latest upstream into this fork without losing our additions.

Context: this repo is an independent fork of taylorwilsdon/google_workspace_mcp.
Our additions are listed in README.md ("About this fork") and, per upstream file
with what to re-apply, in FORK-LEDGER.local.md.
New tools live in *_extended_tools.py modules; keep the upstream imports and
other fork edits additive. AGENTS.md holds the rules for this repo.

Steps:
1. git fetch upstream && git merge upstream/main
2. If a file conflicts, keep upstream's structure and re-attach our lines
   (the list of touched files is below).
3. If the merge took upstream's pyproject.toml, restore our security floors
   and the skills package-data line, re-lock with `uvx uv@0.13.10 lock`, then
   uv sync --frozen --group test
4. uv run --frozen ruff check . && uv run --frozen pytest
   (on Windows, see AGENTS.md "House style" for the five known upstream
   failures and the two huge.csv errors; everything else must pass)
5. Check tests/gmail/test_gmail_extended_tools.py still pins the extended
   tool count and the server starts with --tools gmail.
6. Read the upstream commits below. If one adds a Gmail feature we also
   ported, prefer upstream's version and delete ours.
7. Commit and push.
"""


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.strip()


def main() -> int:
    try:
        git("fetch", "upstream", "--quiet")
    except subprocess.CalledProcessError as exc:
        print(f"Could not fetch upstream: {exc.stderr.strip()}")
        return 1

    base = sys.argv[1] if len(sys.argv) > 1 else "main"  # override for testing
    log = git("log", "--oneline", f"{base}..upstream/main")
    if not log:
        print("Upstream: up to date.")
        if REPORT.exists():
            REPORT.unlink()
        return 0

    commits = log.splitlines()
    changed = git("diff", "--name-only", f"{base}...upstream/main").splitlines()
    overlap = [f for f in changed if f in FORK_TOUCHED]
    tags = git("tag", "--points-at", "upstream/main")

    lines = [
        f"# Upstream has {len(commits)} new commit(s)" + (f" ({tags})" if tags else ""),
        "",
        "Paste the block below into the AI chat.",
        "",
        "```",
        PROMPT.rstrip(),
        "",
        "Upstream files we also edited (watch these for conflicts):",
        *(f"- {f}" for f in overlap or ["none"]),
        "",
        "New upstream commits:",
        *(f"- {c}" for c in commits),
        "```",
        "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")

    print(
        f"Upstream: {len(commits)} new commit(s). Hand-off written to UPSTREAM-UPDATE.md"
    )
    # Pop the hand-off into the editor so the update is hard to miss.
    try:
        subprocess.run(["code", "-r", str(REPORT)], check=False)
    except FileNotFoundError:
        pass  # no `code` CLI on PATH; the printed summary still lands
    print("Files we also edited:", ", ".join(overlap) or "none")
    for c in commits[:15]:
        print(" ", c)
    if len(commits) > 15:
        print(f"  ... and {len(commits) - 15} more")
    return 0


if __name__ == "__main__":
    sys.exit(main())
