---
name: mentor-voice
description: "The voice part of the mentor family. Builds, calibrates and checks an author's voice profile so that AI-written academic prose (Chinese and English) sounds like that author, a little warmer than a typical methods paper. Builds the profile from three to five texts the author wrote, calibrates it over a few rounds in which the author edits short samples, and checks whether a passage sounds like the author. Use for: 寫得像我, 文風, 語氣, 建立文風, 文風檔, 校準文風, 再改一輪, 這段像不像我, voice profile, calibrate my voice, does this sound like me. Drafting, polishing and translating with the profile is mentor-writing."
license: CC-BY-4.0
metadata:
  version: "26.0.0"
  source: "the voice part of mentor-writing 0.1.1, calibrated on one author over four rounds and a cold-session test"
---

# Mentor voice

Version 26.0.0. A voice profile records how one author writes, as features
a writer can check, and the rules the author's own edits have fixed.
mentor-writing reads it whenever it drafts, polishes or translates. This
skill builds it, calibrates it and checks text against it.

What to measure and the six warmth moves are in `references/voice.md`. A
blank profile is `templates/voice-profile.md`. A finished profile, rules
only, is `examples/voice-profile-example.md`: one author after four
calibration rounds. Read it to see what a finished profile looks like. Do
not use it as anyone's default.

## Where the profile lives

The full profile holds the author's sources, counts, own sentences and
calibration samples. Keep it with the author's private material: a folder
they name or a private skill (for example `mentor-voice-private`), never in
a shared repository. A rules-only copy may be published if the author
agrees: no name, no titles of their papers, no counts, no quotations, no
model authors (see the example).

## Modes

- **Build** (「建立文風」「寫得像我」 with no profile yet). Ask for three to five
  texts the author wrote alone, per language. For each co-authored paper ask
  which language versions the author wrote, and leave out the rest. Measure
  the features in `references/voice.md` and fill
  `templates/voice-profile.md`. List the places where the author's habits
  conflict with mentor-writing's rules for prose as open decisions; do not
  settle them yourself.
- **Calibrate** (right after Build, or 「再改一輪」). Write three or four
  short samples (150–250 words each) on the author's current work, across
  section types and both languages. Put no blank or placeholder in a
  sample. Name at the end the one or two choices you want the author to
  keep or drop. The author edits the samples. Compare each sample with the
  edit, turn every change that recurs into a rule, ask about one-off
  changes only when the reason is unclear, and log the round. Stop when a
  round has about two changes per 100 words (or 100 characters) or fewer,
  or when the author says so. After the stop, test what the rounds did not
  cover: other section types, narrative chains (a literature chain, a
  derivation), and a fresh session that has only the profile.
- **Check** (「這段像不像我」). List where the passage departs from the
  profile: the feature, the place, the author's usual form. Do not rewrite
  unless asked.
- **Publish rules** (「公開版」). Make a rules-only copy as described above.
  Rewrite every example with made-up content. Show it to the author before
  it goes anywhere public.

## Rules

- Calibration beats published samples: the author's edits today outrank
  habits in older papers.
- A rule needs the same edit at least twice, or once with the author's
  stated reason. A single edit is an observation until it recurs.
- Habits that hurt the reader (pointing back to "above", hedges in
  Results, a definition after first use) are recorded but not copied,
  unless the author keeps them in calibration.
- Edits the author did not make are data too: when you flag a choice and
  the author leaves it, do not correct it next time.
- Warmth never adds claims. A sentence that guides the reader states what
  comes next or why it matters; it does not praise the study.
- Public files carry no quotations and no names of model authors.
