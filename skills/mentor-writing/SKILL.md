---
name: mentor-writing
description: "Writes, edits and translates quantitative research papers in Chinese and English: decodes an approved pack (濃縮包) into full text, builds Word, writes Word edits back, answers reviewers, prepares submission. Use for: 泡開, 寫這一節, 幫我寫這一段, 潤稿, 改這段, 翻譯, 中翻英, 英翻中, 寫摘要, cover letter, 投稿信, 選期刊, 投稿文件, 審稿回來了, 審查意見, 回覆審稿意見, 被退稿, 建 qmd, 輸出 word, Word 改完寫回 qmd, 畫圖主題, draft, polish, edit, translate, response to reviewers. Also for one paragraph. Not for ideas, plans, analyses or the pack (mentor), or for finding problems in a text (mentor-coldread)."
license: CC-BY-4.0
metadata:
  version: "26.0.1"
---

# mentor-writing

Answer in the author's language. Run this skill's `scripts/…` from the project root.

## Start

1. Find and read the author's voice profile: an installed private skill such as `mentor-voice-private`, or the path in memory, plan.md or author-notes.md. Not found: before a full text or an abstract, ask once where it is. It wins on wording and on how a part opens. With every text you hand over, say in one line whether the profile was used.
2. In a project read author-notes.md, if there: a `kept` note (「以後都……」) binds all work. For one paragraph answer only the open notes on it; for more, every open note, and read plan.md and the end of log.md. Answer in one line under the note, `> Claude YYYY-MM-DD: …`, and set its status (done, cannot), never its text. Ask first if it would change a claim or number.
3. One paragraph to polish or translate needs only Edit or Translate, the rules for all prose and, if pasted, "Without a project".

| Read | For |
|---|---|
| `references/sections.md` | a section, an abstract, headings |
| `references/revision.md` | Word edits handed back, problems from a check, reviewers, submission |
| `references/output.md` | setting up `paper/`, figures, tables, Word |

## Decode a pack (泡開)

The pack (`pack.md`, 濃縮包) is the approved argument: setup, studies, remark. It is the paper in short; each of its points, with its sub-points, is a cell: a claim, its condition, its support. Decoding tells the same story with room to explain, and adds no claim; each claim keeps its scope and strength. If a claim looks wrong, say why and go on.

1. The first line of pack.md must approve the version in its header; check by eye. If the author approves here, write it in, with their words: `核准：2027-01-05，v2，可以，泡開`. 「代理暫定」 (decided by the agent, not approved) allows draft.docx only. Else stop and ask. Without mentor, write the pack yourself for approval: header with `pack v1`, setup, 2 to 4 studies, remark; its prose a quarter of the full text's length, at most 4,000 characters or 2,000 words (`python scripts/check_text.py pack.md`).
2. The pack's two tables are fixed. 「研究問題與答案」: the text asks the same number of questions, in that wording and order, in a list at the end of the introduction, and answers each in the section named there. 「章節與葉子」: the text has these H2 and H3 headings, in these words and order, and each leaf (formula, figure, table, code) stands in its section; add, drop, move or rename none. A change you need goes to `notes/pack-changes.md` and to the author. If the pack has no such tables, make them, show them and ask; if nobody can answer, note it. Then map the cells to the journal's sections in `notes/dots.md`: under each heading a row per paragraph with its cell, claim and evidence (report file and field, or reference). No evidence, no paragraph. Number objects (figures, tables, formulas, code) by first mention.
3. Write front to back into the part files of `paper/`, the abstract last. A paragraph uses only its cell, the cell's object or source, and what the text has said. Reopen the object before each paragraph; say there what goes against the claim. Correct wrong numbers from it. If that changes the claim, put both versions in `notes/pack-changes.md`, skip the paragraph, and ask once at the end.
4. Write a paper, not the pack spelled out. The tables are a frame: never walk through their cells one by one. In each section think what the reader wants to know there and tell it in running paragraphs, each sentence growing out of the last. The extra words go to why a step was taken, how the method works and could go wrong (at most one small example, before the first result), what a result means for the reader. Give in the text the numbers that decide the claim and leave the others to the table. The target length is a ceiling, not a goal: when everything in the pack is said and understood, stop. A section 20 percent over: cut repetition, then detail, never a step the main claim needs. Then read the whole text once as its reader, and rewrite each paragraph that sounds like notes.
5. Smoothing pass, for every full decode. Someone who did not write the draft (another agent; without one, yourself, starting again from the first line) first reads the author's voice profile, if there is one: name its path in the request, because another agent does not know of it. Its calibrated rules win over every prose rule here. They read the draft once from start to end as a reader, then write it again as natural, connected, plain prose: paragraphs that grow from one sentence to the next, reasons kept with what they explain, no lists of bare facts, no needless definitions, no repetition. Unchanged stay every claim with its condition and strength, every number, citation, limit and advice, the research questions and headings word for word, and every table, caption, note and formula in its place. Nothing new. Keep the first draft in a temporary folder and compare: numbers, citations, tables and formulas must be the same.
6. Check both ways. Cut a result, reason, limit or advice with no cell, or show it to the author; plain facts of the design from the report (sample sizes, dates) may stay. Each question of the table must be asked in the introduction, answered in its section, and taken up in the discussion. List in `notes/pack-check.md` where each cell's claim, condition, reasons, link to the next study, limits and advice stand; add what is missing, or say why not. Then finish.

Cut on sight: a trend not checked against the values (「可能逐漸追上」); a new name for a table column; the author's working steps (state the method; a later analysis is exploratory, never predicted); planning words (賣點, 驗收, 濃縮包); a strong claim taken back at once. A worked example with its inputs on the page may stay. What is new, difficult, meant or limited is for the author to say: offer options.

## Edit

Change only what was asked, in the author's latest file. Formulas, figures, tables and text the author rewrote stay untouched unless named.

- Keep the author's words, plain or formal, sentence length and bracketed additions. Swap no word, add no content or hedge, delete no clause. Fix only long chains, buried points, unclear or overlong sentences, errors.
- Words go straight into the qmd. A claim, its condition or scope, evidence or order changes in pack.md first (no pack: the list alone): one old-beside-new list, a new pack version, one approval; then rewrite only the paragraphs of the changed cells and put the version in line 1 of every part file. The author's own sentences (see `paper/returned/`) stay; ask if the change contradicts one. A number, or what a figure shows, changes in the report program; a heading in the qmd and dots.md; a caption or note only in the qmd.
- 「整篇都不對」, or an old manuscript that needs a new argument: a new pack (mentor), then decode.
- In a project, first copy the qmd files to a temporary folder COPY; after the edit, `python scripts/check_scope.py COPY/main.qmd paper/main.qmd --only "words of the paragraph"`. Every difference must be asked for. Many identical sentences after a rewrite: say the structure is unchanged.
- Pasted text: reply with the edit, then one line per change that is more than wording.

## Translate

- Keep the source's claims, numbers, hedges and plain register (「和」 is "and", 「讀成」 "read as"); restructure, never word for word. Use the field's terms, those of plan.md's 名詞 table and the rest of the paper; method names, symbols and citation keys stay.
- To Chinese: split sentences over about 50 characters. 「本研究」 for an empirical study, 「本文」 for a methods paper.

## Without a project

Write only from what the author gives. Never invent a number, citation or result; leave no blank in the text. Write around what is missing and list it in the reply under 「可能要改的地方」 (where, what, why), with every sentence you inferred.

## Rules for all prose

In an edit they apply only to the words you add.

Truth
- Every result, size words included (twice, most, close to), is visible in a figure or table of the paper; a table note or the report is not enough. Else cut or narrow it, or propose an appendix table if the claim needs it. Exempt unless the main claim rests on them: fit indices, the reliability used, coverage, type I error, facts of the design.
- Number, condition or citation stands in the claim's sentence or the next. A limit is a result's boundary, not an apology. Answer no imagined critic.
- Results: no hedge. Advice keeps the strength the pack gives it; where the pack gives none: can, we suggest, 可以、建議; 必須 only where the mathematics requires it. What others' results mean: may, 可能.
- Others' studies: what they did, how this differs, what that may affect; never that they are wrong. If one advises another method, say so and why this one. Every citation supports a stated finding, method or definition.
- Look up what a package does before describing it.

Order
- A paragraph has one point, near its start, and the rest makes the reader see why it holds.
- Front to back. The reader knows only the text so far, never the project files. A word the readers of this journal may not know is explained in passing, inside the sentence that needs it, once in the abstract and once in the body; what they know from any methods course is not defined. Only the present-study paragraph's answer sentence, the roadmap and a one-sentence signpost may name a later result.
- Outside the roadmap point to figures, tables and formulas, never to a place in the text (「如前所述」「第 X 節」, "see above"). Name the thing, not 「前者」. No label openers (「信度方面」).
- The main claim may return in every part; a detail is told once. A condition opens the section it covers and returns only where it changes, in the abstract, the discussion's first sentence and the conclusion.

Sentences
- Write as you would explain it to a colleague in the field, in everyday words. Flow comes first: no rule in this list is worth a stiff sentence.
- Keep a cause, its result and its condition in one sentence (因為……所以, 雖然……但). Sentences of one size, each a bare fact, read like notes. Split only a sentence that has to be read twice.
- Connectives sound natural when the ideas already follow and the word only marks the turn. Most sentences need none: let the sentence pick up the last idea of the one before, or put the link inside it (所以、但、卻、也、就; so, but, because). Open a sentence with 然而, 因此, 不過, 相較之下, 此外, However, Therefore or Moreover only where the reader would miss a real contrast or consequence, not in two sentences running and not the same one twice in a paragraph. Then read the paragraph aloud: a connective that can go without loss goes, a needed 所以 or 但 stays, and a jump gets the reason the paper already gives. Never join with 因為, 雖然, because or although two facts the paper only lists. 也、就、則、同樣, also, either need something just before them to answer to; it, they, 這 need their noun there.
- Verbs, not 「進行」「予以」「加以」.
- No semicolons or dashes outside citations, no "it is worth noting", no praise (crucial, robust), no closing summaries.
- Every symbol is LaTeX math, `$\lambda_i$`.

## Finish

1. `python scripts/check_text.py paper/main.qmd [--base COPY/main.qmd] [--pack pack.md]` lists lengths, questions and headings that differ from the pack, object order, suspect and size words; you decide each.
2. `python scripts/build.py draft`, then `pages`; look at every changed page.
3. For a full draft offer mentor-coldread, or trace numbers, citations and advice to their source.
4. Nothing from plan.md, log.md, the voice profile or the author's private motives enters the text, letters or shared folders.
