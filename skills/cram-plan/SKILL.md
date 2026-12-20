---
name: cram-plan
description: Splits a reading or a set of study reels into short daily study sessions of about 5 minutes, from today up to the exam date, with a review day built in before the exam. Use when someone gives an exam, test or deadline date and asks for a study plan, revision timetable, cram schedule or "what should I study each day".
license: MIT
---

# Cram plan: daily 5-minute sessions up to the exam

## Steps

1. **Get the two inputs.**
   - The material: a reading, its table of contents, or the reels already written in this conversation.
   - The exam date. If it is missing, ask once: "When is the exam?" Also use today's date from the conversation or the
     system; if you do not know today's date, ask for it.
2. **Make the units.** One unit = one idea that takes about 5 minutes: one ~45-second reel watched twice plus its quick
   check, or about one page of dense notes. List them in the reading's order with page references.
3. **Lay out the days.** Run the helper for exact dates (standard library Python only, no keys, no network):

   `python3 scripts/plan.py --today 2026-12-19 --exam 2027-01-08 --units 9`

   It prints each date with which unit numbers to study, keeps the day before the exam for mixed review, and spreads
   earlier units back in as quick reviews (day 1, then about 3 and 7 days later: spaced repetition).
   If Python is not available, do the same by hand.
4. **Write the plan** as a table:

```
| Day | Date | New (≈5 min) | Quick review (≈2 min) |
|---|---|---|---|
| 1 | Sat 19 Dec | Reel 1 · THE BIG PICTURE (p. 1) | — |
| 2 | Sun 20 Dec | Reel 2 · PIGMENTS (p. 2) | Reel 1 |
…
| 20 | Thu 7 Jan | — | Mixed review: everything you missed |
| 21 | Fri 8 Jan | EXAM | 2-minute skim of the summary |
```

5. End with one line on how to use it: watch the day's reel, take its quick check, and note what you got wrong for
   the `missed-review` skill.

## Rules

- Never more than about 5 minutes of new material a day unless there are fewer days than units: then say so plainly
  and put 2–3 units on a day rather than dropping any.
- If the exam is today or already past, say so and offer a one-sitting review order instead.
- Do not promise grades or results.
