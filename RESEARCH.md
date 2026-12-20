# Research notes (checked 2026-12-19)

What the build is based on, with sources. Pages showed no exact publish dates unless noted; "checked" is the date read.
Two hosts were blocked from the research environment (agentskills.io, plugkit.co); the spec was read from its GitHub
source instead.

## 1. Skill format

- **Required fields** (open spec [3]): `name` and `description`. Optional: `license`, `compatibility` (≤500 chars),
  `metadata` (string map), `allowed-tools` (experimental).
- **`name`**: 1–64 chars, `a-z`, `0-9`, `-`; no leading/trailing or double hyphen; must match the folder name [3].
  Anthropic adds: no XML tags, and `anthropic` / `claude` are reserved words [4].
- **`description`**: 1–1024 chars [3].
- **Layout**: `SKILL.md` plus optional `scripts/`, `references/`, `assets/`; keep `SKILL.md` under 500 lines and
  references one level deep [3][4].
- **Sources disagree:** Claude Code says every field is optional and supports many extra fields (`when_to_use`,
  `disable-model-invocation`, `paths`, `context: fork`, `model`…) [1], but claude.ai uploads and the API only accept
  the six spec fields and treat others as a hard error [11]. **Decision:** only `name`, `description`, `license`, so
  one folder works everywhere.

## 2. Writing descriptions that trigger

- Say what it does **and** when to use it; third person ("Processes Excel files…") [4].
- Claude tends to under-trigger, so descriptions should be "a little bit pushy" [6]; put the key use case first [1].
- Applied here: each description opens with what it produces, then "Use when someone asks…" with the real phrases
  students use ("quiz me", "Anki deck", "I don't get this part"). `scripts/validate.py` enforces "Use when".
- Result: 16/16 should-trigger and 8/8 should-not-trigger prompts behaved correctly (tests/RESULTS.md).

## 3. Installing

| Where | How | Source |
|---|---|---|
| Claude Code plugin | `/plugin marketplace add owner/repo` then `/plugin install name@marketplace`; one-step `/plugin install name --marketplace owner/repo` on newer versions | [2][7][8], and `claude plugin validate` advice |
| Marketplace file | Must be `.claude-plugin/marketplace.json` at the repo root for `owner/repo`; plugin `source` may be a subfolder like `./study-skills` (must start with `./`, no `..`) | [2][8] |
| Plugin without `plugin.json` | `strict: false` + a `skills` array in the marketplace entry, as anthropics/skills does | [5][8] |
| Personal / project skills | `~/.claude/skills/<name>/SKILL.md`, `.claude/skills/<name>/SKILL.md` | [1] |
| claude.ai / Claude app | Turn on Code execution (Settings → Capabilities), then upload a ZIP whose root is the skill folder: Customize → Skills → Upload a skill, or in the newer layout Plugins → Add → Upload plugin | [10][11] |
| Community CLI | `npx skills add owner/repo` (vercel-labs/skills); **not tested here** | [9] |

- **Paste a link and say "install this skill":** no official doc describes this. In practice Claude Code clones the repo
  and copies the folder into `~/.claude/skills`. Tested here: it worked (tests/RESULTS.md).
- **Plans:** the support page lists Free, Pro, Max, Ultra, Team and Enterprise for custom skills [10]; the anthropics/skills
  README says "paid plans" [5]. **Sources disagree**; the README avoids naming plans.
- **Mobile app:** could not verify that uploaded skills run in the iOS/Android app. The README says "Claude app" only for
  the desktop app and claude.ai.

## 4. What popular skill repos do well (stars as shown 2026-12-19)

- **anthropics/skills (~210k):** two-line install at the top, categorised skill list, a clear disclaimer [5].
- **obra/superpowers (~341k):** one install command per tool, skills grouped by job, a "When something goes wrong"
  section; no demo GIF [14].
- **ComposioHQ/awesome-claude-skills (~82k):** one line per skill; note its install path `~/.config/claude-code/skills/`
  disagrees with the official `~/.claude/skills` [14].
- **jakeschincariol/youtube-agent-skill:** MIT, 11 skills, a viral creator bundle; star count unverified (sources say
  95, 2.4k and 9.4k) [14].
- Applied: install in the first screen, a demo GIF, a one-table skill list with "try saying", short lowercase names.

## 5. Licence

- anthropics/skills ships per-skill Apache-2.0 `LICENSE.txt` files; its README now says the document skills are also
  Apache 2.0 [5]. No rule requires a licence for your own skills. **MIT** is used here because nothing is copied from
  Anthropic's skills; if any of their code is added later, keep its Apache-2.0 licence and notice for those files.

## 6. The /unspool command (checked 2026-12-19)

- Plugin skills run as `/plugin-name:skill-name`; "The bare `/fancy` also invokes the skill unless another command
  already uses that name" (code.claude.com/docs/en/skills, "How a skill gets its command name") [1].
- So the plugin is named `unspool` and has a skill named `unspool`: users type **`/unspool`**; the guaranteed full
  form is **`/unspool:unspool`**. Tested both after installing from GitHub (tests/RESULTS.md).
- A plugin skill and a personal/project skill with the same name both load, "because plugin skills are namespaced";
  the docs give no order for who gets the bare name when two share it [1].
- "Custom commands have been merged into skills" and plugin `commands/` is "Prefer `skills/` for new plugins" [1][15],
  so `/unspool` is a skill, not a `commands/` file.
- Arguments: Claude Code appends `ARGUMENTS: <your input>` when the skill has no `$ARGUMENTS` placeholder [1]; the
  router reads them as its sub-command. `argument-hint` would show a hint in autocomplete, but claude.ai uploads reject
  any field outside the six spec fields with a hard error (the docs name `argument-hint` as the example) [1], so it is
  not used.
- claude.ai / Claude app chat: no page documents typing a `/skill` command there; skills are used when relevant or when
  asked in words [10]. The README tells claude.ai users to say "unspool this".

## Sources

1. https://code.claude.com/docs/en/skills — Claude Code, Skills
2. https://code.claude.com/docs/en/plugin-marketplaces — Create a marketplace
3. https://raw.githubusercontent.com/agentskills/agentskills/main/docs/specification.mdx — Agent Skills specification
4. https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices — Skill authoring best practices
5. https://github.com/anthropics/skills — README, `.claude-plugin/marketplace.json`, template, per-skill LICENSE.txt
6. https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md — skill-creator
7. https://code.claude.com/docs/en/plugins/install.md — Install and manage plugins
8. https://code.claude.com/docs/en/plugins/marketplace-reference.md — Marketplace reference
9. https://github.com/vercel-labs/skills — `npx skills` CLI
10. https://support.claude.com/en/articles/12512180-using-skills-in-claude — "Updated this week"
11. https://support.claude.com/en/articles/12512198-creating-custom-skills — "Updated this week"
12. https://www.plugkit.co/blog/connect-claude-to-instagram/ — search snippet only
13. https://developers.facebook.com/docs/instagram-platform/private-replies/ — search snippet only
14. https://github.com/obra/superpowers, https://github.com/ComposioHQ/awesome-claude-skills, https://skillsmp.com/creators/jakeschincariol/youtube-agent-skill
15. https://code.claude.com/docs/en/plugins-reference — Plugins reference (component layout)
16. https://www.anthropic.com/legal/consumer-terms — Consumer Terms (18+), effective Oct 8 2025
17. https://claude.com/changelog/claude-marketplace — Claude Marketplace GA, Sep 23 2026
18. https://claude.com/connectors/quizlet — Quizlet connector listing
19. https://claude.com/connectors/coursera — Coursera connector listing
20. https://claude.com/docs/connectors/building/review-criteria.md — review criteria (titles + hints on every tool)
21. https://claude.com/docs/connectors/building/authentication.md — connector authentication
22. https://supabase.com/docs/guides/auth/oauth-server/getting-started (and …/mcp-authentication), read via Supabase's docs search
23. https://claude.com/docs/directory/publish.md — who can submit; "no partner program"; review time
24. https://support.claude.com/en/articles/13145338-anthropic-software-directory-terms — Directory Terms (updated Mar 16 2026)
25. https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy — Directory Policy (updated Oct 27 2026)
26. Search results on selling skills: ryandoser.com/sell-claude-skills, dev.to (manja316; joeytbuilds), bigideasdb.com/how-to-sell-claude-skills, ghacks.net (2026-09-27)
27. https://www.anthropic.com/legal/trademark-guidelines — Trademark Guidelines (effective Aug 1 2024)
