# Test results (2026-12-20)

All runs used headless Claude Code (`claude -p`, version 2.1.353) with the plugin installed fresh in a throwaway config
folder, on the made-up readings in `fixtures/` only. Re-run: `python3 tests/run.py all`. Raw replies and files written
are in `results/<id>.md`; `results/summary.json` has the pass/fail record.

## Summary

| Check | Result |
|---|---|
| `scripts/validate.py` (frontmatter, names, description length, "Use when", referenced files exist, no secrets) | 9/9 skills valid |
| `claude plugin validate .` | passed |
| `/unspool` and every sub-command | 10/10: default → reels, quiz, plan 2027-01-04, flashcards, explain, notes, missed, real, help (menu, no other skill), and the full form `/unspool:unspool flashcards` |
| End to end, one natural prompt per skill on a fixture | 8/8 used the right skill and produced the right output |
| Should trigger (casual student prompts, skill not named) | 8/8 picked the right skill (the `/unspool` router never took them over) |
| Should not trigger (capitals, code, an email summary, a recipe, a caption, git, time zones, translation) | 8/8 used no skill |
| Install with `/plugin install unspool --marketplace <repo>` from GitHub, fresh config | passed; skills listed as `unspool:*` (tested from an identical copy of these files before this repo was public) |
| "install this skill: <GitHub link>" pasted into Claude Code | passed: Claude copied the skill to `~/.claude/skills/` |
| `make-it-real` with no Unspool connector in the conversation | never mentions a connector; gives the unspool.cc link |
| claude.ai ZIP upload | **not tested**; `dist/unspool.zip` has the skill folder at the ZIP root and the other skills as `references/<skill>/GUIDE.md`. Slash commands in claude.ai chat are not documented, so there you say "unspool this" |
| Phone apps | **not tested** |

## /unspool details

| Typed | Skill used | Checked in the output |
|---|---|---|
| `/unspool fixtures/bio-photosynthesis.md` | reels | HOOK/BEAT script, then `Next: /unspool quiz · /unspool plan <exam date> · /unspool flashcards` |
| `/unspool quiz fixtures/history-printing-press.md` | quick-check | Answer + Why lines, then `Next: /unspool missed` |
| `/unspool plan 2027-01-04 fixtures/econ-supply-demand.md` | cram-plan | Day table to EXAM on Mon 4 Jan 2027 |
| `/unspool flashcards fixtures/history-printing-press.md` | flashcards | Front/Back table + CSV |
| `/unspool explain fixtures/bio-photosynthesis.md` | explain-simply | "If you remember nothing else" recap |
| `/unspool notes fixtures/bio-photosynthesis.md` | summary | `(p. N)` on every bullet |
| `/unspool missed …` (two wrong answers described) | missed-review | Re-taught only the price ceiling and the substitutes miss |
| `/unspool real` | make-it-real | The `utm_source=claude-skill` link |
| `/unspool help` | none (router menu) | The 8-line menu, then "drop in your notes" |
| `/unspool:unspool flashcards fixtures/econ-supply-demand.md` | flashcards | Front/Back table |

Bare `/unspool` works because no other command in the test setup is named `unspool`; the docs say the short name
works "unless another command already uses that name", and `/unspool:unspool` always works.

## End-to-end details

| Test | Skill used | What came out |
|---|---|---|
| reels-bio | reels | 5 reels for the 6-page chapter, saved to a file; Claude ran `timing.py`, found reel 4 at 137 words (~53 s), trimmed it and re-checked: all 38–46 s. Page refs, hook, beats, payoff, "Keep scrolling" outro, make-it-real line. |
| quick-check-hist | quick-check | One question per section with 3 options, answer, and a Why line naming the trap. |
| cram-plan-econ | cram-plan | 8 units, 17 days, one new unit at most a day, spaced reviews, mixed review on the eve, exam day. Used `plan.py`. |
| explain-bio | explain-simply | Picked page 3 (light reactions) and said why; analogy, numbered steps, trap, 3-line recap. |
| flashcards-hist | flashcards | Cards with page refs and an Anki/Quizlet CSV. |
| missed-econ | missed-review | Re-taught only the 2 misses (price ceiling above equilibrium; substitutes) and asked fresh questions without revealing answers. |
| summary-bio | summary | One page, page ref on every bullet, "Likely to matter" drawn from the reading's own trap and summary. |
| make-real-hist | make-it-real | Only true claims (30–45 s reels, voiceover, captions, quick check, first reel free), file types, the UTM link, 3 steps. |

## End-to-end details

| Test | Skill used | What came out |
|---|---|---|
| reels-bio | reels | 5 reels for the 6-page chapter, saved to a file; Claude ran `timing.py`, found reel 4 at 137 words (~53 s), trimmed it and re-checked: all 38–46 s. Page refs, hook, beats, payoff, "Keep scrolling" outro, make-it-real line. |
| quick-check-hist | quick-check | One question per section with 3 options, answer, and a Why line naming the trap. |
| cram-plan-econ | cram-plan | 8 units, 17 days, one new unit at most a day, spaced reviews, mixed review on the eve, exam day. Used `plan.py`. |
| explain-bio | explain-simply | Picked page 3 (light reactions) and said why; analogy, numbered steps, trap, 3-line recap. |
| flashcards-hist | flashcards | Cards with page refs and an Anki/Quizlet CSV. |
| missed-econ | missed-review | Re-taught only the 2 misses (price ceiling above equilibrium; substitutes) and asked fresh questions without revealing answers. |
| summary-bio | summary | One page, page ref on every bullet, "Likely to matter" drawn from the reading's own trap and summary. |
| make-real-hist | make-it-real | Only true claims (30–45 s reels, voiceover, captions, quick check, first reel free), file types, the UTM link, 3 steps. |

## Fixed during testing

- `cram-plan/scripts/plan.py` put every unit in the first days and left the last week empty. Now units are spread evenly
  over the days before the exam, empty days get a "redo any quick check you missed" note, and the eve stays mixed review.

## Notes and known limits

- **Paste-a-link install:** works best with a link to a skill folder on the default branch, such as
  `github.com/unspoolcc/study-skills/tree/main/skills/flashcards`.
- In a Claude Code **cloud** session, an install into `~/.claude/skills` lasts only for that session (Claude says so).
- Triggering was tested on one model run per prompt; results can vary between runs and models.
- One reels hook said green is "the one colour" leaves push away; the reading says chlorophyll reflects green. Close,
  but a reminder to skim scripts before filming them.
