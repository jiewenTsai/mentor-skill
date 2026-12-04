---
name: mentor-writing
description: "The writing half of the mentor family. Drafts, polishes and translates academic prose (Chinese and English) for quantitative papers, in the author's own voice when a voice profile exists: plain words, short chains, inverted triangle, then the author's calibrated habits. Use for: 寫這一節, 幫我寫, 潤稿, 翻譯, 中翻英, 英翻中, cover letter, 回覆審稿意見, draft, polish, translate. Building or checking the voice profile (寫得像我, 文風, 這段像不像我) is mentor-voice. Not for planning, gates or status (mentor) or for finding problems in a finished manuscript (mentor-coldread)."
license: CC-BY-4.0
metadata:
  version: "0.4.6"
  source: "mentor writing rules (6.1.0 references/writing.md); the voice part moved to mentor-voice in 0.2.0"
---

# Mentor writing

Version 0.4.6. The aim is prose that sounds like the author, a little
warmer than a typical methods paper. Avoiding the marks of machine text
is a final check, not the aim. Writing rules are in
`references/writing.md`. In mentor's phase 2 the dots and then the draft are
tested by readers who did not write them, following
`references/adversarial.md`. The author's voice profile is built and
calibrated by mentor-voice; this skill reads it.

## Before writing

1. **Find the author's voice profile.** Look where the author keeps
   private material: a folder or a private skill they name (for example
   `mentor-voice-private`). If there is none, say so once, write with
   `references/writing.md` alone, and offer to build one with mentor-voice.
2. **Find the content.** In mentor's phase 2 (form), write from the
   frozen pyramid, the dots and the frozen report; nothing is decided
   while writing. In phase 3 (refine), polish and rewrite the narrative,
   and send any change to the tree (the top, a verdict, an object, a new
   analysis) back to mentor. Outside mentor, write only from what the
   author gives. Never invent a number, a citation or a result. Put no
   blank or placeholder in the text: write around what is missing, and
   list it in the reply under 「可能要改的地方」 (where, what may need
   changing, why). List there too any sentence you inferred rather than
   took from the notes.

## Modes

Draft, polish, translate, cover letter, response to reviewers. Follow
`references/writing.md` for the mode and the profile for voice. Order when
they conflict: the author's calibrated edits, then the profile's habits,
then `writing.md`. Never raise the register of the author's own words.

## Rules

- Write project files only where mentor's `references/files.md` puts
  them, in its form; a tool that shows the project reads nothing else.
- Read `author-notes.md` first. Kept notes are the author's standing
  rules for this work; answer an open note about the text as files.md
  says.
- Put each figure, table, formula, algorithm and code listing where
  `placement.yaml` says: the body, the appendix, or out of the paper
  (off). Move its citations
  with it; never write that file.
- Every symbol in the text is LaTeX inline math, `$c_{ik}$`,
  `$\lambda_i$`, `$s_{l-1}$`; never plain text or Unicode (`c_ik`,
  `λ_i`), which neither Word nor the preview sets as math. One formula
  goes in one `$...$`.
- Keep the author's words when editing. A voice profile changes what you
  write, never what the author already wrote.
- Habits the profile records but does not copy stay out of new text.
- Warmth never adds claims. A sentence that guides the reader states what
  comes next or why it matters; it does not praise the study.
- When the author edits your text, offer to log the edits in the profile
  with mentor-voice (Calibrate).
