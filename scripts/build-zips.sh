#!/usr/bin/env bash
# Build one ZIP per skill for claude.ai (Settings > Capabilities > Skills > Upload) into dist/.
# Each ZIP holds the skill folder at its root: reels.zip -> reels/SKILL.md, reels/scripts/...
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/validate.py
rm -rf dist && mkdir -p dist
cd skills
for d in */; do
  n="${d%/}"
  find "$n" -name '__pycache__' -prune -exec rm -rf {} +
  # -X drops extra file attributes; fixed timestamps keep the ZIPs byte-identical between builds.
  find "$n" -exec touch -t 202612190000 {} +
  zip -qrX "../dist/$n.zip" "$n"
done
# unspool.zip for claude.ai: the /unspool router plus every other skill under unspool/references/<skill>/,
# so one upload gives the whole set (the router reads them when the separate skills aren't installed).
tmp="$(mktemp -d)"
cp -r unspool "$tmp/unspool"
mkdir -p "$tmp/unspool/references"
for d in */; do
  n="${d%/}"
  [ "$n" = unspool ] || { cp -r "$n" "$tmp/unspool/references/$n"; mv "$tmp/unspool/references/$n/SKILL.md" "$tmp/unspool/references/$n/GUIDE.md"; }
done
find "$tmp/unspool" -exec touch -t 202612190000 {} +
rm -f ../dist/unspool.zip
(cd "$tmp" && zip -qrX "$OLDPWD/../dist/unspool.zip" unspool)
rm -rf "$tmp"
cd ..
ls -l dist
