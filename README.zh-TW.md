# mentor

[English](README.md) | **繁體中文**

一組幫你把研究構想做成論文的 AI skill，適用於計量方法、心理計量與教育研究，中英文都可以寫。在 Claude 上使用。另附給 ChatGPT 和 Gemini 的較短指令，但還沒有在那兩個平台上測過。版本 26.0.1。

## 它怎麼做

寫論文分成兩段：先濃縮（encoding），再泡開（decoding）。

```
想法 → 計畫 → 跑分析 → 報告  →  濃縮包  →  全文  →  檢查  →  投稿
                         濃縮       ↑      泡開
                                作者核准
                            （唯一固定要停的地方）
```

**濃縮包**是整篇論文的短版，依序是 setup、2 到 4 個 studies 和 remark，長度約為全文的四分之一（中文最多 4,000 字，英文最多 2,000 詞）。內容用列點寫：一點是一個完整的主張，理由、條件和不一致的結果寫在下一層，只有摘要寫成一段。最前面有兩張表：一張寫每個研究問題、答案，以及在哪一節回答；另一張列出每個標題，和那一節的圖、表、公式。作者用自己的話核准以後才泡開。泡開時問題、標題、主張、條件和數字都不變，多出來的篇幅用來解釋。

| Skill | 做什麼 | 可以這樣說 |
|---|---|---|
| **mentor** | 從想法到濃縮包：一篇母論文和一個差異、主張與檢驗、讀結果、寫濃縮包 | 我有一個想法、這算一篇論文嗎、寫濃縮包、進度 |
| **mentor-writing** | 從濃縮包到全文；也做潤稿、翻譯、用 Quarto 和 apaquarto 輸出 Word、回覆審稿意見、投稿 | 泡開、寫這一節、潤稿、翻譯、輸出 word |
| **mentor-coldread** | 檢查寫好的稿子，只列問題、不改稿：一位讀者把數字和引用追回來源，另一位像審稿人一樣只讀稿子 | 冷讀、校稿、可以投了嗎 |
| **mentor-voice** | 建立、校準、檢查作者的文風檔，讓文字讀起來像作者寫的 | 寫得像我、建立文風檔、這段像不像我 |

四個 skill 用同一個版本號，第一碼是年份：2026 年是 26.x.x，2027 年的大改版從 27.0.0 開始。

從哪裡開始都可以：一個想法、一批結果、一份稿子，或只有一段文字。

文風檔留在你自己手上。`skills/mentor-voice/examples/voice-profile-example.md` 是一份範例，只放規則，例句都是虛構的。

## 安裝

到 [Releases](../../releases) 下載，或用 `./scripts/build.sh` 自己打包。Release 的版本可能比這一頁舊，檔案以它自己列的為準。

| 檔案 | 用在 |
|------|------|
| `mentor-skill.zip`、`mentor-writing-skill.zip`、`mentor-coldread-skill.zip`、`mentor-voice-skill.zip` | Claude.ai、Claude Desktop：Settings → Capabilities → Skills → Upload skill，一次傳一個（要開啟 Code execution and file creation） |
| `mentor-knowledge.zip` | ChatGPT（GPT 或 Project）、Gemini（Gem）、Claude Project：把 `instructions.md` 貼進指令欄，其餘 9 個檔案加到知識庫 |

Claude Code：

```bash
/plugin marketplace add jiewenTsai/mentor-skill
/plugin install mentor@mentor-skill
```

也可以直接複製資料夾：`cp -r skills/* ~/.claude/skills/`。其他支援 Agent Skills 標準的命令列工具讀同樣的資料夾，例如放在 `~/.codex/skills/` 或 `~/.gemini/skills/`。

**從 9.x 升級**（26.0.0 就是 9.4.0 的下一版）：請移除 mentor-framing、mentor-testing、paper-brew 和 mentor-apaquarto。它們的工作已經併進上面的 skill，留著會有兩套規則。八個 skill 都在的最後一版是 commit `66cf087`。

輸出 Word 需要 [Quarto](https://quarto.org)、R 和 [apaquarto](https://github.com/wjschne/apaquarto)。頁面圖檔在 Windows 上用 Word 產生，其他系統用 LibreOffice 和 pdftoppm。程式只用 Python 內建的套件。

## 檔案

```
skills/mentor/
  SKILL.md                      想、計畫、跑與讀、濃縮
  references/first-test.md      怎麼選、怎麼設計最關鍵的檢驗
  references/framings.md        想法還沒定調時用的 framing
  templates/                    plan.md、pack.md
skills/mentor-writing/
  SKILL.md                      泡開、修改、翻譯、寫作規則
  references/sections.md        每一節要做什麼、摘要、標題
  references/revision.md        作者改過的 Word、審稿意見、投稿
  references/output.md          Quarto 專案、圖、表、Word
  scripts/                      build.py（Word、純文字、頁面圖檔）、check_text.py（字數、研究問題、標題、圖表、用詞）、
                                check_scope.py（這次改了哪些地方）
  templates/                    main_zh.qmd、main_en.qmd、_figtbl.qmd、zh_apa.lua（中文引用的標點）
skills/mentor-coldread/         SKILL.md、references/checklist.md
skills/mentor-voice/            SKILL.md、references/voice.md、空白文風檔、一份範例
prompts/instructions.md         給 ChatGPT 和 Gemini 的精簡指令（8,000 字元以內）
tests/                          程式的自動測試
scripts/build.sh                先跑測試，再產生 dist/ 的五個 zip
```

中英文的標題都由 Quarto 編成 1.、1.1、1.1.1（設定在 `main_zh.qmd` 和 `main_en.qmd` 的 `number-sections`）。

## 測過什麼

- 濃縮和泡開用虛構的研究測過，中英文都有，由別的 AI 模型評分。最後一輪和 9.4.0 比較時（兩個研究，18 篇），這一版的草稿在 18 次排名裡贏了 14 次；預定要寫的主張，留下的比例差不多（91% 到 94%）。
- 同一輪裡，不用 skill、只要求「先寫四分之一長的濃縮包再泡開」的寫法，和草稿比，18 次排名贏了 16 次。
- 「改順」這一步是那之後才加的。在一次較小的比較裡（兩個研究，四份濃縮包），加了改順，散文在 12 次排名裡有 10 次比原來好，但不用 skill 的寫法整體仍排第一（五篇裡平均第 1.9 名，改順後是 2.6 名）。
- 列點的濃縮包（26.0.1 起）和小段落的濃縮包（26.0.0）比過一次，用兩個研究、八篇全文。列點留下的主張略多（95% 對 90%），沒有根據的話較少（7 句對 12 句）。模型評分者在 24 次比較裡有 15 次偏好由小段落泡開的文章；一位真人盲讀其中一組，覺得差不多，列點那篇的文字略好。
- 接近定稿的規則，中英文各用一篇從濃縮包走到 Word。之後的小修改，除了 Word 輸出以外沒有再跑。
- 評分的是模型，研究很少，而且是虛構的。文字好不好，請自己讀過。
- `CHANGELOG.md` 裡用已發表論文做的還原實驗，測的是更早的版本，不是這一版。

## 個人資料不放這裡

你的個人背景、資料庫 ID、資料夾路徑、書摘、phrasebank 和你自己的文風檔，不要 commit。

## 來源

假設驅動的方法取自管理顧問：Conn & McLean, *Bulletproof Problem Solving* (2019)；Chevallier, *Strategic Thinking in Complex Problem Solving* (2016)。Framing 取自 Zuckerman。論證與重要性主張的區分取自 Belcher, *Writing Your Journal Article in Twelve Weeks*。

## 授權

[CC BY 4.0](LICENSE)：可以自由使用、修改、再散布，請註明出處（mentor, jwtsai）。歷次修改見 `CHANGELOG.md`。
