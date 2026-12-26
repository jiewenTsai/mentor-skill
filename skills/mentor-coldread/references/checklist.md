# Checklist: nine passes

Run in order. Each pass says what to read, what to check, what to watch
for most, and what to look up outside the text. The test codes in brackets
are the matching tests in mentor-testing `references/tests.md`, for authors who
use mentor. A code marked "exp" exists only in the mentor-exp test bed so far.

## Pass 1. Rebuild the claim from the abstract alone

Read only the title and the abstract (and the English abstract as a second,
separate text). Write down:
- **Claim**: the one sentence a reader could disagree with.
- **Qualifier**: the condition under which the claim holds (see
  `qualifiers.md`). In the recovery experiments, 112 of 116
  published papers had one, and a claim stated without it was the most
  common way to get the paper wrong.
- **Sub-claims**: two to four.
- **Deciding evidence**: the one result that, had it come out the other
  way, would sink the paper.

Check the title in each language: it states what the paper answers; no
abbreviation in brackets the reader does not need; no term that means
something else in the field; the translation reads as a title, not word
for word. 小, or 重要 when the title misleads.

Then read the body and compare.

Findings:
- No claim a reader could disagree with (only "we examined", "we
  explored"). 阻擋.
- No qualifier in the abstract, or the abstract's qualifier differs from
  the one in Results or Discussion. 重要. Ask also for a second one: does
  the body show that the claim rests on another choice (a baseline, a cut,
  a model) that the abstract leaves out?
- Something the design implies but nobody ran is listed among the results.
  重要.
- The body's main result is not the abstract's main result. 阻擋.
- The deciding evidence is missing, or sits only in an appendix or the
  Discussion. 阻擋.
- The abstract's main number belongs to an option the paper advises
  against, or the numbers for the advice are missing. 重要.
- Chinese and English abstracts make different claims, numbers or
  qualifiers. 重要.
- The problem the paper answers is only a gap ("not yet examined",
  "no one has compared"), with no reading or decision that goes wrong
  without this paper. Worse when an earlier source already gives readers
  part of the answer. 重要.

## Pass 2. Qualifier, scope and verbs  [D22]

Read the title, the abstract, the first sentence of each Discussion
paragraph, the conclusion and any practice or policy paragraph. For each
sentence that states a result:
- Is the qualifier still there? A headline that drops it is the commonest
  overreach. A condition stated at the head of the section counts; the
  abstract, the first discussion sentence and the conclusion carry their
  own. 重要 when a main claim lost it, otherwise 小.
- Is the scope within the design? Ages, groups, conditions, item sets,
  sample sizes, estimators that were actually studied. A practice example
  taken from outside the checked range is a finding.
- Is the verb as strong as the evidence, and no stronger?
  - Causal verbs (影響, 導致, 提升, effect, cause, improve) need a design
    that identifies a cause.
  - A result written as predicted (「本研究假設……結果獲得支持」,
    「證實了假設」, "as hypothesized", "the hypothesis was supported")
    needs a public preregistration (OSF, a registered report) cited in
    Method. A reviewer cannot tell a prediction from a story told
    afterwards, so without one write it as found (「比較後發現」, "we
    found"). 重要.
  - 成立 or 達成 against a criterion need the criterion stated in
    Method. A criterion that looks chosen for the result (an unusual fit
    index, a cut-off unlike the cited work's) needs the result under the
    usual alternative too. 重要.
  - "No difference", 「沒有差異」 from a non-significant test needs a
    named negligible range or equivalence test; otherwise write "not
    significant".
  - A statistic computed after screening (items, cases, outliers removed
    by the same model) cannot carry the claim alone. Report it beside the
    unscreened value.
- Exploratory analyses, ones not in the stated questions, are labelled
  as such and do not appear first in the Discussion.

Watch most: the abstract's last sentence, the conclusion and practice
paragraphs. They are written last and drift furthest.

**照著做 Follow the advice.** As the target reader, take one ordinary case
whose numbers are not in the tables and do what the advice says, step by
step, with only what the paper gives (its tables, formulas, code). Note
where you stop, get a wrong answer, or end with two results and no
decision. 重要; 阻擋 when the advice is the paper's main product.

## Pass 3. Numbers  [D1, D2]

**Visible on the page.** For every result sentence, point to the figure or
table cell where a reader can see it. Size words count (兩倍, 大多, 接近,
twice, most). Nowhere on the page, or only in a note under a table: a
finding, 重要 when a claim rests on it. Exempt: fit indices, the
reliability used, coverage, type I error (not when the main claim rests on
them), facts of the design, a worked example whose inputs are on the page.
Suggest cutting or narrowing the sentence, not adding a number; when a
main claim or the advice needs the number, make it a question for the
author.

Make a table of every number that appears in more than one place
(abstract, text, tables, figures, notes) and check they agree. Then:
- Recompute what can be recomputed from the page: percentages from
  counts, sums of subgroups, n after exclusions, df, CI from estimate and
  SE, "30 of 36".
- Follow the sample: recruited, eligible, analysed, per wave or group. Any
  unexplained change in n is a finding.
- Check each statistic names what it was computed on (which subset, which
  items, which estimator, before or after screening).
- Ranges and rounding: the same quantity reported to different decimals,
  or a range whose ends do not match the table.
- Units: logit vs scale points vs D; months vs years; SD vs SE.

Watch most: numbers in the abstract, which are often from an older run.
Look up: nothing outside; when the text cannot settle a number, it is a
question for the author.

## Pass 4. Zero-based read  [D23]

Read the abstract as its own text, then the body from the title on. List
every term, symbol, abbreviation, code name, version name or object that
is used with no explanation earlier in the text, or before it is defined.
Quote the first use. Count each abstract separately: a term defined in the
body is still undefined in the abstract.

**Forward flow.** Also list every place that leans on something the text
has only later: a result used before its section, a later study named as
known, a decision explained by its outcome. Exempt: the paper's answer in
one sentence near the end of the introduction, the roadmap that ends it,
and a one-sentence signpost that opens a section. An introduction that opens
with the paper's own advice or numbers is a finding (小).

Not listed: APA standard statistical symbols (M, SD, SE, r, d, p, z, n,
CI, df, percentiles such as P10); named standard tests and corrections
(Spearman, Kendall, Holm, bootstrap); a term defined in the very next
sentence.

Watch most:
- Project-internal names: data release names (「第二版資料」, "release 1"),
  internal study labels (Study 1 of someone else's paper), software
  function names, version keys, item code schemes in tables.
- Symbols in equations that the text never names (X, P, the index set).
- One letter used for two things (a booklet D and the D score; a step
  parameter and a cumulative threshold).
- Terms the author uses daily that the field does not (a nickname for a
  figure, a line or a formula).

Each item gets one of: define at first use (with the meaning taken only
from the manuscript), move the later definition up, cut it (abstract), or
keep (the journal's readers know it). Never invent a definition; when the
text does not give it, it is 需要作者回答.

## Pass 5. Short chains and structure  [D3, D4, D14, D18]

- **Claim next to its object.** A claim names what it is about; no
  「這」「上述」「前者」 pointing across sentences.
- **Meaning next to its evidence.** A reading and its number, condition or
  citation sit in the same sentence or the next.
- **One name per object.** List every name used for each main object (the
  score, the equation, the item set, the groups). More than one name is a
  finding; give the list.
- **No text-location references.** 「如前所述」, 「第 X 節」, "as noted
  above". Tables, figures, equations and appendices are fine.
- **Repetition.** The same sentence, or nearly, in more than two places;
  the same so-what closing several paragraphs; one condition written into
  sentence after sentence. Name the places and which one to keep.
- **Point first.** Each paragraph's first sentence is its point; read the
  first sentences alone under each heading and see if they tell the
  section.
- **Claims that point to material not provided.** 「另提供逐題紀錄」,
  "available on request", a supplement that is not named or not attached.

## Pass 6. Method logic: where a specialist must look

The cold reader is not the analyst, but these are the places reviewers in
quantitative fields hit most, and the places two automated reviews both
missed on a real manuscript. For each, ask the question; if the text does
not answer it, it is a finding.
- **Identification.** For every parameter the claim rests on, is there
  enough information to estimate it? Count anchors, linking items,
  indicators or cases per group or domain. One or two per group is a red
  flag.
- **Comparing like with like.** Two quantities compared in a sentence or a
  figure: same estimator (WLE vs EAP vs sum score), same scale, same
  population, same conditions? An SE used to judge a difference must be
  the SE of that difference.
- **Assumptions the claim contradicts.** A method that needs an
  assumption (normalisation, anchor items free of DIF, ignorable
  missingness, invariance) while the text claims it needed none.
- **Tests that would pass anyway.** A correlation, fit index or ordering
  that is high by construction (wide age range, items chosen to fit, the
  same data used to select and test). Ask for the baseline: what value
  would a meaningless version give?
- **Screening and testing on the same data.** Items or cases removed by a
  rule based on the model, then the model's fit reported as support.
- **Thresholds.** Where does each cut-off come from? A cut-off converted
  from another scale or metric is stated as a conversion.
- **Simulation papers.** Truth known and used (bias, RMSE, coverage
  against the Monte Carlo truth), replications enough for the differences
  claimed, failed runs counted, Monte Carlo SE reported, conditions that
  span where the method should fail. Is the deciding result already known
  from theory, or fixed by what the data generation leaves out? Then it
  could not have come out otherwise: name the condition in which the
  recommended method would lose. 重要, 阻擋 when it is the whole case.
- **Missing data and attrition.** Mechanism stated, handling stated,
  sensitivity check when the claim depends on it.

Watch most: the sentence in Results that the abstract repeats. Check its
method chain end to end.

## Pass 7. Citations  [C5, T1–T5]

- Every in-text citation is in the reference list and the reverse; years
  and spellings match.
- Every reference resolves: title and first author against Crossref or
  OpenAlex; DOI works; not retracted. No record is "pending, check by
  hand", not an error. Books, software, reports and non-Crossref DOIs
  (such as Airiti) are checked by hand.
- **Citation stretch.** A citation used to support a specific statement:
  does the source cover that population, measure and condition? A source
  on children's reading does not support a claim about mathematics or
  about parents' reports. Read the passage when the paper is open to you (Zotero);
  otherwise read its published abstract (OpenAlex, Crossref), say so, and
  mark it 需要作者確認.
- **What the source itself advises.** Does a cited work recommend
  something else than this paper, or find a better method than the one
  used here? If so, does the text say it and give a reason? 重要.
- **Targets.** Sentences that say others assume, ignore, fail to, or that
  something "has not been examined": the source is cited and the claim is
  bounded ("in the studies we found"). An unbounded absence claim is a
  finding.
- **Prevalence words** (常見, 多數, commonly, standard practice) need a
  count, a default or a guideline.
- **Data and software sources** that supply printed numbers (an official
  data release, a package, a key version) have a reference entry with
  version. List every named source the text takes numbers from ("the
  official release", "the 2023 key") and look each up in the
  reference list; a name with no entry is a finding (重要).
- **Blind review.** Self-citations phrased so the author is identifiable;
  author names, acknowledgements or file properties left in.
- APA 7 details the journal will flag: group authors spelled out at first
  citation, et al. rules, Chinese references with English translation if
  required.

## Pass 8. Reporting standard and submission parts  [Gate 5; exp: JARS-Quant]

- The standard the journal names (JARS-Quant for APA-style journals;
  CONSORT, STROBE or others where relevant): participant flow, sampling
  design, missing data, measures with reliability, analysis software and
  versions, ethics approval with board and number.
- Statements: conflict of interest, funding, data availability, AI use.
- Placeholders left: [YOU: …], [CHECK: …], ＿＿＿＿, XX, TODO, highlighted
  text, comments.
- Look up the journal's current author guidelines and give their date or
  address. Check against them: words or pages, abstract length, number of
  figures and tables, fonts and spacing, title-page order, heading
  numbering, keywords and their order, table and figure notes, figure
  resolution. Report the journal's number beside the manuscript's; never
  from memory. A guideline you cannot open goes under 沒有檢查到的.

## Pass 9. Language (last)

Report only what blocks reading. Never propose a more formal word for a
plain one.
- Sentences that cannot be parsed, or with a long gap between subject and
  verb.
- Connectives that claim a relation the sentences do not have (句首
  「因此」「然而」, "Therefore", "However").
- AI tells, only when they hide the point: empty openers, a list of three
  for rhythm, ", showing that…" tails that add an unsupported reading.
- Chinese and English: the same plain register in both.
