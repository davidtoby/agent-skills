#!/usr/bin/env python3
"""Check English and Simplified Chinese documentation for changed active skills."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = ["English", "简体中文"]
FENCE = re.compile(r"(?ms)^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*$")


def changed_skills(root: Path, base: str) -> list[Path]:
    def git(*args: str) -> bytes:
        return subprocess.check_output(["git", "-C", str(root), *args])

    revision = git("rev-parse", "--verify", "--end-of-options", f"{base}^{{commit}}").decode().strip()
    changed = git("diff", "--no-renames", "--name-only", "-z", revision, "--", "skills/")
    untracked = git("ls-files", "--others", "--exclude-standard", "-z", "--", "skills/")
    skills = set()
    for name in (changed + untracked).split(b"\0"):
        path = Path(os.fsdecode(name))
        if not name or any(part.startswith(".") for part in path.parts[1:]):
            continue
        for parent in path.parents:
            if parent == Path("skills"):
                break
            if (root / parent / "SKILL.md").is_file():
                skills.add(root / parent)
                break
    return sorted(skills)


def prose(text: str) -> str:
    text = re.sub(r"(?m)^ {0,3}#{1,6}[ \t]+.*$", "", text)
    text = re.sub(r"`[^`\n]*`|\]\([^()\n]*\)|https?://\S+", "", text)
    return text


def looks_english(text: str) -> bool:
    return len(re.findall(r"\b[A-Za-z]{2,}\b", text, flags=re.ASCII)) >= 5


def looks_chinese(text: str) -> bool:
    return len(re.findall(r"[\u3400-\u4dbf\u4e00-\u9fff]", text)) >= 5


def check_document(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors = []
    if path.name == "SKILL.md":
        frontmatter = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*\n", text, re.DOTALL)
        description = re.search(r"(?m)^description:[ \t]+([^\n]+)$", frontmatter[1]) if frontmatter else None
        value = prose(description[1].strip()) if description else ""
        if not (looks_english(value) and looks_chinese(value)):
            errors.append("write one single-line frontmatter description in English and Simplified Chinese")
        if frontmatter:
            text = text[frontmatter.end():]

    text = re.sub(r"(?s)<!--.*?-->", "", FENCE.sub("", text))
    sections = list(re.finditer(r"(?m)^ {0,3}##[ \t]+(.+?)[ \t]*$", text))
    if [section[1] for section in sections] != LANGUAGES:
        return errors + ["use exactly two level-two headings in order: '## English' and '## 简体中文'"]
    en, zh = sections
    if not looks_english(prose(text[en.end():zh.start()])):
        errors.append("add English prose under '## English'")
    if not looks_chinese(prose(text[zh.end():])):
        errors.append("add Simplified Chinese prose under '## 简体中文'")
    return errors


def check_skill(skill: Path):
    for doc in sorted(skill.rglob("*.md")):
        parents = doc.parent.relative_to(skill)
        if any(part.startswith(".") for part in doc.relative_to(skill).parts):
            continue
        if any((skill.joinpath(*parents.parts[:depth]) / "SKILL.md").is_file()
               for depth in range(1, len(parents.parts) + 1)):
            continue  # A nested skill is validated only when it changes itself.
        for message in check_document(doc):
            yield doc, message


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="Git commit or ref to compare against the current worktree")
    args = parser.parse_args()
    try:
        skills = changed_skills(ROOT, args.base)
        issues = [(doc.relative_to(ROOT), msg) for skill in skills for doc, msg in check_skill(skill)]
    except (OSError, UnicodeError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Bilingual skill check failed: {exc}\n")
    for doc, issue in issues:
        print(f"[FAIL] {doc}: {issue}")
    if issues:
        print("See CONTRIBUTING.md for the bilingual skill standard.")
        return 1
    print(f"[OK] Bilingual structure checked for {len(skills)} changed skill(s); unchanged skills skipped.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
