# Revision

Used when a decision letter comes back (「審稿回來了」「審查意見」「被退稿」,
R&R, major or minor revision, reject). The rule from phase 3 holds: map
every comment before changing any text. A comment is an attack on a node
of the tree, so the map is drawn on the tree.

## Files

Everything for one round sits in `reviews/round<N>/`:

| File | Holds |
|------|-------|
| the letter as received | PDF, Word or text; never edited |
| `letter.md` | the letter as text, comments numbered R1.1, R1.2, R2.1 ... (reviewer, comment); the editor's points are E.1, E.2 |
| `revision-map.md` | the map below, then the author's decision per comment |
| `response.md` | the response letter, written last |

Log one line per step in log.md (NOTE for the letter and the map,
DECISION for each choice the author makes, REOPEN when the tree changes).

## Step 1: read the editor's letter

Name the decision and what it means, in one line each:

- Revise (major or minor): go on to step 2.
- Reject with reviews: still map the comments, fix the factual errors,
  then fit the paper to the next journal (F1, template profile, length)
  and send it within seven days. Do not rewrite the paper for a journal
  that said no.
- Scope (desk reject, not a fit): no revision; choose the next journal.

## Step 2: the tree to map onto

- **A project with plan.md and tests.md** (built with mentor): use its
  tree as it is, frozen. Nothing is rebuilt.
- **No project** (a manuscript written elsewhere): rebuild a quick tree
  from the manuscript, in plan.md, with Draft mode's rules: every field
  marked inferred, the parent one line ("likely: ..."), sub-claims and
  leaves, each figure and table hung on a leaf, leaves with no object
  marked missing verification. Write a draft top marked inferred, and
  stop for the author to confirm or replace it before the map is used:
  the whole tree grows from it. No gates, no tests.md, no report.

## Step 3: the map

One row per comment. Merge comments that make the same point (keep all
IDs in one row).

```
ID | Says (one line, own words) | Node | Kind | Test | Cost | Decision
R1.2, R2.4 | n = 100 is too small to generalise | sub-claim 2, leaf 2a | new analysis | M7 | REOPEN phase 1, leaf 2c, Gates 2-5 rerun on touched rows | (author)
```

- **Node**: the top, a sub-claim, a leaf, an object (Table 2), or the
  text only (a sentence, a term, a section). A comment that hits no node
  is answered in the letter and changes no text unless the editor asks.
- **Kind**, one of four: factual correction, framing clarification, new
  analysis, disagreement to defend.
- **Test**: the test ID it maps to (`mentor-testing` review mapping), or
  none. With no project, leave it out.
- **Cost**: what accepting it reruns. Text only: the Gate 4 rows it
  touches. New analysis: REOPEN, which leaf, the report version, the
  gates rerun. With no project: the analysis to run and the sections it
  changes.

Under the table, in three short lists: the nodes most comments hit; the
comments that are the same point; the leaves with no object that a
reviewer noticed. Then stop. The author fills Decision for every row:
Accept, Negotiate or Decline. Never decide for the author.

## Step 4: carry out the decisions

In this order, so text is written once:

1. **New analysis** (accepted or negotiated): with a project, log REOPEN
   and run the leaf as phase 1 does, threshold before the run, a new
   report version, the touched gate rows rerun. With no project, write
   the threshold in revision-map.md before running, then put the program
   and its output in `reviews/round<N>/analysis/`. A result that goes
   against the paper is reported to the author before any text changes.
2. **Pack.** With a project, collect every decision that changes a claim,
   its evidence or the order in one new version of pack.md, old beside
   new, and get one approval. The text follows it.
3. **Text** with mentor-writing, in the author's voice: factual
   corrections, framing clarifications, the sentence each Negotiate and
   Decline adds so a reader can see the reasoning. Keep the author's
   words; change only what a row asks for.
4. **Checks** on the changed text, in new contexts: the Reader and the
   Opponent of mentor-writing's `references/adversarial.md` on the
   changed sections, and the Auditor when an analysis or a number
   changed; then a cold read with mentor-coldread. With a project, rerun
   the touched Gate 4 rows and Gate 5.
5. **Word**: release the next numbered version (files.md, Paper).
6. **Response letter** with mentor-writing (Response to reviewers), one
   block per row of the map, in the revised manuscript's numbering,
   saved as `response.md`. A shared concern is answered once and pointed
   to.

## Rules

- The map comes before any edit. Revising text before the map is drawn
  answers comments one by one and loses the ones that are the same.
- The frozen tree is not changed to please a reviewer. A change to the
  top, a verdict or an object goes to the author with its cost, as in
  phase 3, and is logged REOPEN if made.
- A comment based on a misreading is answered with a sentence that
  prevents the misreading, not with a defence alone.
- Every number in the response letter is in the revised manuscript or
  the report.
