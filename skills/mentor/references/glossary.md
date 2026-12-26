# Glossary

One vocabulary. For the meaning of a word this file wins; for a rule, the skill file does. Words in the
last column come from older versions (mentor-verse 4.x) and may appear in
old plan.md files. Read them as the term on their row.

## The paper

| Term | Meaning | Older word |
|------|---------|-----------|
| Verification report | What a paper is: a claim, criteria fixed in advance, evidence, a verdict | |
| Parent | The one published paper this paper forks | 母論文, fork |
| Core papers | At most five other papers, each a dependency, an issue or the template | |
| Template paper | A recent paper of the same type in the target journal, used to measure the budget | |
| Diff | "[Author] did TASK with OLD. We do TASK with NEW, because OLD causes HARM." When the parent recommends a rule: "[Author] recommend OLD-RULE for TASK. Under C, OLD-RULE leads to HARM. NEW-RULE avoids it." | |
| TASK / OLD / NEW / HARM | What both papers do / the parent's way or rule / our way / the wrong decision or inference OLD causes | X / Y / Z / W |
| Day One Answer | One arguable sentence written by the author: first a bet, then rewritten from the results if needed (REREAD). The top of the tree | Paper sentence |
| Answer | The Day One Answer rewritten as a verdict after the report is frozen | 本文一句話 |
| Framing | What the reader believes now and after reading: one of ten, after Zuckerman (mentor-framing). Chosen in phase 1, step 0, only when the author has an idea but no parent. Logged as a DECISION, not a plan.md field; its drafts feed the diff, the top and the rule | Genre |
| Paper type | Effect, description, method property (under C, does M have P), how-to | |
| Paper shape | The form a type takes, which sets the evidence: comparison, new method, argument, review, reference table, tool/resource/procedure, case study, pooled data, instrument, secondary-data effect | |
| Intuition card | A pattern from recovered papers: what to notice, what the real paper usually is, what to propose (`references/intuition.md`) | |
| The rule | Who does what differently, as "if C, use NEW". The selling point; its final wording is the citable rule | Selling point, so-what, decision rule |
| Citable rule | The rule's final wording, word for word in the abstract and the conclusion, in a short form in the title | |
| Purpose | What the paper delivers that the parent did not. The rule is the main one; at most two supporting | Aim |
| Hidden reason | Why the author wants this paper. Never enters the text | |
| Boundary | What the paper does not claim | Not claimed |
| [ASSUMED] | A value the mentor chose because the author did not answer; logged with who = mentor. Gates count it as not filled for the author's decisions (top, thresholds, confidences, verdicts) | |
| Hidden precondition | Replicating the parent. Checked and reported first, never a purpose | |

## The tree

| Term | Meaning | Older word |
|------|---------|-----------|
| Hypothesis tree | Top (the Day One Answer), two to four sub-claims, a test per leaf | |
| Qualifier | A condition in the top that limits where the claim holds and that the design can vary: "under C", "for short tests", "when n < 200", or a comparison ("not A but B"). A scope the design cannot vary (one test, one population) is the boundary, not a qualifier | |
| Issue tree | A chat-only sketch of open questions, used when the author cannot yet write the top. Never in plan.md | |
| Sub-claim | A statement that must be true for the top to hold | Branch |
| Leaf | One test built to overturn its sub-claim, with one object and one `kill if:` | |
| Confidence | The author's guess that a sub-claim holds: low, medium, high | |
| Kill threshold | One of the three forms of a leaf's `kill if:`, fixed before the run: the quantity, in the reader's units, over which cases, that fails the leaf. The others are a direction, or none (describe only). An internal record, not evidence for reviewers | Kill criterion |
| Negligible range | An interval in the reader's units no user would act on. A result inside it is evidence of no difference | |
| Threshold source | Why a threshold sits where it does: the smallest change a reader would act on, a precision target, or a named convention | |
| Inconclusive | The third outcome of a leaf: the interval crosses the threshold. Not a pass. Its ghost row says what the paper claims then | |
| Checks | What must hold before a leaf is read (parent replicated, runs converged, truth recovered in an easy cell). Fixed with the threshold. A failed check voids the run; it is not a kill | |
| Kill leaf | The cheapest test most likely to end the paper as planned. Runs first. May be a pilot. By shape: SKILL.md, step 3 | |
| Kill condition | The kill leaf, its threshold, and what the paper becomes if it fails | 認賠條件 |
| Design block | Factors and levels with real-data source, methods incl. a baseline, outcomes, replications, failed runs | |
| Ghost deck | One row per leaf: caption with numbers blank, threshold, what the paper becomes if it fails or is inconclusive | |
| Ghost row | One row of the ghost deck | |
| Verification object | The one figure, table or equation that shows a leaf's verdict | |
| Use object | A figure, table or code that helps the reader apply the rule (decision table, function) | Switching aid |

## The report and the writing

| Term | Meaning |
|------|---------|
| Report | The folder of frozen results: VERSION, estimates, tables, derived values, CHECKS, figure data (`figdata/`) and figure scripts; each figure's image sits in `figures/`, a diagram with its editable .pptx, Mermaid or DiagrammeR source |
| Freeze | The report version the paper reads from. A changed analysis is a new version; the current one sits at the top of `report/`, older ones in `report/old/` |
| Reproduction package | Data, one script that reproduces every number, figure scripts |
| Template profile | Measured from the template paper: section order, heading style, paragraphs and words per section, figures and tables, abstract form, reference count |
| Pack (濃縮包) | The paper's whole argument on a few pages: setup, two to four studies, remark, each part a claim, its support and, where there is one, its so-what. At most 4,000 Chinese characters or 2,000 English words, about a quarter of the target length, figures and formulas not counted. The author approves each version; the draft is decoded from it. Called pyramid before 9.0.0; tools keep that name for its gate |
| Map | `paper/dots.md`: the pack laid out in the journal's sections, one line per paragraph |
| Label | What is printed: "Table 2. Posterior summaries" |
| Verdict | The answer sentence, printed first in its section or where the object is first cited |
| Dot | The claim a paragraph opens with. The draft keeps its meaning, scope and strength, not its wording |
| Dash | The evidence under a dot: a report file and field, or a reference |
| Hinge sentences | The author's own: the diff, the complication, each verdict, the limitations |
| Zones | Theory states no result; Results interpret no further than their verdicts; Discussion promises nothing beyond the purposes |
| Targets table | Every position the paper argues against, with holder, source, place, their words, our wording, status |
| Claims table | Every claim the paper rests on, with source, status (verified or unverified) and check file |

## Process

| Term | Meaning |
|------|---------|
| Phase | A stretch of work with a timebox: 1 Explore (at most 21 days: the plan, the runs, the frozen report and the approved pack), 2 Form (one day: the draft, the MVP), 3 Refine (about a week: author edits, release). Called station before 8.0.0 (station 1 and 2 are phase 1, station 3 is phase 2, station 4 is phase 3; Gate 3 and the pyramid, now the pack, moved from station 3 to the end of phase 1) |
| Decision point | After the kill leaf's verdict, a DECISION with one of four exits: GO, NARROW (qualify the top), PIVOT (rewrite the top from the failed leaf's ghost row), STOP (no ghost row changes a reader's decision). Only STOP ends the topic |
| Gate | A set of blocking tests at a fixed point in a phase |
| Blocking test | Right or wrong from a file. Can stop the work |
| Advisory question | A judgment. Asked once, reply logged, never blocks |
| REOPEN | Changing a frozen object, after a failed blocking test or the author's explicit decision |
| REREAD | Changing how a result is read after seeing it (a new criterion, condition or narrower claim), with the reason. Allowed; hiding it is not |
| Next-fork list | Good questions that do not move this paper toward its next gate. Seeds of the next paper |
| Timebox | The days a phase may take. Phase 1 counts down from day 1 to 21. Only the author extends it |

## Citer clusters (optional, phase 1)

To find which decision a paper could change, about twenty minutes:
1. Pull the papers that cite the parent (Semantic Scholar, Google
   Scholar). Titles are enough for a first pass.
2. Group them by what they do with the parent: extend, patch a weakness,
   compete, apply to data, review. Count each group.
3. Read the signals: several groups patching one weakness means real
   demand but crowding; a new small direction means open ground; a missing
   group (often applied users who do not know when the method is safe) is
   an unserved audience.
4. Write two or three candidate rules, each naming readers and the
   decision changed. Score each on how many readers make the decision
   routinely, how visible the old error is, how cheap switching is.
5. Test only the top one. Ask one or two real users whether it would
   change what they do.

Impact means later authors cite the paper to defend a choice ("following
X, we used M"). It grows with the number of readers who make the decision,
the visibility of the old error, and the ease of switching, not with
technical difficulty.
