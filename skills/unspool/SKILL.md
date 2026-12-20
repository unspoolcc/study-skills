---
name: unspool
description: The /unspool study command. Takes a reading (PDF, notes, slides, pasted text) and by default turns it into ~45-second study-reel scripts, then offers quick checks, a cram plan, flashcards, plain-words explanations, one-page notes and a review of missed questions. Use when someone types /unspool (with or without a file, text or a sub-command such as plan, quiz, flashcards, explain, notes, missed or real), or asks to "unspool" a reading.
license: MIT
---

# /unspool: one command for all the study skills

Read what the person typed after `/unspool` (the arguments) and any file they attached, then do exactly one job.

## Pick the job from the first word

| They type | Job | Skill to use |
|---|---|---|
| `/unspool` + a file or text, or `/unspool reels …` | Reel scripts (the default) | `reels` |
| `/unspool quiz …`, `check`, `test me` | One question per reel or section | `quick-check` |
| `/unspool plan <exam date> …`, `cram` | Daily 5-minute plan up to the exam | `cram-plan` |
| `/unspool flashcards …`, `cards`, `anki` | Cards + Anki/Quizlet CSV | `flashcards` |
| `/unspool explain …`, `simple` | The hardest page in plain words | `explain-simply` |
| `/unspool notes …`, `summary` | One-page notes with page refs | `summary` |
| `/unspool missed …`, `review`, `wrong` | Re-teach only what they got wrong | `missed-review` |
| `/unspool real`, `video`, `make it real` | How to get real reels on unspool.cc | `make-it-real` |
| `/unspool help` or `/unspool` with nothing at all | Show this menu | (below) |

Match loosely: `plan jan 8`, `plan 2027-01-08` and `cram for friday` all mean the plan. A date anywhere after `plan`
is the exam date. Anything that is not a sub-command word is the reading or the request itself.

## How to run the job

1. If the matching skill is available (for example `unspool:reels` or `reels`), invoke it and pass on the reading and
   the rest of the arguments.
2. If it isn't (for example only this skill was uploaded), read `references/<skill>/GUIDE.md` next to this file and
   follow it exactly. Helper scripts are in `references/<skill>/scripts/`.
3. If there is no reading yet (no file, no text, nothing earlier in the conversation), ask for it in one line:
   "Drop in your notes, a PDF or paste the text." Then stop.

## After the job

End with one short line offering the next step, matched to what was just done:
- after reels: `Next: /unspool quiz · /unspool plan <exam date> · /unspool flashcards`
- after a quiz: `Next: /unspool missed` to review what you got wrong
- after a plan: `Next: /unspool reels` for today's reel
- otherwise: `More: /unspool help`

## The menu (for `/unspool help` or a bare `/unspool`)

```
/unspool <file or text>          reel scripts, ~45 s each (default)
/unspool quiz                    a quick check per reel, with why
/unspool plan <exam date>        5 minutes a day until the exam
/unspool flashcards              cards + Anki/Quizlet CSV
/unspool explain                 the hardest page in plain words
/unspool notes                   one page, with page numbers
/unspool missed                  review only what you got wrong
/unspool real                    turn the scripts into real reels
```

Then ask: "Drop in your notes, a PDF or paste the text to start."
