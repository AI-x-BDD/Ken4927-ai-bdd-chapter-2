# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""盤點目標 Skill 及其 SOP 裡 DELEGATE 到的上下游 Skill。"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DELEGATE_SKILL = re.compile(
    r"\[(?P<name>[^\]]+)\]\(\.\./(?P<dir>[^/]+)/SKILL\.md\)"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="盤點目標 Skill 及其 DELEGATE 到的上下游 Skill",
        epilog=(
            "Example: uv run --script scripts/盤點_呼叫鏈.py "
            "--skill-name git-conventional-commit"
        ),
    )
    parser.add_argument("--skill-name", required=True, help="目標 Skill 目錄名")
    parser.add_argument(
        "--repo-root",
        default=".",
        help="repo 根目錄，預設為目前工作目錄",
    )
    return parser.parse_args()


def fail(message: str, code: int = 2) -> None:
    print(message, file=sys.stderr)
    raise SystemExit(code)


def list_part_files(skill_dir: Path, part: str) -> list[str]:
    folder = skill_dir / part
    if not folder.is_dir():
        return []
    return sorted(
        str(path.relative_to(skill_dir)).replace("\\", "/")
        for path in folder.rglob("*")
        if path.is_file()
    )


def read_skill(skill_dir: Path) -> dict:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        fail(
            f'Error: 找不到 SKILL.md。預期路徑：{skill_md}',
        )
    text = skill_md.read_text(encoding="utf-8")
    delegates = []
    for match in DELEGATE_SKILL.finditer(text):
        delegates.append(
            {
                "name": match.group("name"),
                "skill_dir": match.group("dir"),
            }
        )
    return {
        "skill_name": skill_dir.name,
        "path": str(skill_dir).replace("\\", "/"),
        "has_sop": "# SOP" in text,
        "delegates": delegates,
        "rules": list_part_files(skill_dir, "rules"),
        "templates": list_part_files(skill_dir, "templates"),
        "scripts": list_part_files(skill_dir, "scripts"),
    }


def collect_chain(repo_root: Path, skill_name: str) -> list[dict]:
    agents_root = repo_root / ".agents" / "skills"
    start = agents_root / skill_name
    if not start.is_dir():
        fail(
            "Error: 找不到目標 Skill。"
            f' 收到 --skill-name="{skill_name}"，'
            f"預期目錄：{start}",
        )

    ordered: list[dict] = []
    seen: set[str] = set()
    queue = [skill_name]
    while queue:
        current = queue.pop(0)
        if current in seen:
            continue
        seen.add(current)
        skill_dir = agents_root / current
        if not skill_dir.is_dir():
            fail(
                "Error: Skill 鏈指向不存在的 Skill。"
                f' 收到名稱="{current}"，預期目錄：{skill_dir}',
            )
        info = read_skill(skill_dir)
        ordered.append(info)
        for item in info["delegates"]:
            queue.append(item["skill_dir"])
    return ordered


def main() -> None:
    args = parse_args()
    repo_root = Path(args.repo_root).resolve()
    chain = collect_chain(repo_root, args.skill_name)
    print(
        json.dumps(
            {
                "ok": True,
                "skill_name": args.skill_name,
                "chain": chain,
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
