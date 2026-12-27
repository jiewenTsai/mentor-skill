# Revision, letters, submission

## A Word file the author edited

1. Save it as `paper/returned/NAME_v7_作者改.docx`. If the author edited the one in `paper/word/`, copy it there and rebuild the baseline: a temporary project TEMP with `archive/v7/` as `paper/`, plus `_extensions/` and report/, then `build.py draft --project TEMP`. For an edited draft.docx use the qmd as it stood at that render; if lost, the last `archive/vN/`, and say so.
2. Compare with the version the author got, not today's qmd: `python scripts/check_scope.py paper/word/NAME_v7_….docx paper/returned/NAME_v7_作者改.docx`. Read the comments too (`word/comments.xml`; the script skips them): each is a request.
3. Edits to words go into the qmd as written; nothing else in the paragraph changes. Ask first about a number or citation; a claim or the order goes by the Edit rule for the pack.
4. Compare a new draft with the returned file until every difference has a known reason. Then release.

A manuscript only in Word: build the qmd files, then compare every paragraph and table cell.

## Problems from a check

1. Open the source before acting. If it contradicts the problem, close it with the field or page that shows this. Stating a limitation solves nothing.
2. Fix wording now; claims, evidence and order by the Edit rule for the pack.
3. Cut before adding. What leaves the text also leaves the abstract, discussion and tables.
4. Reread changed subsections; a condition, count or definition lost in a cut goes back.

| Problem | Do |
|---|---|
| No source, or text and source differ | correct from the source, cut, or list it for the author |
| Claim wider than its evidence; two claims clash | narrow it, in the main claim too |
| Inferred from named sources | keep only if a reader needs it and the sources stand in the same or next sentence |
| Citation says less than the sentence | lower the sentence, or cite one that says it |
| Cited passage not found or not opened | the author confirms it or the citation goes |

Find the strongest objection to each main conclusion; tell the author whether the paper answers it (name the sentence), states it as a limitation, lacks one (offer it) or needs new work.

## Reviewer comments

1. Name the decision. Rejected with reviews: map the comments, fix errors of fact, fit the paper to the next journal, not the one that said no. Out of scope: only choose the next.
2. Before any text changes, make a table in `notes/review.md`, one ## heading per round, one row per point with its comment numbers (R1.1, R2.4; editor E.1): `ID | says | claim, object or sentence it hits | correction, clarification, new analysis or disagreement | cost | decision`. Under it list the claims hit most, and those reviewers say lack a figure or table. No pack.md: on top, the manuscript's main claim, sub-claims and objects for the author to confirm; the approved table then stands in for the pack.
3. Ask the author to fill in each decision (accept, negotiate, decline); never do it yourself. Meanwhile fix wording and errors of fact.
4. Before changing the main claim, a result or an object, or adding an analysis, show the reason on record (log.md) and what must be redone. The author decides; log it. Keep an existing plan. Report a result against the paper before touching text.
5. Then the pack, the text, Word, and last the letter, `notes/response.md`.

## Response letter

One sentence of thanks. About 1,500 words, numbered as in the revised manuscript; answer a shared concern once. Per comment: "Reviewer N, Comment M:", the comment (up to 50 words), then
- accept: "We agree. We have revised [place] to [change]."
- negotiate: "We have partially addressed this by [action]. However, [reason]."
- decline: "We have kept [choice], because [evidence]."

Both end "We have added [sentence] in [place]."

## Submission

- Choose the journal where those who must act on the advice publish, not automatically that of the paper you build on; check that it lately took this type of paper. Users of methods: EPM, BRM, Structural Equation Modeling. Theory: Psychometrika. Broad: Psychological Methods (no narrow technical papers). Chinese: 測驗學刊、教育心理學報、教育實踐與研究、教育與心理研究.
- Cover letter: the finding first, then why this journal's readers need it.
- The author posts the preprint on submission day and sends a rejected paper on within seven days.
