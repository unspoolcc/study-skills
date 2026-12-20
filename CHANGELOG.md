# Changelog

The plugin's version is in `.claude-plugin/marketplace.json` (plugin `version` and `metadata.version`, kept equal).
Every change to `skills/` bumps it (CI checks this) and gets an entry here. Versions follow semver.

## 1.1.1 (2026-12-20)

- `make-it-real`: follows Unspool's connector as built (`send_to_unspool` saves the reading; the reels are made when the
  person opens the link on unspool.cc). Still only when the connector is already connected; never mentions it otherwise.

## 1.1.0 (2026-12-20)

- **`/unspool` command:** a router skill. `/unspool <file or text>` writes reel scripts; `quiz`, `plan <exam date>`,
  `flashcards`, `explain`, `notes`, `missed`, `real` and `help` pick the matching skill. The full form
  `/unspool:unspool` works if another command already uses `/unspool`.
- The plugin is now named **`unspool`** (was `unspool-study`): skills are `/unspool:reels`, `/unspool:quick-check` and so on.
- `dist/unspool.zip`: one upload for claude.ai with every skill inside.
- `make-it-real` uses Unspool's own connector only when it's already connected in the conversation.
- `cram-plan`'s helper spreads units evenly up to the exam instead of front-loading them.

## 1.0.0 (2026-12-19)

- Eight skills: `reels`, `quick-check`, `cram-plan`, `explain-simply`, `flashcards`, `missed-review`, `summary`,
  `make-it-real`. No API keys. MIT.
