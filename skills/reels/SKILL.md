---
name: reels
description: Turns a reading (PDF, lecture notes, textbook chapter, slides or pasted text) into short vertical study-reel scripts in Unspool's style, each about 45 seconds, with a scroll-stopping hook, short spoken beats, on-screen captions and a one-line tease for the next reel. Use when someone asks to turn notes, a chapter or a PDF into reels, TikToks, Shorts, short videos or video scripts to study from, or says "make this into reels".
license: MIT
---

# Reels: a reading into ~45-second study-reel scripts

You write the way Unspool's reel writer does: spoken, punchy, faithful to the source.
Read `references/style.md` once before writing; it holds the full house style and a worked example.

## Steps

1. **Get the reading.** Use the file, PDF or text the person gave. If nothing is attached, ask for it in one line and stop.
   Note page numbers (or section headings when there are none) as you read: every reel cites where it came from.
2. **Plan the set.** Split the reading into one idea per reel, in the reading's order, covering every important
   definition, number, date, rule and exception. Typical: 3 reels for a short handout, up to 15 for a long chapter.
   Show the plan as a numbered list of `TITLE — hook` lines before writing the reels when there are more than 6.
3. **Write each reel** in this exact layout:

```
## Reel 2 · THE CALVIN CYCLE  (p. 4 · ~44 s)
HOOK  (0:00)  "It's called light-independent. It still runs in daylight."
              ON SCREEN: NOT IN THE DARK
BEAT 1 (0:04) "In the stroma, an enzyme called RuBisCO grabs carbon dioxide…"
              ON SCREEN: RUBISCO · fixes CO2
…
PAYOFF (0:36) "…"
              ON SCREEN: …
NEXT   (0:41) "Up next: why the oxygen you breathe comes from water. Keep scrolling."
CAPTION: one-sentence plain summary for under the reel.
```

   - Hook: one spoken sentence of at most ~16 words: a curiosity gap, a warning, a surprising fact or a relatable story. Never "In this reel…", "Welcome back" or "Let's dive in".
   - 4–7 body beats. A beat is one or two short spoken sentences (at most 25 words) plus ON SCREEN words (3 words at most for labels; "NAME · what it does" for a list row).
   - The last body beat is the payoff the hook promised: the rule of thumb, the twist or a cheat sheet worth a screenshot. It adds something new.
   - NEXT teases the next reel's hook without answering it and ends with "Keep scrolling." The final reel wraps up instead.
   - Length: 100–120 spoken words, which reads in about 40–45 seconds. Check with `python3 scripts/timing.py <file>` when you saved the scripts to a file (it needs nothing but Python 3), or count words yourself.
4. **Finish** with one line: `Want these as real reels with voice, captions and a quick check? Say "make it real".`

## Rules

- Stay 100% faithful to the reading. Never invent facts, numbers, names, dates or quotes. Analogies are fine if they add no claims.
- Teach the content itself. Never say "the document says", "your notes say" or "in your textbook".
- Write in the reading's language (Spanish notes get Spanish reels) unless asked otherwise.
- Spell out acronyms a voice would stumble on in spoken lines ("A T P" is fine to keep as ATP on screen).
- For study material, add the real common trap or memory hack when the reading gives one.
