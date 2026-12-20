# Contributing

Thanks for helping. Issues and pull requests are welcome.

- **Bugs and ideas:** open an issue with the bug or feature template. For a skill that gave a wrong answer, include the
  prompt you typed and, if you can, a short made-up reading that shows it. Never paste real student work, grades or
  anyone's personal details.
- **Changing a skill:** edit `skills/<name>/SKILL.md`, then:
  1. `python3 scripts/validate.py` (frontmatter and file checks)
  2. `./scripts/build-zips.sh` (rebuilds `dist/`, needs `zip`)
  3. bump the version in `.claude-plugin/marketplace.json` (plugin `version` and `metadata.version`) and add a
     `CHANGELOG.md` entry
  4. optional but best: `python3 tests/run.py all` with Claude Code signed in and the plugin installed from your branch
- **Rules for skills:** use only the six portable frontmatter fields (`name`, `description`, `license`, `compatibility`,
  `metadata`, `allowed-tools`) so they still upload to claude.ai; no API keys or network calls; stay faithful to the
  reading (no invented facts).
- **Names are permanent:** the plugin name `unspool` and the skill names don't change once published.

By contributing you agree your work is released under the MIT licence in `LICENSE`.
