#!/usr/bin/env python3
"""Check every skill folder against the Agent Skills rules. Standard library only.

- SKILL.md exists and starts with YAML frontmatter
- name: lowercase letters, digits and hyphens, at most 64 chars, matches the folder, no "anthropic"/"claude"
- description: present, at most 1024 chars, no angle brackets, says when to use it ("Use when")
- body under 500 lines; every script or reference mentioned in the body exists
- no secrets or API keys in any file
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "skills"
SECRET = re.compile(r"(sk-ant-|sk_live_|sk_test_|AKIA[0-9A-Z]{12}|BEGIN (RSA|OPENSSH) PRIVATE KEY|ANTHROPIC_API_KEY\s*=)")


def frontmatter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.index("\n---", 4)
    fm = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, text[end + 4:]


def check(folder):
    errs = []
    f = folder / "SKILL.md"
    if not f.exists():
        return ["missing SKILL.md"]
    fm, body = frontmatter(f.read_text(encoding="utf-8"))
    if fm is None:
        return ["no YAML frontmatter"]
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errs.append(f"bad name {name!r}")
    if name != folder.name:
        errs.append(f"name {name!r} != folder {folder.name!r}")
    if "anthropic" in name or "claude" in name:
        errs.append("name uses a reserved word")
    if not desc or len(desc) > 1024:
        errs.append(f"description length {len(desc)}")
    if "<" in desc or ">" in desc:
        errs.append("description has angle brackets")
    if "Use when" not in desc:
        errs.append("description does not say when to use it")
    if body.count("\n") > 500:
        errs.append("SKILL.md body over 500 lines")
    for ref in re.findall(r"`((?:scripts|references)/[\w./-]+)", body):
        if not (folder / ref).exists():
            errs.append(f"mentions missing file {ref}")
    for p in folder.rglob("*"):
        if p.is_file() and SECRET.search(p.read_text(encoding="utf-8", errors="ignore")):
            errs.append(f"possible secret in {p.name}")
    return errs


def main():
    folders = sorted(p for p in ROOT.iterdir() if p.is_dir())
    bad = 0
    for folder in folders:
        errs = check(folder)
        bad += bool(errs)
        print(f"{'FAIL' if errs else 'ok  '} {folder.name:16} {'; '.join(errs)}")
    print(f"{len(folders) - bad}/{len(folders)} skills valid")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
