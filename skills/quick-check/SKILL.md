---
name: quick-check
description: Writes one multiple-choice quick-check question per study reel or per section of a reading, with three believable options, the answer, and one line on why it is right and why the tempting wrong option is wrong. Use when someone asks to quiz them, test them, make practice questions, a quick check or a self-test on notes, a chapter, a PDF or reel scripts.
license: MIT
---

# Quick check: one question per reel, plus why

## Steps

1. **Find the units.** If the conversation already has reel scripts (from the `reels` skill), write one question per reel,
   in order. Otherwise split the reading into its sections (one idea each) and write one question per section.
   If there is no reading at all, ask for it in one line and stop.
2. **Write each question** in this layout:

```
### Q2 · THE CALVIN CYCLE  (p. 4)
At midday a leaf runs the Calvin cycle. Where in the chloroplast is it happening?
A) Thylakoid membrane
B) Stroma
C) Granum lumen
Answer: B
Why: *Stroma.* The Calvin cycle runs in the fluid around the thylakoids. The trap is A: that's where the light reactions happen.
```

3. **Do not reveal answers early** when the person wants to be tested: if they say "test me" or "quiz me", ask one
   question at a time, wait for their letter, then give the answer and the Why line. Keep a running score
   (`2 / 3 so far`). At the end, list the ones they missed so the `missed-review` skill can use them.

## Rules for a good question

- The question is one short line (about 14 words) that applies the idea to a new case or asks for a specific detail
  (a number, a rule, a step). Someone who skipped the reading should not get it from common sense.
- 3 options (4 at most), each the answer only, at most 8 words, the same form and about the same length.
- Every wrong option is a mistake a real student makes: the term that sounds right, the step in the wrong order,
  the number from the wrong case. No joke options.
- The right option is not the longest one and does not repeat the question's words.
- Never ask about the source ("What does the textbook call…"); ask about the idea.
- Vary the position of the right answer across questions.
- The Why line starts with the right option in *asterisks*, then one sentence why, then names the trap.
- Only facts from the reading. Cite the page.
