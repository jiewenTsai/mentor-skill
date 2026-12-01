# mentor

**English** | [繁體中文](README.zh-TW.md)

An AI mentor skill that helps you turn a research idea into a paper, for quantitative methods, psychometrics and educational research.
The same files work in **Claude, ChatGPT and Gemini**. Version 6.0.3.

## What it does

It builds a paper as a verification report:

```
parent paper + diff  →  hypothesis tree (kill thresholds before data)  →  frozen report  →  pyramid outline  →  prose  →  submit
       Gate 1                          Gate 2                                  Gate 3            Gate 4         Gate 5
```

1. **Diff**: "[Author] did TASK with OLD. We do TASK with NEW, because OLD causes HARM."
2. **Read the parent first**: does its design already cover your conditions? No diff, no paper.
3. **Hypothesis tree**: one arguable top claim, two to four sub-claims, and a kill threshold for every leaf, written before any analysis.
4. **Gates**: every test is pass/fail from your files; only blocking tests stop you.
5. **Writing**: academic writing in Chinese and English, translation, editing, cover letters and responses to reviewers.

Things to say: "I have a paper idea", "I want to fork this paper", "status", "run the gates", "straw-man check", "can I submit?", "draft this section", "edit this".

## Install

Download two files from [Releases](../../releases):

| File | For |
|------|-----|
| `mentor-skill.zip` | Claude.ai, Claude Desktop |
| `mentor-knowledge.zip` | ChatGPT (GPT or Project), Gemini (Gem), Claude Project |

### Claude (claude.ai or Desktop)
Settings → Capabilities → Skills → **Upload skill**, and choose `mentor-skill.zip`.
(Code execution and file creation must be on.)

### Claude Code
```bash
/plugin marketplace add jiewenTsai/mentor-skill
/plugin install mentor@mentor-skill
```
Or copy it: `cp -r skills/mentor ~/.claude/skills/`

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

1. Make a project folder and copy `plan.md`, `log.md` and `tests.md` from `skills/mentor/templates/`.
   Web chat has no file access: at the end of each reply the mentor gives you the plan.md sections and log lines to update; paste them into your files. In a new chat, paste plan.md and log.md first.
2. Have the parent paper's PDF at hand and say "I have a paper idea" or "I want to fork this paper".
3. When station 1 is filled in, say "run the gates". Best done in a **new chat** with only your files pasted, so building and testing stay separate.
4. Already have a draft? Say "run the gates on this draft".

## Files

```
skills/mentor/
  SKILL.md                     main procedure (read this first)
  references/intuition.md      intuition cards: patterns learned by recovering published papers
  references/tests.md          all gate tests
  references/writing.md        writing and translation rules
  references/glossary.md       terms
  references/psychometrics.md  field pack for measurement
  templates/                   plan.md, log.md, tests.md, reviewer-notes.md
prompts/instructions.md        short instructions for ChatGPT and Gemini (< 8000 characters)
scripts/build.sh               builds the two zips in dist/
```

Build it yourself: `./scripts/build.sh`. Pushing a `v*` tag makes GitHub Actions build a Release with both zips.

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

**6.0.3 is the current stable version.** It was checked on 36 published papers it had never seen (batches 7 to 10). With the same author answers it gives the same plan (run-to-run spread below grader noise). About 70 to 90% of its plans' claims hold against the papers' actual results, and it places the main risk on a real trouble spot in most papers. Its weakest point is choosing the single test that would sink a methods paper: it finds a defensible one in most cases but the paper's own one in about half.
