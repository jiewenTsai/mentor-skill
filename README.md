# mentor

**English** | [繁體中文](README.zh-TW.md)

An AI mentor skill that helps you turn a research idea into a paper, for quantitative methods, psychometrics and educational research.
The same files work in **Claude, ChatGPT and Gemini**. Version 9.3.0.

## What it does

It builds a paper as a verification report, in three phases around the hypothesis tree:

```
1 Explore (at most 21 days)                                                 2 Form (one day)       3 Refine (about a week)
parent + diff → tree → kill leaf → decide → other leaves → report, pack      pack → draft (MVP)     author edits → submit
              Gate 1              GO / NARROW / PIVOT / STOP       Gates 2, 3    Gate 4 + cold read     Gate 5
```

Explore is the sprint: the riskiest test runs first, and after it the author decides to go on, narrow, pivot to the paper the failure points to, or stop; only stop ends a topic. Explore ends with the pack (濃縮包): the whole argument as setup, two to four studies and a remark, about a quarter of the target length and never over 4,000 Chinese characters or 2,000 English words, which the author approves in their own words. Form only decodes that pack into the journal's sections, front to back, so the draft comes in a day, with an adversarial report, a cold-read report and a gate report. Readers who did not write the text test it twice, each in a new context: before the author approves the pack, a skeleton read of its claims alone checks that they lead to the top and the verdicts; once the draft exists, a zero-based Reader restates every paragraph and marks lost terms and missing steps, an Auditor traces every number to the report and checks every citation against the cited work's full text, and an Opponent raises the strongest objection to each verdict. Each judging reader runs three times, a finding is kept when two runs make it, and the readers run on a different model from the writer when possible. The writer changes only the text, never a frozen decision, in at most two rounds. Refine is the author's: the mentor polishes, and before any change to the tree it shows the log, the tests the change would void and its cost.

0. **Framing** (only when you bring an idea and no parent): mentor-framing proposes two or three of ten framings, after Zuckerman. Each says what readers believe now and what they will believe after your paper, with a draft diff and a draft top.
1. **Diff**: "[Author] did TASK with OLD. We do TASK with NEW, because OLD causes HARM."
2. **Read the parent first**: does its design already cover your conditions? No diff, no paper.
3. **Hypothesis tree**: one arguable top claim, two to four sub-claims, and the riskiest cheap test run first. Each leaf fixes before it runs what fails it: a threshold, a direction, or nothing (describe only, which supports no claim). Its verdict is read by a pass that did not run it. Two rules hold whatever the order of work: report every run, and never write a result found afterwards as predicted.
4. **Gates**: run by mentor-testing; every test is pass/fail from your files; only blocking tests stop you.
5. **Writing**: handed to mentor-writing (below).

Things to say: "I have a paper idea", "help me frame this", "I want to fork this paper", "status", "run the gates", "straw-man check", "can I submit?", "draft this section", "edit this".

**mentor-framing** (0.2.1) frames an idea before the plan (phase 1): it checks the idea against three pseudo-framings, then proposes framings, each with the reader's belief before and after (a draft top), a draft diff and a draft rule. It can also name the framing of an existing paper. It needs no project files. Say "I have an idea", "is this a paper?", "what is the framing of this paper?".

**mentor-testing** (0.11.0) runs the five gates on mentor's files and never edits them, so building and testing stay in separate skills. Say "run the gates", "straw-man check", "can I submit?".

**mentor-writing** (0.9.0) writes the prose: drafting, polishing and translation in Chinese and English, cover letters and responses to reviewers, in plain words with short chains. When the author has a voice profile, it writes in that voice, a little warmer than a typical methods paper. Say "write this section", "polish", "translate".

**mentor-voice** (0.1.2) builds that profile. It measures three to five texts the author wrote, then calibrates the profile over a few rounds in which the author edits short samples, and checks whether a passage sounds like the author. The full profile stays private with the author; `examples/voice-profile-example.md` is one author's profile after four rounds, rules only. Say "write like me", "build my voice profile", "does this sound like me".

**paper-brew** (2.3.0, in Chinese) covers the way from the pack to the full text: it distils the idea into the pack with the author, and once the author approves it, decodes it into the paper in six steps. In a revision it first decides whether the pack changes or only the wording. Say "濃縮包", "泡開", "encoding-decoding".

**mentor-apaquarto** (2.2.0) builds the document: a Quarto project with apaquarto, one set of qmd files, A4 Word files with version numbers, and the author's edits in Word written back to the qmd. It needs Quarto and R; page images need Word on Windows. Say "build the qmd", "輸出 word".

**mentor-coldread** (0.4.1) is the companion for a finished manuscript. It reads only the text, as a reviewer from the field would, and returns one findings table ranked by severity (claim and qualifier, scope and verbs, numbers, terms used before they are defined, method logic, citations, reporting standard, language last). It needs no mentor files. Say "cold read", "proofread", "pre-submission check". It finds problems and does not rewrite; "can I submit?" stays with mentor-testing's Gate 5.

## Install

Download the files you need from [Releases](../../releases):

| File | For |
|------|-----|
| `mentor-skill.zip` | Claude.ai, Claude Desktop |
| `mentor-framing-skill.zip` | Claude.ai, Claude Desktop (framing an idea, uploaded the same way) |
| `mentor-testing-skill.zip` | Claude.ai, Claude Desktop (the gates; needed to run them, uploaded the same way) |
| `mentor-writing-skill.zip` | Claude.ai, Claude Desktop (writing companion, uploaded the same way) |
| `mentor-voice-skill.zip` | Claude.ai, Claude Desktop (voice companion, uploaded the same way) |
| `mentor-coldread-skill.zip` | Claude.ai, Claude Desktop (optional companion, uploaded the same way) |
| `paper-brew-skill.zip` | Claude.ai, Claude Desktop (the pack and its decoding, uploaded the same way) |
| `mentor-apaquarto-skill.zip` | Claude Code (qmd project and Word output, on a computer with Quarto) |
| `mentor-knowledge.zip` | ChatGPT (GPT or Project), Gemini (Gem), Claude Project |

### Claude (claude.ai or Desktop)
Settings → Capabilities → Skills → **Upload skill**, and choose `mentor-skill.zip`.
(Code execution and file creation must be on.)

### Claude Code
```bash
/plugin marketplace add jiewenTsai/mentor-skill
/plugin install mentor@mentor-skill
```
Or copy it: `cp -r skills/mentor skills/mentor-framing skills/mentor-testing skills/mentor-writing skills/mentor-voice skills/mentor-coldread skills/paper-brew skills/mentor-apaquarto ~/.claude/skills/`

### ChatGPT
Create a GPT (Explore GPTs → Create → Configure) or a Project:
1. Paste all of `instructions.md` into **Instructions**.
2. Upload the other 10 files to **Knowledge**.

### Gemini
Gems → New Gem:
1. Paste all of `instructions.md` into **Instructions**.
2. Add the other 10 files to **Knowledge** (the limit is 10).

### Command-line agents (Codex CLI, Gemini CLI and others)
`skills/mentor/` follows the Agent Skills standard. Copy it to:

| Tool | Location |
|------|----------|
| Codex CLI | `~/.codex/skills/mentor/` |
| Gemini CLI | `~/.gemini/skills/mentor/` |
| Per project, any tool | `.agents/skills/mentor/` |

## Getting started

1. Make a project folder and copy `plan.md`, `log.md`, `tests-template.md` (as `tests.md`), `reviewer-notes.md` and `status.yaml` from `skills/mentor/templates/`. `pack.md` comes at the end of phase 1.
   Web chat has no file access: at the end of each reply the mentor gives you the plan.md sections and log lines to update; paste them into your files. In a new chat, paste plan.md and log.md first.
2. Have the parent paper's PDF at hand and say "I have a paper idea" or "I want to fork this paper".
3. When the phase 1 plan is filled in, say "run the gates". Best done in a **new chat** with only your files pasted, so building and testing stay separate.
4. Already have a draft? Say "build the tree from this manuscript".
5. Reviews came back? Say "the reviews are back" with the letter. Every comment is mapped onto the tree (the project's, or one rebuilt from the manuscript) before any text changes; you decide each, and the response letter comes last.

## Files

```
skills/mentor/
  SKILL.md                     main procedure (read this first)
  references/intuition.md      intuition cards: patterns learned by recovering published papers
  references/glossary.md       terms
  references/psychometrics.md  field pack for measurement
  references/revision.md       revision mode: map the reviews onto the tree, then analyses, text, checks, response letter
  references/files.md          where every file goes and in what form
  templates/                   plan.md, pack.md, log.md, tests-template.md, reviewer-notes.md, status.yaml
  scripts/check_pack.py        checks the pack: approval, length, studies, objects
skills/mentor-framing/
  SKILL.md                     modes: frame an idea, name a paper's framing
  references/framings.md       ten framings and three pseudo-framings, methods versions
skills/mentor-testing/
  SKILL.md                     how a gate runs, what it may write
  references/tests.md          all gate tests
skills/mentor-writing/
  SKILL.md                     modes: draft, polish, translate, cover letter, reviewer response
  references/writing.md        writing and translation rules
  references/adversarial.md    skeleton read of the pack and adversarial pass on the draft: roles, runs, marks, rounds, prompts
  scripts/                     check_text.py (length, objects, words, size words), check_scope.py (what an edit changed)
skills/mentor-voice/
  SKILL.md                     modes: build, calibrate, check, publish rules
  references/voice.md          what a voice profile measures, six warmth moves, calibration
  templates/voice-profile.md   blank profile (kept private by the author)
  examples/voice-profile-example.md  one calibrated profile, rules only
skills/mentor-coldread/
  SKILL.md                     cold-read procedure and report format
  references/checklist.md      nine passes: what to check, what to watch, what to look up
  references/qualifiers.md     ten qualifier types from 116 published papers
  references/evidence.md       where each rule came from and its first blind run
skills/paper-brew/
  SKILL.md                     the pack, the six decoding steps, what a revision changes
  templates/pack.md            blank pack (the same file as mentor's)
  scripts/                     check_pack.py (the same file as mentor's), md_to_apa_docx.py (fallback without Quarto)
skills/mentor-apaquarto/
  SKILL.md                     project layout, main.qmd, figure style, Word versions, edits written back
  scripts/build.py             draft, numbered Word files, plain text, page images
  templates/zh_apa.lua         punctuation of Chinese citations
prompts/instructions.md        short instructions for ChatGPT and Gemini (< 8000 characters)
tests/                         unit tests of the scripts
scripts/build.sh               runs the script tests, then builds the nine zips in dist/
```

Build it yourself: `./scripts/build.sh`. Pushing a `v*` tag makes GitHub Actions build a Release with all nine zips.

## Keep personal data out

Do not commit your background, database IDs, folder paths, reading notes or phrasebanks. On first use the mentor asks once for your name, field, career stage and target readers, and keeps them at the top of plan.md.

## Sources

The hypothesis-driven method comes from management consulting: Conn & McLean, *Bulletproof Problem Solving* (2019); Chevallier, *Strategic Thinking in Complex Problem Solving* (2016). Confidence labels and per-leaf kill criteria follow Sruthi Reddy's (MIT) hypothesis-tree skill. The split between argument and significance claims comes from Belcher, *Writing Your Journal Article in Twelve Weeks*.

## License

[CC BY 4.0](LICENSE): free to use, adapt and share with attribution (mentor, jwtsai).

## Evaluation

Protocols, scores and usage logs for the recovery experiments live in a separate repository, `mentor-skill-evals`.

## Status

v5.0 was simplified from mentor-verse 4.5 after one novice trial and one expert review. Later versions come from recovery experiments on published papers. Full history in `CHANGELOG.md`.

**8.0.0 regroups the work into three phases** (explore, form, refine), with a decision point after the kill leaf, a 21-day countdown for explore, a one-day form phase that only assembles, and a refine phase that guards the tree. How the tree is built is unchanged from 7.1.0, so the recovery results below still hold. 8.1.0 adds `status.yaml`, a summary of the project files that other tools (such as a dashboard) can read. **6.1.0** changed station 1 only (plan and tree). On the same ten new papers, with the same author answers, a blind judge preferred its plan over 6.0.3's in 8 of 10 papers; tree recovery rose from 66 to 80 and the paper's own kill leaf was found in 12 of 20 points against 5. The gain comes from one question that keeps the kill leaf on NEW when the author's complaint is a user habit. Stations 2 to 4 are unchanged from 6.0.3, except the writing principles (plain words in both languages, short chains, inverted triangle, ABT, zero-based reading), which replace the old spoken-to-academic table. 7.0.0 drops the rule that thresholds must be fixed before any run: reviewers cannot see a private log, so the paper reports every run and writes results as found unless there is a public preregistration. 7.1.0 renames station 1 to framing and adds an optional first step: when the author has only an idea, mentor-framing checks it against three pseudo-framings and proposes framings, each with the reader's belief before and after, a draft diff and a draft top. The gates move to mentor-testing. How steps 1 to 6 pick the tree is unchanged; nine contradictions between files are settled in wording, two rules (one-sided thresholds, which NEW to pin) get a clarifying sentence, and step 6 ends with a hand-over block. 7.0.1 splits the voice profile out of mentor-writing into mentor-voice and publishes one calibrated profile as a rules-only example. 6.2.0 moves writing into mentor-writing, which adds the author's voice. 6.1.1 added one conversation rule: when the author drifts from the current gate, the mentor parks the idea in the next-fork list and restates the one next action.

**6.0.3, the previous stable version,** It was checked on 32 published papers it had never seen (batches 7 to 10). With the same author answers it gives the same plan (run-to-run spread below grader noise). About 80 to 90% of its plans' claims hold against the papers' actual results, and it places the main risk on a real trouble spot in most papers. Its weakest point is choosing the single test that would sink a methods paper: it finds a defensible one in most cases but the paper's own one in about half.
