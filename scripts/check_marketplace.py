#!/usr/bin/env python3
"""CI check for the plugin marketplace. Standard library only.

- .claude-plugin/marketplace.json parses, and every plugin's skills[] path is a folder with a SKILL.md
- every folder in skills/ is listed (nothing shipped by accident, nothing forgotten)
- plugin version and metadata.version match and look like semver
- dist/<skill>.zip and dist/unspool.zip hold exactly the files in skills/ (rebuild with scripts/build-zips.sh)
- with --base <git ref>: if anything under skills/ changed since that ref, the plugin version must have changed too
"""
import json
import pathlib
import re
import subprocess
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []


def fail(msg):
    errors.append(msg)


def check_manifest():
    m = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    for key in ("name", "owner", "plugins"):
        if key not in m:
            fail(f"marketplace.json: missing {key}")
    listed = set()
    for p in m.get("plugins", []):
        base = (ROOT / p.get("source", "./")).resolve()
        for s in p.get("skills", []):
            folder = (base / s).resolve()
            if not (folder / "SKILL.md").is_file():
                fail(f"plugin {p.get('name')}: {s} has no SKILL.md")
            listed.add(folder.name)
        v = p.get("version", "")
        if not re.fullmatch(r"\d+\.\d+\.\d+", v):
            fail(f"plugin {p.get('name')}: version {v!r} is not x.y.z")
        if v != m.get("metadata", {}).get("version"):
            fail(f"plugin version {v} != metadata.version {m.get('metadata', {}).get('version')}")
    on_disk = {d.name for d in (ROOT / "skills").iterdir() if d.is_dir()}
    for missing in sorted(on_disk - listed):
        fail(f"skills/{missing} is not listed in marketplace.json")
    return m


def files_under(folder):
    return {str(p.relative_to(folder.parent)): p.read_bytes() for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts}


def check_zips():
    skills = ROOT / "skills"
    # dist/unspool.zip is the combined ZIP (checked below), not the router folder alone.
    for folder in sorted(d for d in skills.iterdir() if d.is_dir() and d.name != "unspool"):
        z = ROOT / "dist" / f"{folder.name}.zip"
        if not z.is_file():
            fail(f"dist/{folder.name}.zip missing")
            continue
        with zipfile.ZipFile(z) as zf:
            inside = {n: zf.read(n) for n in zf.namelist() if not n.endswith("/")}
        if inside != files_under(folder):
            fail(f"dist/{folder.name}.zip is out of date (run scripts/build-zips.sh)")
    # unspool.zip: the router plus every other skill under references/<skill>/ with SKILL.md renamed GUIDE.md
    z = ROOT / "dist" / "unspool.zip"
    if z.is_file():
        want = files_under(skills / "unspool")
        for folder in (d for d in skills.iterdir() if d.is_dir() and d.name != "unspool"):
            for rel, data in files_under(folder).items():
                rel = rel.split("/", 1)[1]
                rel = "GUIDE.md" if rel == "SKILL.md" else rel
                want[f"unspool/references/{folder.name}/{rel}"] = data
        with zipfile.ZipFile(z) as zf:
            inside = {n: zf.read(n) for n in zf.namelist() if not n.endswith("/")}
        if inside != want:
            fail("dist/unspool.zip is out of date (run scripts/build-zips.sh)")


def check_bump(base, manifest):
    changed = subprocess.run(["git", "diff", "--name-only", base, "--", "skills"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    if not changed:
        return
    old = subprocess.run(["git", "show", f"{base}:.claude-plugin/marketplace.json"], cwd=ROOT, capture_output=True, text=True)
    if old.returncode != 0:
        return
    before = {p["name"]: p.get("version") for p in json.loads(old.stdout).get("plugins", [])}
    for p in manifest.get("plugins", []):
        if before.get(p["name"]) == p.get("version"):
            fail(f"skills/ changed but plugin {p['name']} is still version {p.get('version')}: bump it and add a CHANGELOG entry")


def main(argv):
    manifest = check_manifest()
    check_zips()
    if "--base" in argv:
        check_bump(argv[argv.index("--base") + 1], manifest)
    for e in errors:
        print(f"FAIL {e}")
    print("marketplace ok" if not errors else f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
