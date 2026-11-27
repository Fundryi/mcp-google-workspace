"""Keep the bundled Claude skill in step with the registered toolset.

Every tool the server registers must be routed in SKILL.md and documented, with
its full parameter list, in a ``### <tool>`` section under references/. Adding,
renaming, or removing a tool or parameter fails here until the skill follows.
"""

import asyncio
import re
from pathlib import Path

import pytest

import gappsscript.apps_script_tools  # noqa: F401
import gcalendar.calendar_tools  # noqa: F401
import gchat.chat_tools  # noqa: F401
import gcontacts.contacts_tools  # noqa: F401
import gdocs.docs_tools  # noqa: F401
import gdrive.drive_tools  # noqa: F401
import gforms.forms_tools  # noqa: F401
import gmail.gmail_tools  # noqa: F401
import gsearch.search_tools  # noqa: F401
import gsheets.sheets_tools  # noqa: F401
import gslides.slides_tools  # noqa: F401
import gtasks.tasks_tools  # noqa: F401
from auth.oauth_config import is_service_account_enabled
import core.server
from core.server import server
from core.tool_tier_loader import get_tools_for_tier
from gmail.gmail_extended_tools import DELEGATED_TOOL_NAMES

SKILL_DIR = Path(__file__).parent.parent / "skills" / "managing-google-workspace"

# Advertised only in some server modes: user_google_email is dropped under
# OAuth 2.1, and core.utils.hide_local_file_args / hide_remote_only_args swap
# file_path for return_upload_url when local file access is off. The skill
# documents both modes, so these may appear in a table without being live.
MODE_DEPENDENT_PARAMS = {"user_google_email", "file_path", "return_upload_url"}

TOOL_HEADING = re.compile(r"### `?([a-z][a-z0-9_]*)`?")
HEADING_SPLIT = re.compile(r"^(#{1,6} .*)$", re.M)
TABLE = re.compile(r"(?:^\|.*\n?)+", re.M)
BACKTICKED = re.compile(r"`([a-z][a-z0-9_]*)`")
PARENTHESIZED = re.compile(r"\(.*?\)")


def registered_tools():
    """Map each registered tool to its advertised parameter names.

    Runs on a private loop because asyncio.run would clear the thread's current
    loop, breaking later tests that call asyncio.get_event_loop().
    """
    loop = asyncio.new_event_loop()
    try:
        tools = loop.run_until_complete(server.list_tools())
    finally:
        loop.close()
    return {tool.name: set(tool.parameters.get("properties", {})) for tool in tools}


def routed_tools():
    """Tool names in the last column of SKILL.md's routing tables.

    Parameter hints are parenthesized, e.g. `modify_sheet_values` (`chips`).
    """
    cells = (
        row.rstrip(" |").rsplit("|", 1)[-1]
        for row in (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8").splitlines()
        if row.startswith("|")
    )
    return {
        name
        for cell in cells
        for name in BACKTICKED.findall(PARENTHESIZED.sub("", cell))
    }


def documented_tools():
    """Map each ``### <tool>`` section to (file, params in its first table)."""
    sections = {}
    for path in sorted((SKILL_DIR / "references").glob("*.md")):
        chunks = HEADING_SPLIT.split(path.read_text(encoding="utf-8"))
        for heading, body in zip(chunks[1::2], chunks[2::2]):
            match = TOOL_HEADING.fullmatch(heading.strip())
            if not match:
                continue
            table = TABLE.search(body)
            rows = table[0].splitlines()[2:] if table else []
            params = {row.split("|")[1].strip(" `") for row in rows}
            sections[match[1]] = (path.name, params)
    return sections


TOOLS = registered_tools()
ROUTED = routed_tools()
SECTIONS = documented_tools()


def test_every_tiered_tool_is_registered():
    hidden = set() if is_service_account_enabled() else set(DELEGATED_TOOL_NAMES)
    unregistered = set(get_tools_for_tier("complete")) - set(TOOLS) - hidden
    assert not unregistered, (
        f"tool_tiers.yaml names tools this test never registered: {sorted(unregistered)}. "
        "Import the service module that defines them above."
    )


def test_every_registered_tool_is_tiered():
    untiered = set(TOOLS) - set(get_tools_for_tier("complete"))
    assert not untiered, f"Add these tools to core/tool_tiers.yaml: {sorted(untiered)}"


def test_no_stale_tool_names():
    stale = (ROUTED | set(SECTIONS)) - set(TOOLS)
    assert not stale, (
        f"Skill names tools the server no longer registers: {sorted(stale)}"
    )


@pytest.mark.parametrize("tool", sorted(TOOLS))
def test_tool_is_routed(tool):
    assert tool in ROUTED, f"Add a `{tool}` row to a routing table in SKILL.md"


@pytest.mark.parametrize("tool", sorted(TOOLS))
def test_tool_parameters_are_documented(tool):
    assert tool in SECTIONS, (
        f"Add a `### {tool}` section with a parameter table under references/"
    )
    filename, documented = SECTIONS[tool]
    undocumented = TOOLS[tool] - documented
    unknown = documented - TOOLS[tool] - MODE_DEPENDENT_PARAMS
    assert not undocumented and not unknown, (
        f"references/{filename} `{tool}`: "
        f"undocumented={sorted(undocumented)} unknown={sorted(unknown)}"
    )


REPO = SKILL_DIR.parent.parent
AGENT_TEXTS = [
    REPO / "README.md",
    *sorted((REPO / "docs").glob("*.md")),
    *sorted(SKILL_DIR.rglob("*.md")),
]
NOT_TOOLS = {
    "create_formatted_doc": "docs-layout-workflow.md names it as a tool that does not exist",
    "list_sharing": "manage_calendar action value",
    "update_sharing": "manage_calendar action value",
    "modify_members": "manage_contact_group action value",
    "on_form_submit": "Apps Script trigger event type",
}
INSTRUCTIONS_BUDGET = 4000
MUST_CARRY = ("dry_run=True", "confirm=True", "isError", "-32602", "third parties")


def schema_strings():
    values = set()
    loop = asyncio.new_event_loop()
    try:
        stack = [
            tool.parameters for tool in loop.run_until_complete(server.list_tools())
        ]
    finally:
        loop.close()
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            for key, value in node.items():
                if key in ("enum", "const"):
                    values.update(
                        v
                        for v in (value if isinstance(value, list) else [value])
                        if isinstance(v, str)
                    )
                stack.append(value)
        elif isinstance(node, list):
            stack.extend(node)
    return values


EVERY_MODE_TOOLS = set(get_tools_for_tier("complete"))
VERBS = {name.split("_")[0] for name in EVERY_MODE_TOOLS}
SERVICE_WORDS = {
    "gmail",
    "drive",
    "calendar",
    "event",
    "doc",
    "docs",
    "sheet",
    "sheets",
    "spreadsheet",
    "slide",
    "slides",
    "presentation",
    "form",
    "forms",
    "task",
    "tasks",
    "contact",
    "contacts",
    "chat",
    "script",
    "google",
}
SNAKE_NAME = re.compile(r"\b[a-z][a-z0-9]*_[a-z0-9_]*[a-z0-9]\b")
BACKTICKED_SNAKE_NAME = re.compile(r"`([a-z][a-z0-9]*_[a-z0-9_]*[a-z0-9])(?:\(|`)")


def is_tool_shaped(name):
    words = name.split("_")
    return words[0] in VERBS or not SERVICE_WORDS.isdisjoint(words)


KNOWN_NON_TOOLS = (
    {param for params in TOOLS.values() for param in params}
    | schema_strings()
    | set(NOT_TOOLS)
)


def test_backticked_markdown_names_and_instruction_names_are_registered():
    found = [
        (f"{path.relative_to(REPO).as_posix()}:{number}", name)
        for path in AGENT_TEXTS
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
        for name in BACKTICKED_SNAKE_NAME.findall(line)
    ]
    found += [
        ("instructions", name)
        for name in SNAKE_NAME.findall(core.server._SARDINE_NOTES)
    ]
    unknown = [
        f"{where}: {name}"
        for where, name in found
        if is_tool_shaped(name)
        and name not in EVERY_MODE_TOOLS
        and name not in KNOWN_NON_TOOLS
    ]
    assert not unknown, f"Agent texts name tools that no mode registers: {unknown}"


def test_builtin_instructions_fit_the_budget(monkeypatch):
    long_address = "someone.with.a.rather.long.mailbox.name@subdomain.example.com"
    monkeypatch.delenv("WORKSPACE_MCP_SERVER_INSTRUCTIONS", raising=False)
    monkeypatch.setattr(core.server, "USER_GOOGLE_EMAIL", long_address)
    monkeypatch.setattr(core.server, "is_trust_gateway_identity", lambda: False)
    worst = "\n\n".join(
        filter(
            None, [core.server.get_server_instructions(), core.server._SARDINE_NOTES]
        )
    )
    assert long_address in worst
    assert len(worst) < INSTRUCTIONS_BUDGET, len(worst)


@pytest.mark.parametrize("text", ["instructions", "SKILL.md"])
def test_safety_words_present_smoke_only(text):
    body = (
        core.server._SARDINE_NOTES
        if text == "instructions"
        else (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    )
    missing = [word for word in MUST_CARRY if word not in body]
    assert not missing, f"{text} lost {missing}"


def expected_served_files():
    return {
        path.relative_to(SKILL_DIR).as_posix()
        for path in SKILL_DIR.rglob("*")
        if path.is_file() and path.relative_to(SKILL_DIR).parts[0] != "evaluations"
    }


def test_registered_server_serves_skill_and_reference():
    from fastmcp import Client
    from fastmcp.skills import SkillsClientExtension

    async def read():
        async with Client(
            server, mode="auto", extensions=[SkillsClientExtension()]
        ) as client:
            listed = await client.list_skills()
            skill = await client.read_skill(f"skill://{SKILL_DIR.name}/SKILL.md")
            reference = await client.read_resource(
                f"skill://{SKILL_DIR.name}/references/gmail.md"
            )
            return listed, skill, reference

    loop = asyncio.new_event_loop()
    try:
        listed, skill, reference = loop.run_until_complete(read())
    finally:
        loop.close()
    assert [entry.frontmatter.root["name"] for entry in listed] == [SKILL_DIR.name]
    assert set(skill.files) == expected_served_files()
    assert not any(path.startswith("evaluations/") for path in skill.files)
    assert skill.files["SKILL.md"] == (SKILL_DIR / "SKILL.md").read_bytes()
    assert (
        reference[0].text.encode()
        == (SKILL_DIR / "references" / "gmail.md").read_bytes()
    )


def test_served_skill_files_match_package_data():
    import tomllib

    patterns = tomllib.loads((REPO / "pyproject.toml").read_text(encoding="utf-8"))[
        "tool"
    ]["setuptools"]["package-data"]["skills"]
    covered = {
        path.relative_to(SKILL_DIR).as_posix()
        for pattern in patterns
        for path in SKILL_DIR.parent.glob(pattern)
    }
    uncovered = expected_served_files() - covered
    assert not uncovered, f"pyproject.toml package-data globs miss {sorted(uncovered)}"
