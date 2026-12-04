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
3. **倒三角 Inverted triangle.** Point first, then evidence, then detail
   and limits, at every level: section, paragraph, sentence. A reader who
   stops after the first sentence has the point.
4. **ABT.** Introduction and Discussion run AND, BUT, THEREFORE. Method
   and Results run AND, AND, AND (see Generating a paragraph).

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
- **Draft.** From plan.md dots, a report, a YES/AND/BUT/THEREFORE scaffold
  or bullets. If plan.md exists, read its template profile and pyramid
  first and stay within 20 percent of each section's budget. Each paragraph
  opens with its dot word for word and uses only its dash as evidence. Do
  not change a pyramid node. If one seems wrong, say which and why, and
  keep writing under it.
- **Cover letter** and **Response to reviewers**: see below.

## Pyramid (built at the end of phase 1)

| Hypothesis tree | Paper |
|-----------------|-------|
| Top with its verdict | Answer (abstract's last sentence, first paragraph of the discussion) |
| HARM | Complication of the introduction |
| Design block, replication of the parent | Method, opening Results |
| Empirical sub-claim | A Results heading, one sub-heading per leaf when it has several |
| Logical sub-claim | A theory or model heading |
| The rule and supporting purposes | Discussion headings |
| Failed or inconclusive leaves | Limitations |

### Headings follow the tree

One heading level per tree level, so a reader who knows the tree knows
the headings, and the other way round.

| Level | What it is | Id (not printed) |
|-------|------------|------------------|
| `#` | A section of the template, in its order (Introduction, Theory, Method, Results, Discussion, Appendix). Not a tree node | none |
| `##` under Theory or Results | One per sub-claim, in tree order: logical ones under Theory, empirical ones under Results | `{#claim-2}` |
| `###` under a sub-claim | One per leaf, in tree order, only when the sub-claim shows two or more leaves in the body. A sub-claim with one leaf has no `###` | `{#leaf-2a}` |
| `##` under Method | One per study or design block | none |
| `##` under Discussion | Conclusion (the top), recommendation (the rule), limitations | `{#top}`, `{#rule}`, `{#limits}` |

- Several studies: Method has one heading per study. Results still follow
  the sub-claims; a leaf heading names its study when that helps
  (「研究一：…」).
- No heading under Theory or Results without an id. What no leaf needs
  goes to the appendix.
- A dropped leaf has no Results heading. It is reported under
  Limitations or in an appendix section that keeps its `{#leaf-1b}`.
- The label is the topic: a short noun phrase, at most about 20 Chinese
  characters or 8 English words, with no comma clause. The verdict is the
  first sentence under it, never the heading. No two headings share a
  phrase.
- Numbering (壹、一、（一）, 1, 1.1) is the template's; it is not part
  of the label.
- Each lowest heading carries at most one figure or table of the body.
  Appendix objects do not count.
- A `#` section with no paragraph before its first `##` has no verdict of
  its own: write「—」in the pyramid table, never a copy of the first
  `##`'s sentence.
- The pyramid table has one row per heading and one per object. Level is
  1, 2, 3, para or object. The last column holds one node: TOP, a
  sub-claim number, a leaf id, design, rule, limits or HARM. treehouse
  checks the draft's headings against the tree and this table.
- Theory is derived backwards from the leaves. What no leaf needs goes to
  a handout or appendix.
- Check: the Results verdicts alone say whether the top holds.
- The citable rule appears in the same words in the title or subtitle, the
  last sentence of the abstract, the first paragraph of the discussion and
  the conclusion. The parent is named in the first paragraph.
- Hinge sentences belong to the author: the diff, the complication, each
  verdict, the limitations. Offer options and record the choice.

## Generating a paragraph

Write from the reader's page, one sentence after the next.
1. Write the paragraph's one claim.
2. List the objects it needs: terms, models, numbers, citations, and the
   one alternative rejected, if it is a choice. Only these appear.
3. List the steps from the previous sentence to the claim. One step per
   sentence. No step skipped, no object added.

Structures:
- **AAA** for Theory, Method, Results: YES (topic sentence), AND, AND, AND
  (link to the next formula or table). No contrasting clause.
- **ABT** for Introduction and Discussion: YES (context), AND (prior
  work), BUT (the specific gap or problem), THEREFORE (what this study
  does). In the Discussion: what was done, comparison with prior work,
  limitations, recommendations.

## Rules (every mode)

**Structure**
- The first sentences of consecutive paragraphs, read alone, form the
  argument of the part. No label openers ("信度方面", "X is as follows").
- Each paragraph can be read alone: terms defined in the same section, its
  own claim stated inside it.
- Claim and evidence in the same or the next paragraph. Core evidence is
  never only "see Appendix X".
- Refer across paragraphs only to objects (equation, figure, table,
  appendix code), never to a text location: 「如前所述」「上述」
  「第 X 節」, "as noted above", "see Section 2". Restate instead. The
  roadmap paragraph at the end of the introduction is exempt.
- The BUT of an introduction is one or two sentences and names a specific
  failure, never "limited research has addressed".
- After a formula, the first sentence interprets it.
- Every citation is paired with a specific finding.
- Limitations: one statement and one consequence each.

**Model ladder**
- Present models step by step: the traditional model first with its
  limits, then one new parameter per step, each read in plain language,
  followed by a numeric example a reader can compute by hand.
- Every parameter on a latent or link scale gets a conversion to a
  practical unit (probability, SD, years) in the same paragraph.
- Name software functions and arguments inline with the reason for each
  setting.

**Sentences**
- Plain and direct, one idea each, active voice by default (passive is
  fine in Method). Average 15 to 20 words. After a sentence over 30 words,
  write one under 15.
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
- Graded modals: must, need, can. Never "may be able to". In Chinese
  必須、需要、可以, not 或許可以、應可.
- No metaphors for procedures. Say what the procedure does.
- No semicolons or dashes in prose (; ； —), except APA citation
  semicolons.

**De-AI**
- No delve, crucial, robust (as praise), landscape, nuanced, leverage,
  underscore, testament. No "not only X but also Y". No triads for their own
  sake. No summary of what was just said. No closing platitudes.
- Keep nodes (terms, findings, numbers) as written. Make edges (verbs,
  connectives) plain.

**Chinese (中文淺語)**
- 皆→都，此→這，換言之→也就是說，亦→也，若→如果，便→就，即→也就是，
  其→它的，於→在。少用「之」。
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
