#!/usr/bin/env python3
"""Estimate how long each reel script runs when spoken.

Usage: python3 timing.py reels.md [--wps 2.6]

Counts the words inside double quotes on HOOK / BEAT / PAYOFF / NEXT lines of each "## Reel" block
and divides by a speaking pace (default 2.6 words a second, a typical text-to-speech pace).
Standard library only: no API keys, no network.
"""
import re
import sys

SPOKEN = re.compile(r'^\s*(HOOK|BEAT\s*\d+|PAYOFF|NEXT)\b[^"“]*["“](.+?)["”]\s*$')


def reels(text):
    blocks, cur = [], None
    for line in text.splitlines():
        if line.startswith("## Reel"):
            cur = {"title": line[3:].strip(), "words": 0, "beats": 0}
            blocks.append(cur)
        elif cur is not None:
            m = SPOKEN.match(line)
            if m:
                cur["words"] += len(re.findall(r"[\w'’+-]+", m.group(2)))
                cur["beats"] += 1
    return blocks


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    wps = 2.6
    if "--wps" in argv:
        wps = float(argv[argv.index("--wps") + 1])
    found = reels(open(argv[1], encoding="utf-8").read())
    if not found:
        print("No '## Reel' blocks found.")
        return 1
    bad = 0
    for r in found:
        secs = r["words"] / wps
        flag = "ok" if 30 <= secs <= 50 else ("short" if secs < 30 else "long")
        bad += flag != "ok"
        print(f"{r['title'][:48]:48} {r['words']:4d} words  ~{secs:4.0f} s  {r['beats']} lines  {flag}")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
