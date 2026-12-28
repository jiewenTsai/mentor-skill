---
name: mentor-coldread
description: "Checks a (nearly) finished paper and lists the problems without rewriting. One reader traces numbers, results, advice and citations to their sources; the other reads the manuscript alone, like a reviewer. Use for: 冷讀, 校稿, 幫我看稿, 找問題, 查來源, 逐句核對, 投稿前檢查, 可以投了嗎, proofread, cold read, source check, mock review, can I submit. Not for writing, polishing, translating or answering reviewers (mentor-writing) or for ideas, plans and packs (mentor)."
license: CC-BY-4.0
metadata:
  version: "26.0.1"
---

# Check a finished text

Two readers list problems; the author decides. Report in the author's language.

1. Choose the readers. A project with `pack.md` (濃縮包) and `report/`: both, unless the author asks for one. Only a manuscript: the outside read, then steps 3 and 4 of the source check on its citations; say the numbers were not traced. 「可以投了嗎」: the last section.
2. Prepare plain text, keeping headings, tables and notes. In a project, run from its root mentor-writing's `build.py draft`, `build.py plain` (writes `notes/plain.md`), and `check_text.py paper/main.qmd --pack pack.md` for length and size words (大多, 一半). If the author names a Word file, check that one: `build.py plain FILE.docx`, `check_text.py FILE.docx`. Without mentor-writing use any converter. With a pack, report a total length off its 全文目標字數, and questions or headings that differ from its two tables.
3. Run each reader as a new agent that has not seen the plan or this conversation. Give it `references/checklist.md`, the name of its part, and only these files, if they exist:
   - Source check: the text, the size words, figures, `pack.md`, `report/`, `code/`, `refs.bib`, and the author's copies of the cited works.
   - Outside read: the text, figures and the target journal's name.

   Without agents, do the outside read first, in a new chat if this one knows the project; else say so in the report.
4. Add a finding where the outside reader's claim for a section differs from the pack's. Drop what the author has settled in `author-notes.md` or `log.md`.
5. Save the lists in `notes/cold-read.md`; without a project, reply with them. Start with the 阻擋 findings and questions.

## When the author wants the fixes made

Hand the list to mentor-writing, whose rules for problems from a check apply. Without it, check each finding against its source, correct only what the manuscript, pack or report settles, leave other places as they are, and list them under 「可能要改的地方」 (where, what, why).

## Can it be submitted

Read `notes/cold-read.md`. If there is none for the current text, run the source check first, or say the text was not checked. Mark each item yes or no, with the file or sentence that shows it or the one thing to change. Advise 投 when all are yes, otherwise 先改再投.
1. No 阻擋 finding is open without the author's decision.
2. Every number comes from `report/`; data and code to reproduce it are packaged.
3. Length, keywords, references and anonymisation follow the journal.
4. The cover letter states the finding in its first three sentences.
5. Conflict of interest, funding, data availability and AI use are stated.

End with one next step, no comments on quality. If asked 「還有哪裡可以更好」, say the reviewers will tell.
