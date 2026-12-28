# mentor

**English** | [繁體中文](README.zh-TW.md)

AI skills that help you turn a research idea into a paper, for quantitative methods, psychometrics and educational research, in Chinese and English. They run in Claude; a shorter set of instructions for ChatGPT and Gemini is included but has not been tested there. Version 26.0.1.

## How it works

Writing a paper is treated as encoding and decoding:

```
idea → plan → runs → report  →  pack (濃縮包)  →  full text  →  check  →  submit
                       encode         ↑         decode
                             the author approves
                           (the only fixed stop)
```

The **pack** is the whole paper in short: setup, two to four studies, remark, in about a quarter of the length of the full text (at most 4,000 Chinese characters or 2,000 English words). It is written as points: each one whole claim, with its reasons, conditions and contrary results one level below. Only the abstract is a paragraph. Two tables open it. One gives each research question, its answer and the section that answers it. The other lists every heading with its figures, tables and formulas. The author approves the pack in their own words. Decoding then keeps its questions, headings, claims, conditions and numbers, and spends the extra length on explaining.

| Skill | Does | Say |
|---|---|---|
| **mentor** | from an idea to the pack: one parent paper and one difference, claims and tests, reading the results, encoding | "I have an idea", "is this a paper?", 寫濃縮包, 進度 |
| **mentor-writing** | from the pack to the full text; editing, translation, Word through Quarto and apaquarto, answers to reviewers, submission | 泡開, 潤稿, 翻譯, 輸出 word, "polish", "translate" |
| **mentor-coldread** | checks a finished text and lists the problems: one reader traces numbers and citations to their sources, the other reads the text alone, like a reviewer | 冷讀, 校稿, "can I submit?" |
| **mentor-voice** | builds, calibrates and checks an author's voice profile, so that the prose sounds like the author | 寫得像我, 建立文風檔, "calibrate my voice" |

The four skills share one version number. Its first part is the year: 26.x.x in 2026, and the next major version in 2027 starts at 27.0.0.

You can start anywhere: with an idea, results, a manuscript or one paragraph.

Your voice profile stays with you. `skills/mentor-voice/examples/voice-profile-example.md` shows what one looks like: rules only, with invented examples.

## Install

Download from [Releases](../../releases), or build the files yourself with `./scripts/build.sh`. A release may be older than this page; it lists its own files.

| File | For |
|------|-----|
| `mentor-skill.zip`, `mentor-writing-skill.zip`, `mentor-coldread-skill.zip`, `mentor-voice-skill.zip` | Claude.ai, Claude Desktop: Settings → Capabilities → Skills → Upload skill, one at a time (code execution and file creation must be on) |
| `mentor-knowledge.zip` | ChatGPT (GPT or Project), Gemini (Gem), Claude Project: paste `instructions.md` into the instructions and add the other 9 files as knowledge |

Claude Code:

```bash
/plugin marketplace add jiewenTsai/mentor-skill
/plugin install mentor@mentor-skill
```

Or copy the folders: `cp -r skills/* ~/.claude/skills/`. Other command-line agents that follow the Agent Skills standard read the same folders, for example from `~/.codex/skills/` or `~/.gemini/skills/`.

**Coming from 9.x** (26.0.0 is the version after 9.4.0): remove mentor-framing, mentor-testing, paper-brew and mentor-apaquarto. Their work is now in the skills above, and leaving them installed gives two sets of rules. The last version with all eight is commit `66cf087`.

Word output needs [Quarto](https://quarto.org), R and the [apaquarto](https://github.com/wjschne/apaquarto) extension. Page images need Word on Windows, or LibreOffice and pdftoppm on other systems. The scripts use only the Python standard library.

## Files

```
skills/mentor/
  SKILL.md                      think, plan, run and read, encode
  references/first-test.md      choosing and designing the deciding test
  references/framings.md        framings for an idea that is still open
  templates/                    plan.md, pack.md
skills/mentor-writing/
  SKILL.md                      decode, edit, translate, rules for prose
  references/sections.md        what each section does, abstracts, headings
  references/revision.md        Word edits handed back, reviewers, submission
  references/output.md          Quarto project, figures, tables, Word
  scripts/                      build.py (Word, plain text, page images), check_text.py (length, questions,
                                headings, objects, words), check_scope.py (what an edit changed)
  templates/                    main_zh.qmd, main_en.qmd, _figtbl.qmd, zh_apa.lua (Chinese citation punctuation)
skills/mentor-coldread/         SKILL.md, references/checklist.md
skills/mentor-voice/            SKILL.md, references/voice.md, a blank profile, one example
prompts/instructions.md         short instructions for ChatGPT and Gemini (under 8,000 characters)
tests/                          tests of the scripts
scripts/build.sh                runs the tests and builds the five zips in dist/
```

Headings are numbered 1., 1.1, 1.1.1 by Quarto in both languages (`number-sections` in `main_zh.qmd` and `main_en.qmd`).

## What has been tested

- The pack and the decoding were tried on invented studies in Chinese and English, and graded by other AI models. In the last round against 9.4.0 (two studies, 18 papers), the draft of this version was preferred in 14 of 18 rankings and kept about the same share of the planned claims (91 to 94 per cent).
- In the same round, a plain instruction to write a pack of a quarter of the length and expand it, with no skill, was preferred to the draft in 16 of 18 rankings.
- The smoothing pass was added after that. In a smaller round (two studies, four packs) it made the prose better than before in 10 of 12 rankings, but the plain instruction still ranked first overall (mean rank 1.9 against 2.6 of 5).
- Packs in points (from 26.0.1) were compared with packs in short paragraphs (26.0.0) on two studies, eight papers. Points kept slightly more of the planned claims (95 against 90 per cent) and led to fewer unsupported statements (7 against 12). The model graders preferred the papers from paragraphs in 15 of 24 comparisons; one person who read one pair blind found them about equal, with slightly better prose from points.
- A nearly final version of the rules was run from pack to Word on one paper in each language. Small corrections made after that were not run again, except the Word output.
- The graders were models, the studies few and invented. Read the prose yourself.
- The recovery experiments on published papers described in `CHANGELOG.md` were run on earlier versions, not on this one.

## Keep personal data out

Do not commit your background, database IDs, folder paths, reading notes, phrasebanks or your own voice profile.

## Sources

The hypothesis-driven method comes from management consulting: Conn & McLean, *Bulletproof Problem Solving* (2019); Chevallier, *Strategic Thinking in Complex Problem Solving* (2016). The framings follow Zuckerman. The split between argument and significance claims comes from Belcher, *Writing Your Journal Article in Twelve Weeks*.

## License

[CC BY 4.0](LICENSE): free to use, adapt and share with attribution (mentor, jwtsai). History in `CHANGELOG.md`.
