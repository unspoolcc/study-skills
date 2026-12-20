#!/usr/bin/env python3
"""Run the skill tests with headless Claude Code (claude -p) against the installed unspool plugin.

Usage: python3 tests/run.py [e2e|slash|trigger|all] [--jobs 6] [--only id1,id2]
Needs Claude Code signed in and the plugin installed (see the README). Writes tests/results/<id>.md and
tests/results/summary.json. Each prompt runs in a scratch copy of the fixtures, never on real content.
"""
import concurrent.futures as cf
import json
import re
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "results"


def run(case, kind):
    work = pathlib.Path(tempfile.mkdtemp(prefix="skilltest-"))
    shutil.copytree(ROOT / "fixtures", work / "fixtures")
    (work / "out").mkdir()
    cmd = ["claude", "-p", case["prompt"], "--output-format", "stream-json", "--verbose",
           "--permission-mode", "acceptEdits", "--allowedTools", "Read,Write,Glob,Grep,Bash(python3:*),Skill",
           "--max-turns", "12" if kind in ("e2e", "slash") else "4"]
    try:
        p = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=600)
        lines = p.stdout.splitlines()
    except subprocess.TimeoutExpired:
        lines = []
    skills, final = [], ""
    for ln in lines:
        try:
            ev = json.loads(ln)
        except ValueError:
            continue
        if ev.get("type") == "assistant":
            for c in ev["message"].get("content", []):
                if c.get("type") == "tool_use" and c.get("name") == "Skill":
                    skills.append(c["input"].get("skill", "").split(":")[-1])
        if ev.get("type") == "result":
            final = ev.get("result", "") or ""
    files = {str(f.relative_to(work)): f.read_text(errors="ignore") for f in (work / "out").rglob("*") if f.is_file()}
    shutil.rmtree(work, ignore_errors=True)
    expect = case.get("expect")
    ok = (expect in skills) if expect else not [k for k in skills if k != "unspool"]
    if case.get("marker"):
        text = final + "".join(files.values())
        ok = ok and re.search(case["marker"], text) is not None
    rec = {"id": case["id"], "kind": kind, "expect": expect, "skills_used": skills, "pass": ok}
    body = f"# {case['id']}  ({'PASS' if ok else 'FAIL'})\n\nPrompt: {case['prompt']}\n\nExpected skill: {expect or 'none'}\n\nSkills used: {skills or 'none'}\n\n## Reply\n\n{final}\n"
    for name, text in files.items():
        body += f"\n## File written: {name}\n\n{text}\n"
    (OUT / f"{case['id']}.md").write_text(body)
    return rec


def main(argv):
    which = argv[1] if len(argv) > 1 else "all"
    jobs = int(argv[argv.index("--jobs") + 1]) if "--jobs" in argv else 6
    cases = json.loads((HERE / "cases.json").read_text())
    todo = []
    if which in ("e2e", "all"):
        todo += [(c, "e2e") for c in cases["e2e"]]
    if which in ("slash", "all"):
        todo += [(c, "slash") for c in cases.get("slash", [])]
    if which in ("trigger", "all"):
        todo += [(c, "trigger") for c in cases["should_trigger"] + cases["should_not_trigger"]]
    if "--only" in argv:
        keep = set(argv[argv.index("--only") + 1].split(","))
        todo = [t for t in todo if t[0]["id"] in keep]
    OUT.mkdir(exist_ok=True)
    with cf.ThreadPoolExecutor(jobs) as ex:
        recs = list(ex.map(lambda t: run(*t), todo))
    old = json.loads((OUT / "summary.json").read_text()) if (OUT / "summary.json").exists() else []
    merged = {r["id"]: r for r in old}
    merged.update({r["id"]: r for r in recs})
    (OUT / "summary.json").write_text(json.dumps(sorted(merged.values(), key=lambda r: r["id"]), indent=2) + "\n")
    for r in recs:
        print(f"{'PASS' if r['pass'] else 'FAIL'}  {r['kind']:8} {r['id']:18} expect={r['expect'] or '-':14} used={r['skills_used']}")
    print(f"{sum(r['pass'] for r in recs)}/{len(recs)} passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
