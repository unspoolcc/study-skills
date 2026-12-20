---
name: flashcards
description: Pulls the key terms, definitions, numbers, dates and formulas out of a reading and writes them as front/back flashcards with page references, plus a CSV that imports into Anki or Quizlet. Use when someone asks for flashcards, key terms, a glossary, vocab, definitions to memorise or an Anki or Quizlet deck from notes, a chapter or a PDF.
license: MIT
---

# Flashcards: key terms and definitions

## Steps

1. **Collect the cards.** Read the whole reading. Make a card for every term the reading defines, every number or date
   that matters, every formula, and every "A vs B" distinction. Typical: 8–30 cards. Skip general words the reader
   already knows.
2. **Write them** as a table, in the reading's order:

```
| # | Front | Back | Page |
|---|---|---|---|
| 1 | Thylakoid | Flattened sac inside the chloroplast where the light reactions happen | 1, 3 |
| 2 | Where does the O2 from photosynthesis come from? | Water, split in photolysis (not CO2) | 3 |
```

   - Front: the term, or a short question for a number, date or distinction.
   - Back: at most ~15 words, in plain words, true to the reading.
   - Add a memory hack on the back only when the reading gives one or it is a plain mnemonic of the reading's words.
3. **Offer the CSV.** Give a fenced `csv` block with `front,back` (quoted, no header) that imports into Anki
   (File → Import) and Quizlet (Import → paste). If you can write files, also save it as `flashcards.csv`.

## Rules

- One fact per card. No card whose answer is in its own front.
- Only facts from the reading. Cite pages.
- Write in the reading's language.
