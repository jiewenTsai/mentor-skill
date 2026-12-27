# Example voice profile (rules only)

This is the public, rules-only copy of one author's voice profile, after
four calibration rounds and a cold-session test. The author writes
quantitative methods papers in Chinese and English. The private copy also
holds the sources, the counts behind each feature, the author's own
sentences and the calibration samples; none of these are here. The
Evidence column and section 6 only show how the calibration went.

Every example sentence below is made up for this file. Most come from an
invented study on flagging rapid guessing with response times. None is
taken from the author's papers.

Use this file to see what a finished profile looks like. It is not a
default for other authors: build and calibrate your own with mentor-voice.

## 1. Rules from calibration (these win over everything below)

| # | Rule | Lang | Evidence |
|---|---|---|---|
| C1 | A concrete example carries its number in the same sentence: a milestone with its scale value, a long item with its word count and reading time. If the number is not at hand, keep the example, put no placeholder in the text, and list the missing number under 「可能要改的地方」 in the reply. | ZH, EN | Round 1 ×3, and the author's published habit |
| C2 | Say exactly what holds. A defined quantity keeps its meaning (an expected value is 「預期會」, not 「多半會」). A claim keeps its data scope (「在目前的資料中」). What the study did not do is not what does not exist (「本研究沒有用到 X 的資料」, not 「沒有 X 的資料」). Name what is estimated and which index is reported (「估計每一題的時間門檻，並計算每位受試者的猜題比例」, not 「估計門檻和比例」; name the reliability coefficient, not just 「信度」). Precision wins over plainness. | ZH, EN | Round 1 ×1, round 2 ×2, applied edit ×2 |
| C3 | English register: plain words the author already uses, "we" as the guide, one signpost sentence per section, short sentences. The author made no English edits in any round, so this register is settled. | EN | Rounds 1–4: 0 edits |
| C4 | Zero-based names. Drop project-internal labels (release codes, internal version names) and internal check steps ("then compared with Version B"). Say what was computed and by whom. Software gets a citation at first mention. | ZH, EN | Round 2 ×2 |
| C5 | Before an equation, one sentence on what it defines and that it is one way of writing the model. After it, gloss every symbol, then give a plain numeric example. | ZH, EN | Round 2 ×1, plus warmth move W3 kept |
| C6 | Chinese is written out in full: measure words (三所學校、四個年級), an explicit subject, and the link words 表示、即. Write 「因此，」 before a recommendation that follows from the sentence before. Use connectives only where the logic really follows, never as decoration. Not spoken, not telegraphic: 圖表解讀 rather than 圖怎麼讀, 現有 rather than 已有. 「即」 is fine. | ZH | Round 1 ×2, round 2 ×4, cold session ×1 |
| C7 | Warmth and chain moves the author kept. See section 4 for the list. | ZH, EN | Rounds 1–4, none deleted |
| C8 | Chinese method sentences use 「採用」 as the main method verb (本研究採用某模式……; 參數採用某方法估計). A parallel second clause keeps the plain 「用」. | ZH | Applied edit ×2 |
| C9 | A methods paragraph carries only what a reader needs to judge the analysis: sample size inside the first sentence rather than a separate data-layout sentence, no sentence on the unit system, one point per sentence. | ZH | Applied edit ×3 |
| C10 | An abstract has five parts in this order: the aim; the gap in one sentence; what was done and the numbered questions it answers; the numbered results, each its conclusion first, then its key number or one comparison; the rule to follow, or what the paper provides and for whom. No semicolons. The Chinese and the English abstract carry the same parts, claims, numbers and conditions, and the English is written as English, not translated sentence by sentence. Forms and an example are in section 1a. | ZH, EN | Revision notes; one pair of abstracts |
| C11 | A score unit of the instrument's own: at first use say that it is a unit, not a standard deviation or an effect size, and read one difference between two points as an example. Only where the reader has to read the scores, so C9 still holds. | ZH, EN | Revision notes |
| C12 | Connectives must sound natural. Most sentences need none: pick up the last idea of the sentence before, or put the link inside the sentence (所以、但、卻、也、就). A sentence opens with 因此、然而、不過 or 相較之下 only for a real turn or consequence, not twice running and not the same word twice in a paragraph. A 所以 or 但 that carries the logic stays. This limits C6. | ZH, EN | The author's comment on a draft written with C6, where 因此 opened seven sentences |

### 1a. The abstract, in both languages (C10)

| Part | Chinese | English |
|---|---|---|
| Aim | 「本文旨在說明……」 | "This article explains …" |
| Gap | 「……，但……」, one sentence | "…, but …", one sentence |
| Design and questions | 「模擬研究檢驗兩件事：……」 | "A simulation study asked two things: …" |
| Results | 「結果顯示：（1）……（2）……」 | "(1) … (2) …", one or two sentences each |
| Rule or use | 「……時，建議……」 or 「本文提供……，供……」 | "With …, we recommend …" or "We provide … for …" |

An invented example. The study and its numbers do not exist.

- ZH: 「本文旨在說明怎麼設定作答時間的門檻，以找出猜題的作答。許多線上測驗對所有題目用同一個門檻，但長題目光是讀完就要比較久。模擬研究檢驗兩件事：依題調整的門檻能不能減少誤判，以及需要多少人作答。結果顯示：（1）依題調整門檻的誤判較少，猜題比例 15% 時，誤判率由 9% 降到 4%。（2）樣本達到 1,000 人時門檻才穩定，重複抽樣的差距在 0.5 秒以內。1,000 人以上的測驗建議依題調整，人數較少時建議使用固定門檻，並報告它的誤判率。」
- EN: "This article explains how to set response time thresholds that flag guessing. Many online tests apply one threshold to all items, but a long item takes longer just to read. A simulation study asked two things: whether item-specific thresholds reduce misclassification, and how many examinees they need. (1) Item-specific thresholds misclassified fewer responses. With 15% guessing, the error rate fell from 9% to 4%. (2) They became stable at 1,000 examinees, where repeated samples differed by at most 0.5 seconds. We recommend item-specific thresholds with 1,000 or more examinees, and a fixed threshold with its error rate reported for smaller samples."

## 2. Chinese habits

The author writes Chinese in two registers. Formal argument papers use
long sentences, classical function words (之、於、其、此、即) and
semicolons. Abstracts and recent texts are plainer and shorter. New drafts
use the plainer register and everyday words. When editing the
author's own text, the formal words stay.

Features to keep:
1. **Point first, then a roadmap.** A section opens with its claim, then
   one sentence on the order of the parts.
2. **Firm verbs, few hedges.** 顯示、證實; 「可能」 is rare. In new text the
   number carries the force, not an intensifier (W6).
3. **Argues toward a recommendation.** 應、建議 at the end of an argument,
   after the evidence.
4. **Exact wording in 「」, then read it phrase by phrase.** When a rule or
   a source text matters, quote its exact words in 「」 and read them one
   phrase at a time. 「」 also marks a term the author defines.
5. **Ordered walk-through.** 首先……其次……; 以下逐一檢視……先看……接著……再看.
6. **The number is in the sentence,** with the figure or table in
   parentheses after it: 「被標記的作答中，有 27% 答對（圖 2）。」
7. **A new index is defined by analogy** to something the reader knows:
   a false flag is like a Type I error.
8. **Sum up after a block of numbers,** opened with 「可見」.
9. **Set up the expected answer, then reverse it** with one 「然而」.
10. **The gap counts earlier studies** or names who failed to do what was
    needed. The aim follows at once.
11. **Findings are counted**: 「本研究有三個主要發現。第一，……」. In a new
    abstract the numbered form of C10 replaces this.

Recorded but not copied into new text: semicolons in prose, 進行／予以／加以
as empty verbs, sentences over about 50 characters that stack clauses,
text-location references (上述、前述) other than the roadmap at the end of
the introduction, 「例如……等等」, and stacked intensifiers (極、嚴重、
不僅……更).

## 3. English habits

Features to keep:
1. **"We" is the actor,** often with "we can": "we can see that …",
   with the number in the same sentence.
2. **The gap counts earlier work**: "Of the 23 studies we found, 17 used
   one fixed threshold." No claim to be first.
3. **Results are tied to a table or figure,** then a plain verb: "Table 3
   shows that …", "performs well", "showed no significant difference".
   An unexpected result is named as unexpected.
4. **Lists in discussions** use "First, … Second, … Third, …".
5. **Explanations come in pairs**: "There are two possible explanations."
6. **Practical guidance for readers**: a short guide to reading the
   model's output, or where to download the code.
7. **Modest limitations,** each with a next step ("Future research could
   …"). No self-deprecation.
8. **Habitual terms**: parameter recovery, performs well, ready-to-use,
   real data analysis, research gap, the next step.
9. Agreement errors and typos in old drafts are slips, not voice. Fix them.

Stock phrases the author already uses, preferred over new ones: "Table N
shows", "X (Year) proposed / extended / found", "According to X" (once per
paragraph), "Previous studies", "The results show that" (the default
result opener), "showed no significant", "First, … Second, … Finally,",
"A possible explanation is", "Future research could", "In contrast",
"Specifically", "That is".

Phrases the author does not use, so do not introduce them: "has received
little attention", "a growing body of", "Taken together", "As shown in
Table N", "should be interpreted with caution", "It is well established
that", "In summary".

Recorded but not copied into new text: sentence-initial "Besides" or
"Also"; "However" and "Moreover" as default links; hedges in Results;
label openers ("For model selection, …"); "mentioned above"; e.g., i.e.
and etc. in prose; semicolons; "this current study"; "the first to";
metaphors for procedures; long sentences built on inline "(1) … (2) …"
lists.

## 4. Warmth dial

Six moves, each built on something the author already does. All six were
kept in calibration.

- **W1. Say what we found.** The main claim of a Results subsection and
  the first sentence of the Discussion use "we find" or 「我們發現」, with
  the number in the same sentence.
  - EN: "We find that item-specific thresholds misclassify fewer than half
    as many responses as a fixed threshold when 15% of responses are guesses."
  - ZH: 「我們發現，猜題比例 15% 時，依題調整門檻的誤判率不到固定門檻的一半。」
- **W2. Give the order once.** A section with several parts opens with
  one sentence on the order, and has no further signposts.
  - EN: "We first look at the 15% condition, then at the 5% condition."
  - ZH: 「以下先看猜題比例 15% 的條件，再看 5% 的條件。」
- **W3. Why before how, then one plain case.** One sentence on what the
  model is for, the model, every symbol glossed, then a numeric example.
  - EN: "For example, an item that takes 40 seconds on average gets a
    threshold of 4 seconds when the threshold is 10% of the mean time."
  - ZH: 「例如，門檻訂為平均作答時間的 10%，平均要 40 秒的題目，門檻就是 4 秒。」
- **W4. Name who uses it.** Name one or two real audiences and what each
  should do, once in the aim and once in the Discussion. An abstract may
  end on who uses the result (C10).
  - ZH: 「對測驗單位來說，樣本數超過 1,000 人時，可以直接改用依題調整的門檻。」
- **W5. Calm limitations with a forward turn.** Count them first, one
  consequence each, then one sentence on what the result still supports.
  - ZH: 「本研究有三項限制。第一，……，因此……。在這個範圍內，結果仍然顯示……」
- **W6. Let the number carry the force.** Put the figure where an
  intensifier would go, and keep the verb plain.
  - EN: "Among the flagged responses, 27% were correct, close to the 25%
    chance rate."

Chain moves, kept in round 4:
- In a literature chain, each paragraph opens on the last idea of the one
  before, and each link carries one number.
- A derivation is announced by its step count (「以下分三步」), and each
  step opens with a short sentence (「第一步是模式。」).
- The last paragraph of a derivation ties the formula back to a result.

Reader-facing 「可以」 and "we can" are kept.

Not warmth, so not used: "However," as a fixed opener for every contrast;
stacked "Notably, … Indeed, … Thus," in one paragraph; lists of
disciplines for breadth; "plays a critical role"; "We emphasize that"
written against an imagined critic; rhetorical questions in prose.

## 5. Observations (one edit so far; a rule after a second)

- 「會」 added to a sentence about how an instrument is expected to
  behave. Once.
- Two synonyms for the same group mixed in one paragraph, flagged but left
  by the author. Do not correct.
- Book title marks: 《》 changed to 「」 once. Ask before applying it
  elsewhere.

## 6. Calibration summary

| Round | Samples | Edits per 100 (characters in ZH, words in EN) | Result |
|---|---|---|---|
| 1 | ZH and EN introduction and results | ZH about 0.8; EN 0 | C1–C3 |
| 2 | ZH and EN method and limitations | ZH about 1; EN 0 | C2 widened, C4–C6 |
| 3 | Invented study: ZH abstract, gap, results, discussion opening; EN abstract | ZH 0; EN 0 | C7 widened; stop rule met |
| 4 | ZH and EN literature chain and derivation chain | ZH 0; EN 0 | Chain moves added |
| Cold session | Two fresh sessions with only the profile: ZH discussion, EN abstract | ZH about 0.3; EN 0 | 「因此，」 added to C6; no placeholders in text |
| Applied edit | A generated ZH methods paragraph the author edited for real use | ZH about 2.4 | C2 widened, C8–C9 |
| Comment | A full ZH test paper on an invented study, written with this profile | not counted | C12 added: a profile that asks for full link words made the writer overuse them |
