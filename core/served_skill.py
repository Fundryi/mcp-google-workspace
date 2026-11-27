import logging
from pathlib import Path

from fastmcp.skills import Skill
from fastmcp.skills.provider import SkillCatalogProvider

from core.server import server

SKILL_DIR = (
    Path(__file__).resolve().parent.parent / "skills" / "managing-google-workspace"
)
UNSERVED_FOLDERS = ("evaluations",)

logger = logging.getLogger(__name__)


def served_files(root: Path) -> dict[str, bytes]:
    files = {}
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if relative.parts[0] in UNSERVED_FOLDERS:
            continue
        if not path.is_symlink() and path.is_dir():
            continue
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Skill file is not a regular file: {relative}")
        files[relative.as_posix()] = path.read_bytes()
    return files


def load_served_skill(root: Path = SKILL_DIR) -> Skill:
    skill = Skill.from_files(served_files(root))
    if skill.name != root.name:
        raise ValueError(
            f"Skill folder {root.name!r} must match its SKILL.md name {skill.name!r}"
        )
    return skill


try:
    server.add_provider(SkillCatalogProvider([load_served_skill()]))
except (OSError, ValueError) as exc:
    logger.error("Skill %s not served: %s", SKILL_DIR.name, exc)
