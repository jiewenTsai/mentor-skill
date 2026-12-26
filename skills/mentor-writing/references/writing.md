# Writing

Used by mentor-writing: phases 2 and 3 of a mentor paper and any request to
draft, edit or translate academic prose in Chinese and English.

## Stance

Write to build the reader's trust, never to defend against an imagined
attacker.
- Show, then claim. Put the number, condition or citation next to the
  claim.
- State limits as the boundary of the result ("Z is unbiased when J is at
  least 20"), not as an apology.
- Report where NEW loses as a plain finding.
- Answer a question only when a real reader asked it (a review, a cold
  read, a known published objection).

## Principles (寫作準則)

These four govern every mode. Every rule and table below serves them, and
when one seems to conflict, the principle wins. When the author has a
voice profile (built with mentor-voice), its calibrated rules win over the word-level
rules here (register, connectives, openers, sentence length); short chains,
zero-based reading and the inverted triangle still hold.

1. **淺語 Plain words, in both languages.** Everyday words a reader in
   the field would say out loud: 中文淺語, and plain English (B1–B2
   vocabulary, see Sentences). This governs the words you write. In
   editing, the author's own words stay as written, plain or formal. A
   translation keeps the plain register of its source: a plain Chinese
   draft becomes plain English, never a formal one.
2. **短鏈 Short chains.** A claim sits next to the object it is about,
   named, not 「這」「上述」「前者」. A meaning sits next to its evidence:
   the reading and its number, condition or citation in the same sentence
   or the next. Nothing long between subject and verb.
   **零基 Zero-based.** The reader has only the text read so far, never
   plan.md, log.md, the tree, the report or the conversation. Every term,
   symbol, abbreviation, code name and object (a Greek symbol, a data
   release code, a project's name for a reference scale) is introduced in
   the text before or at its first use, in the abstract and again in the
   body. Write each sentence as if those files did not exist.
   **由前往後 Forward.** Use only what the text has given so far. A later
   study, result or decision is not leaned on before it appears. Exempt:
   the paper's answer in one sentence in the present-study paragraph, the
   roadmap that ends the introduction, and a one-sentence signpost
   that opens a section (「以下先看……，再看……」).
3. **倒三角 Inverted triangle.** Point first, then evidence, then detail
   and limits, at every level: section, paragraph, sentence. A reader who
   stops after the first sentence has the point.
4. **Yes, ABT.** Introduction, Theory and Discussion state their claim
   first (YES), then run AND, BUT, THEREFORE. Method and Results run AND,
   AND, AND (see Generating a paragraph).

## Modes

Infer the mode from the input language and goal.

- **EN→EN edit.** Minimum change. Keep the author's voice, sentence length
  and parenthetical supplements. Add no content and no hedging.
- **ZH→EN translate.** Restructure for natural, plain English, never word
  for word. Plain Chinese stays plain: 「和」 is "and", not "in conjunction
  with"; 「讀成」 is "read as", not "interpreted as constituting". Keep
  terms, proper nouns and math unchanged.
- **EN→ZH translate.** 中文淺語 (see Principles). Use the terms table below. Split
  sentences over about 50 characters when clauses stack. 「本研究」 for
  empirical studies, 「本文」 for methodological papers.
- **ZH→ZH rewrite.** Minimum change, like EN→EN edit. Keep the author's
  words, plain or formal: no word swaps in either direction. Fix only what
  breaks a Principle: a long chain, a buried point, an unclear or overlong
  sentence, an error. Words you add follow 中文淺語. Keep the meaning, add
  no interpretation, delete no clause.
- **Draft.** From the pack and its map, a report, a YES/AND/BUT/THEREFORE
  scaffold or bullets. Write front to back, the abstract last. Each
  paragraph opens with its dot's claim, in finished prose: the pack is
  shorthand, so keep the claim, its scope and its strength, not its
  wording. A paragraph is made of three things only: its pack cell, that
  cell's figure, table, formula or source, and what the text already said.
  Open the figure or table again before writing about it: a number the pack
  lost or bent is caught there, or nowhere. Correct a wrong number from the
  object; when that changes the claim itself, the claim goes to the author
  (`notes/pack-changes.md`) and its paragraph waits.
  A pack cell may become several paragraphs; none adds a claim. The extra
  words explain figures, formulas and terms and link the steps. The target
  length is a ceiling: a text that explains every cell and comes out
  shorter is done. Over a section's budget by 20 percent, cut before going
  on: repetition first, then detail, never a step, count or example a
  reader needs to follow the main claim. Do not change a claim of the pack. If one seems wrong, say which and
  why, and keep writing under it.
- **Cover letter** and **Response to reviewers**: see below.

## From the pack to the journal's sections

The pack (mentor's `templates/pack.md`) is setup, two to four studies and
a remark. That is its shape, never the paper's headings: the map puts each
cell where the journal's papers put it.

| Pack and tree | Paper |
|---------------|-------|
| Yes of the setup: the top with its verdict | Answer (abstract, the present-study paragraph of the introduction, first paragraph of the discussion) |
| And of the setup, with its works | What is known: the introduction, and the background sections |
| But of the setup | Complication of the introduction |
| Theory cell of the setup | Theory section |
| Data and method of each study, replication of the parent | Method, or the opening of each study when the journal has no Method section |
| Study on an empirical sub-claim | A Results heading, one sub-heading per leaf when it has several |
| Study on a logical sub-claim | A theory or model heading |
| Remark: findings, cost, the rule | Discussion |
| Remark: relation to earlier work | Spread over the discussion paragraphs of the findings it concerns |
| Failed or inconclusive leaves | Limitations |

### Headings follow the tree

One heading level per tree level, so a reader who knows the tree knows
the headings, and the other way round.

| Level | What it is | Id (not printed) |
|-------|------------|------------------|
| `#` | A section of the template, in its order (Introduction, Theory, Method, Results, Discussion, Appendix). Not a tree node | none; an appendix has `{#apx-…}` |
| `##` under Theory or Results | One per sub-claim, in tree order: logical ones under Theory, empirical ones under Results | `{#claim-2}` |
| `###` under a sub-claim | One per leaf, in tree order, only when the sub-claim shows two or more leaves in the body. A sub-claim with one leaf has no `###` | `{#leaf-2a}` |
| `##` under Method | One per study or design block | none |
| `##` under Discussion | Conclusion (the top), recommendation (the rule), limitations | `{#top}`, `{#rule}`, `{#limits}` |

- Several studies: Method has one heading per study. Results still follow
  the sub-claims; a leaf heading names its study when that helps
  (「研究一：…」).
- No heading under Results without an id. Under Theory a sub-claim has
  its id; a paper with no logical sub-claim gives its Theory plain topic
  headings, or none. What no leaf needs goes to the appendix.
- A dropped leaf has no Results heading. It is reported under
  Limitations or in an appendix section that keeps its `{#leaf-1b}`.
- The label is the topic: a short noun phrase, at most about 20 Chinese
  characters or 8 English words, with no comma clause. The verdict is the
  first sentence under it, never the heading. No two headings share a
  phrase.
- Numbering (壹、一、（一）, 1, 1.1) is the template's; it is not part
  of the label.
- Each lowest heading carries at most one figure or table of the body.
  Appendix objects do not count. Leaves that share one object share one
  heading, with the id of the leaf that decides.
- A `#` section with no paragraph before its first `##` has no verdict of
  its own: write「—」in the map, never a copy of the first
  `##`'s sentence.
- treehouse checks the draft's headings against the tree.
- Theory is derived backwards from the leaves. What no leaf needs goes to
  a handout or appendix.
- Check: the Results verdicts alone say whether the top holds.
- The citable rule, at most about 40 Chinese characters or 20 words,
  stands word for word in two places: the abstract and the conclusion. The
  title carries a short form of it. The discussion opens with the finding,
  and everywhere else the rule comes back in meaning, not in the same
  sentence.
- The first sentence of the abstract carries the claim, in the form the
  voice profile or the journal sets: 「本文旨在說明，……」 is followed by the
  claim itself, not by a topic. The abstract brings in at most two terms
  the reader does not know, each with a plain gloss, so the citable rule
  holds no more than two. Each number in it carries its condition (which
  people, which case). Its main number belongs to the action the paper
  recommends, not to the one it advises against. At most two results a
  sentence; the conditions they hold under do not count. What
  follows from the design and was not run never stands among the results
  (「結果顯示」).
- A Chinese paper gets two abstracts, Chinese and English, unless the
  journal wants one. They have the same parts, claims, numbers and
  conditions. The Chinese one is settled first, and the English is written
  from its content, as English, not sentence by sentence. A change in one
  is made in the other.
- Hinge sentences belong to the author: the diff, the complication, each
  verdict, the limitations. Offer options and record the choice.

## The model: an English journal article

A Chinese paper is written like an English one: the same moves, paragraphs
and sentences, in Chinese words. Never translate English phrasing, only its
order and size. The numbers come from 45 English articles in measurement,
education and development. They are middles, not limits: hardly any one
article meets all of them. The author's calibrated rules, the journal's
limits and the template paper win over them.

**Size.** Plan in English words. A Chinese text has at most 1.5 characters
for each: 6,000 words, at most 9,000 characters.

| | English | Chinese, at most 1.5 times |
|---|---|---|
| Sentence, median | 20 to 25 words | 30 to 38 characters |
| Long sentences, at most one in five (stricter than the articles) | over 35 words | over 50 characters |
| Paragraph | 100 to 150 words, 3 to 6 sentences; methods papers 75 to 100 | 150 to 225 characters; methods papers 110 to 150 |
| Citations per 1,000, repeats counted, introduction and background | 20 to 30 | 13 to 20 |
| Citations per 1,000, repeats counted, discussion | about 10 | about 7 |

Share of the text: introduction and background 25 to 35 percent, method 25
to 35, results 15 to 25, discussion 20 to 30. A methods paper has a shorter
introduction (about 20) and discussion (about 10) and longer results.

**Moves.** One paragraph each, unless the material needs more.

| Section | Paragraphs in order |
|---|---|
| Introduction | 1. The topic in the reader's field, who meets it, and the claim that it matters (YES). 2. What is known, grouped by finding, with most of the citations (AND). 3. What is not settled, or what makes the answer hard (BUT). 4. The present study: its aim, what it does, its questions or hypotheses, its answer in one sentence (kept on purpose, though most articles leave it out), who can use it (THEREFORE). 5. A roadmap, when there are several studies |
| Background, under topic headings | Define the thing; the formula and how to read it; what earlier studies found and how they handled it; where that stops; the last paragraph leads to this study |
| Method | Data or design, measures or conditions, analysis, in the order they were done, each with its reason |
| Results | One heading per question. The finding with its table, the numbers, the reading. Parallel findings: first, second, last |
| Discussion | 1. The aim and the main finding, in 50 to 150 words. Then one paragraph per finding: the finding, how it agrees with or differs from earlier studies, why, what it means for the reader. Then the advice, the limitations with what to study next, and a short conclusion |

- The introduction opens with a claim the field already accepts, never with
  the paper's advice or its numbers. The parent paper or practice is named
  by paragraph 2. One ordinary case of the reader's own may show the
  problem, where it is needed, in one or two sentences.
- A work is cited in brackets at the end of the claim it supports. Name the
  authors in the sentence only when their study itself is described: what
  they did, then what they found.
- Read at least the abstract of every work before citing it, and say no
  more than what was read supports; check the reference against its DOI.
  When a work already did part of this study, the discussion says what it
  found and what this study adds.
- The first sentence of a paragraph is its topic sentence, plain and
  complete. The sentences after it explain, support and qualify it, and
  each takes up something the one before it said. A run of sentences under
  12 words (18 characters) reads like notes: join those that share a
  subject or a reason.

## Generating a paragraph

Write from the reader's page, one sentence after the next.
1. Write the paragraph's one claim.
2. List the objects it needs: terms, models, numbers, citations, and the
   one alternative rejected, if it is a choice. Only these appear. A
   column or an index keeps the name its table gives it.
3. List the steps from the previous sentence to the claim. One step per
   sentence. No step skipped, no object added.

Structures:
- **AAA** for Method and Results: YES (topic sentence), AND, AND, AND
  (link to the next formula or table). No contrast is staged for effect; where
  NEW loses, or a boundary, is a finding like the others and is said plainly.
- **ABT** for Introduction, Theory and Discussion: YES (this part's claim,
  one a reader can agree or disagree with; in the introduction, the claim
  that the topic matters), AND (what is known), BUT (what stands in the way of
  the YES), THEREFORE (what follows). Check the sense, not the labels. When
  the YES is advice, the fault of the old practice supports it, so that
  fault is an AND; the BUT is what makes the advice hard: its cost, an
  assumption, a choice still open.
  YES "Judge a scale by the lower limit of its interval."
  Not a BUT: "Many studies look only at the sample value."
  A BUT: "With 100 respondents the lower limit leaves most good scales
  undecided."
- In the Discussion every paragraph ends with its so-what: an action or a
  choice the paragraph has not named yet. When the claim is already that,
  add nothing. No two paragraphs end on the same one. Limitations are
  exempt: their consequence is enough. The so-what comes from the pack or the
  author; when neither has one, ask, never invent it.
- A Results paragraph names the pattern and the two or three numbers its
  claim rests on. The other cells stay in the figure or table. The last
  sentence under each lowest Results heading answers that heading's
  question: what the finding settles, not the first sentence again.

## Rules (every mode)

**Structure**
- The first sentences of consecutive paragraphs, read alone, form the
  argument of the part. No label openers ("信度方面", "X is as follows").
- Each paragraph states its own claim. A term defined in another section
  gets a few words of gloss when the reader may have lost it, not its
  definition again.
- **A condition is told once.** When one condition covers three or more
  sentences, open the section with it (「以下都以……為準」) and write it again
  only where it changes. Three places always carry it: the abstract, the
  first sentence of the discussion and the conclusion. With several
  conditions, these three carry the one that would change the main claim
  first; the others stand with the advice step that needs them and in the
  limitations.
- **Visible.** A reader can check every result on the page: the number, or
  the size word that stands for it (twice, most, close to, within), is in
  a figure or table of the paper. In the report, or only in a note under
  a table, is not enough. Exempt, unless the main claim rests on them: fit
  indices, the reliability used, coverage, type I error, and facts of the
  design. Exempt too: a worked example whose inputs are on the page. When a
  number is missing, cut the sentence; if its claim is needed, narrow it to
  what is visible; if that is not enough, state it as a limitation. One
  thing is never cut or called a limitation: a check already run that
  decides whether the main claim holds in the reader's usual case. It gets
  a column in the body, or a line there and an appendix table, when the
  pack is written; found later, it goes to the author. Start a new run or search only when the main claim
  would fall without it (REOPEN). When the programs already there could
  settle a doubt about the main claim in a short run, do not only write a
  limitation: offer the author the run, with its time. Its result, like a
  new count from saved output, is a minor report version, called
  exploratory in the text.
- The main claim may come back in every part; a detail is told once. The
  author's working steps, internal checks and drafts of the design are not
  told; a fact a reader needs about them is a fact of the method.
- Look up what a package or an algorithm does in its source or
  documentation before writing it.
- Claim and evidence in the same or the next paragraph. Core evidence is
  never only "see Appendix X".
- Refer across paragraphs only to objects (equation, figure, table,
  appendix code), never to a text location: 「如前所述」「上述」
  「第 X 節」, "as noted above", "see Section 2". Name the object, or
  say nothing. The
  roadmap paragraph at the end of the introduction is exempt.
- The BUT of an introduction is one or two sentences and names one specific
  obstacle: a failure, or, when the claim is advice, its cost or an open
  choice. Never "limited research has addressed".
- Before a formula, one sentence says in words what it gives. After it,
  the first sentence interprets it, with a worked number when the readers
  do not use formulas.
- Every citation supports a stated finding, method or definition. Several
  works may share one claim; a list of names without a finding is cut.
- When the main finding has another plausible explanation, the discussion
  names it and says what in the design or the results speaks against it, or
  that it cannot be ruled out. It comes from the pack or the author; when
  the pack has none, ask, never invent one.
- Limitations: one statement and one consequence each.
- Advice ends in a decision: who does what, in which case, and what to
  conclude when the results disagree. Try it on one ordinary case that is
  not in a table. Advice with three or more steps, or with branches, goes
  in a table (one row per step or case: what you see, what to do, what to
  write), not in one long paragraph. That table stands under the
  recommendation. A table of computed values for readers to look up gets
  one sentence in Method on how it was made, and is numbered where it is
  first used. When the advice asks readers to run or compute something, the
  appendix covers every step, in the tool they use (a spreadsheet formula
  for teachers).
- Others' studies: say what they did, how this differs and what that may
  affect. Never that they are wrong or must be redone. When a cited study
  recommends another method than the one used here, say so in one sentence,
  with the reason for the choice.

**Model ladder**
- Present models step by step: the traditional model first with its
  limits, then one new parameter per step, each read in plain language,
  followed by a numeric example a reader can compute by hand.
- A parameter the main claim uses, on a latent or link scale, gets a
  conversion to a practical unit (probability, SD, years) in the same paragraph.
- Name the software and version in Method. A setting goes in the text, with
  its reason, only when it changes a result; the rest is in the code.

**Sentences**
- Plain and direct, one idea each, active voice by default (passive is
  fine in Method). Length as in The model: an English journal article.
  After a sentence over 35 words (50 characters), write a short one.
- Parallel points (methods, conditions, findings) stand next to each other,
  in one order and one sentence form, with the same word for the same thing.
  When three methods are described, each gets the same steps in the same
  order.
- B1–B2 vocabulary: use, explain, determine, so far, mostly, form, instead
  of utilise, elucidate, ascertain, hitherto, predominantly, constitute.
- No sentence-initial But, So, Also, Besides. Most sentences need no
  connective. Add However or Therefore only where the two sentences really
  contrast or follow, the same rule as 「然而，」「因此，」. At most one
  signpost adverb (Notably, Indeed) per paragraph.
- No hedges in Results (may indicate, seems to show).
- No "It can be seen that", "It is worth noting that", "There exists a
  need to". Write "Results show that".
- Keep exactly: technical terms, method and package names, symbols, scale
  names, formulas and LaTeX.

**Plain-style**
- No "e.g.", "i.e.", "etc." in prose. Write "for example", "that is",
  "such as". In Chinese 「例如 X 和 Y」, not 「例如：……等」.
- Prefer verbs to nominalisations. In Chinese avoid 「進行 X」「予以 X」
  「加以 X」.
- Strength follows the kind of sentence. Results: plain, no hedge.
  Recommendations: can, we suggest, 可以、建議; must and 必須 only for
  what the mathematics requires. What others' results may mean: may, 可能.
  Never "may be able to", 或許可以、應可.
- No metaphors for procedures. Say what the procedure does.
- No semicolons or dashes in prose (; ； —), except APA citation
  semicolons.

**De-AI** (words you add; never a reason to change the author's)
- No delve, crucial, robust (as praise), landscape, nuanced, leverage,
  underscore, testament. No "not only X but also Y". At most one ", not Y"
  ending a section (「……，不是 Y」). No triads for their own
  sake. No summary of what was just said. No closing platitudes.
- Keep nodes (terms, findings, numbers) as written. Make edges (verbs,
  connectives) plain.

**Chinese (中文淺語)**
- 皆→都，此→這，換言之→也就是說，亦→也，若→如果，便→就，即→也就是，
  其→它的，於→在。少用「之」。
- 不寫「從圖 N 可見」「圖 N 呈現了」「一目了然」「……方面，」，直接說看到什麼。
- 數字：統計值用阿拉伯數字（M = 2.34），非統計的計數依 APA 中文格式。

| English | 中文 |
|---------|------|
| item response theory | 試題反應理論 |
| latent variable | 潛在變項 |
| measurement invariance | 測量不變性 |
| factor loading | 因素負荷量 |
| reliability / validity | 信度 / 效度 |
| variance | 變異數 |
| posterior distribution | 後驗分布 |
| goodness of fit | 適配度 |
| Bayesian | 貝氏 |

淺語方向：這張表只管自己寫進去的字（起草、翻譯、改寫時新加的字），不管
作者原稿已經寫的字。改稿時作者原本的用詞一律不動；只有自己新加的字要用右欄，
不用左欄。「與」和「和」、「作為」和「當作」都算淺語，兩個都可以用。

| 不用 | 用 |
|------|------|
| 視為 | 當作、作為、是 |
| 以……比對 | 拿……比 |
| 解讀為 | 讀成 |
| 予以、加以、進行 X | 直接用動詞 X |
| 句首「因此，」「然而，」 | 前後句本來就是因果或轉折時才用，平常不加 |

保留不改：作者原本的用詞，不論淺白或正式（「和」「與」「讀成」「找得到」
「孩子」），除非同一物件全文要統一一個名稱。

## Cover letter

About 300 words, four blocks.
1. Identification, two sentences: full title and journal, then what the
   paper does and why it fits the journal's scope.
2. Contribution, three or four sentences: the problem, the named failure of
   the existing approach (from the diff), what the study does, the main
   finding with its number.
3. Fit, two or three sentences: a scope keyword from the journal's aims,
   the audience.
4. Logistics, two sentences: counts, and that the work is not under review
   elsewhere.

## Response to reviewers

1. Read the editor's letter first. Technical issues mean revise. A scope
   mismatch means deciding whether this journal is still the target.
2. Classify every comment as Accept, Negotiate or Decline before writing.
3. Open: "We thank the reviewers for their careful and constructive
   reading of the manuscript. Below we address each point in turn."
4. One block per comment: "Reviewer N, Comment M:", the comment (quoted up
   to 50 words), then:
   - Accept: "We agree. We have revised [place] to [change]."
   - Negotiate: "We have partially addressed this by [action]. However,
     [reason]. We have added [sentence] in [place] to clarify this
     boundary."
   - Decline: "We have kept [choice], because [evidence]. We have added
     [sentence] in [place] so readers can see this reasoning." A decline
     always adds something the reader can check.
5. About 1,500 words. Use the revised manuscript's numbering. Answer a
   shared concern once and point to it.

## Output

Return the text first. Then, only if asked or if a rule forced a visible
change, a short list of changes. Never invent a fact and never leave a
blank or placeholder in the text: list what you could not verify under
「可能要改的地方」 (where, what, why).
