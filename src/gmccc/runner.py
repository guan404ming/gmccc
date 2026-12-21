"""Install and remove skills via openskills, and the global rules."""

import json
import shutil
import subprocess
from pathlib import Path
from urllib.request import urlopen

DEFAULT_SKILLS_REPO = "guan404ming/gmccc"
SKILLS_DIRS = {
    "claude": Path.home() / ".claude" / "skills",
    "codex": Path.home() / ".agents" / "skills",
}
RULES_URL = f"https://raw.githubusercontent.com/{DEFAULT_SKILLS_REPO}/main/CLAUDE.md"
RULES_FILES = [
    Path.home() / ".claude" / "CLAUDE.md",
    Path.home() / ".codex" / "AGENTS.md",
]


def setup():
    """Install skills globally via openskills, then the global rules."""
    repo = DEFAULT_SKILLS_REPO
    cmd = ["npx", "--yes", "openskills", "install", repo, "--global", "-y"]
    print(f"Installing skills from {repo}...")
    subprocess.run(cmd, check=True)
    count = _install_repo_skills(
        SKILLS_DIRS["claude"], SKILLS_DIRS["codex"], repo
    )
    print(f"Installed {count} Codex skills in {SKILLS_DIRS['codex']}")
    print("Installing global rules...")
    with urlopen(RULES_URL) as response:
        rules = response.read()
    for rules_file in RULES_FILES:
        rules_file.parent.mkdir(parents=True, exist_ok=True)
        rules_file.write_bytes(rules)
    print("Done.")


def uninstall():
    """Remove skills and the global rules."""
    removed = 0
    for agent, skills_dir in SKILLS_DIRS.items():
        count = _remove_repo_skills(skills_dir, DEFAULT_SKILLS_REPO)
        removed += count
        print(f"Removed {count} {agent} skills from {skills_dir}")

    if not removed:
        print("No gmccc skills found")

    for rules_file in RULES_FILES:
        rules_file.unlink(missing_ok=True)

    print("Done.")


def _skill_source(skill_dir: Path) -> str | None:
    metadata = skill_dir / ".openskills.json"
    try:
        return json.loads(metadata.read_text()).get("source")
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return None


def _repo_skills(skills_dir: Path, repo: str) -> list[Path]:
    if not skills_dir.exists():
        return []
    return sorted(
        path
        for path in skills_dir.iterdir()
        if path.is_dir() and _skill_source(path) == repo
    )


def _remove_repo_skills(skills_dir: Path, repo: str) -> int:
    skills = _repo_skills(skills_dir, repo)
    for skill_dir in skills:
        shutil.rmtree(skill_dir)
    return len(skills)


def _raise_skill_conflicts(
    source_skills: list[Path], target_dir: Path, repo: str
) -> None:
    conflicts = [
        target_dir / source.name
        for source in source_skills
        if (target_dir / source.name).exists()
        and _skill_source(target_dir / source.name) != repo
    ]
    if conflicts:
        names = ", ".join(path.name for path in conflicts)
        raise FileExistsError(f"Skills already installed from another source: {names}")


def _install_repo_skills(source_dir: Path, target_dir: Path, repo: str) -> int:
    source_skills = _repo_skills(source_dir, repo)
    if not source_skills:
        raise RuntimeError(f"No skills found for {repo}")

    _raise_skill_conflicts(source_skills, target_dir, repo)

    target_dir.mkdir(parents=True, exist_ok=True)
    _remove_repo_skills(target_dir, repo)
    for source in source_skills:
        shutil.copytree(source, target_dir / source.name)
    return len(source_skills)
