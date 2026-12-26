# mentor

[English](README.md) | **繁體中文**

一個幫你把研究構想做成論文的 AI 導師 skill，適用於計量方法、心理計量與教育研究。
同一份檔案可在 **Claude、ChatGPT、Gemini** 使用。版本 9.3.0。

## 它做什麼

把一篇論文當成「驗證報告」來建，以假設樹為核心，分三期：

```
1 探索（最多 21 天）                                              2 形成（一天）        3 精修（約一週）
母論文 + diff → 假設樹 → kill leaf → 決策 → 其他葉子 → 報告、濃縮包   泡開 → 草稿（MVP）    作者修改 → 投稿
             Gate 1            繼續／縮小／轉向／停       Gate 2、3    Gate 4 + 冷讀         Gate 5
```

探索期就是 sprint：最可能失敗的測試先跑，跑完由作者決定繼續、縮小、轉向失敗結果指向的那篇，或停；只有「停」會結束題目。探索期最後交出濃縮包：把整篇的論證寫成 setup、2 到 4 個 studies 和 remark，約為全文的四分之一，中文最多 4,000 字、英文最多 2,000 詞，由作者用自己的話核准。形成期只把濃縮包由前往後泡開成期刊的章節，一天內交出草稿，附對抗報告、冷讀報告和檢核報告。沒寫過稿子的讀者會測兩次，每個都在新的對話裡。作者核准濃縮包之前，先做骨架讀：讀者只看濃縮包的各個主張，檢查它們能不能推到主答案和各節判定。稿子寫好後做對抗：零基讀者把每段重述成一句話，標出沒介紹就用的詞和跳掉的步驟；稽核者把每個數字追回報告，並打開被引用的原文，查那一段是不是真的這樣說；反方對每個判定提出最強的反對。每個判斷型讀者各跑三次，兩次以上都抓到的才算數；可以的話，讀者用和寫的人不同的模型。寫的人只改文字，不動凍結的決定，最多兩輪。精修期由作者主導：mentor 只潤稿，任何動到假設樹的修改，先拿出 log、會失效的檢核和代價。

0. **Framing**（只有想法、還沒有母論文時）：mentor-framing 從十種 framing（取自 Zuckerman）中提出兩三種，每種說明讀者現在相信什麼、讀完你的論文後會相信什麼，附 diff 草稿和主張草稿。
1. **Diff**：「[作者] 用 OLD 做 TASK。我們用 NEW 做 TASK，因為 OLD 造成 HARM。」
2. **先讀母論文**：它的設計已經涵蓋你的條件了嗎？沒有 diff 就不往下做。
3. **假設樹**：一句可被反對的主張，二到四個子主張，最可能讓論文不成立、又最便宜的那項測試先跑。每片葉子在跑之前寫死怎樣算失敗：數字門檻、方向，或只描述（只描述的葉子不能撐起主張）。判定由沒有跑這片葉子的那一輪來讀。不管先跑還是先寫，兩條線都要守：跑過的都報告；事後才發現的，不寫成事先預測的。
4. **關卡**：由 mentor-testing 執行，每個測試都能從檔案判對錯，只有 blocking test 能擋住你。
5. **寫作**：交給 mentor-writing（見下）。

常用說法：「我有一個想法」「幫我想 framing」「我想 fork 這篇」「進度」「跑關卡」「稻草人檢查」「可以投了嗎」「幫我寫這一節」「潤稿」。

**mentor-framing**（0.2.1）在建計畫（第 1 期）之前幫想法定調：先檢查它是不是三種假 framing，再提出幾種 framing，每種附讀者讀前讀後的想法（主張草稿）、diff 草稿和 rule 草稿。也可以判讀一篇現成論文的 framing。不需要專案檔案。說「我有一個想法」「這算一篇論文嗎」「這篇的 framing 是什麼」就會用到。

**mentor-testing**（0.11.0）用 mentor 的檔案跑五道關卡，只判對錯、不改檔，讓「建」和「測」分在兩個 skill。說「跑關卡」「稻草人檢查」「可以投了嗎」就會用到。

**mentor-writing**（0.9.0）負責文字：中英起草、潤稿、翻譯、cover letter、審稿回覆，用淺語、短鏈來寫。作者有文風檔時，就照文風檔寫，語氣比一般方法論文溫一點。說「幫我寫這一節」「潤稿」「翻譯」就會用到。

**mentor-voice**（0.1.2）負責建立文風檔。它先量作者自己寫的三到五篇文章，再請作者修改幾輪短範本來校準，也可以檢查一段文字像不像作者。完整的文風檔留在作者手上，不公開；`examples/voice-profile-example.md` 是一位作者校準四輪後的文風檔，只放規則。說「寫得像我」「建立文風檔」「這段像不像我」就會用到。

**paper-brew**（2.3.0）管濃縮包到全文這一段：先和作者把想法提煉成濃縮包，作者核准後，照六個步驟泡開成全文；改稿時先判斷要改濃縮包還是只改字句。說「濃縮包」「泡開」就會用到。

**mentor-apaquarto**（2.2.0）管文件：用 Quarto 和 apaquarto 建專案，qmd 只有一份，輸出有版本號的 A4 Word，也能把作者在 Word 上的修改寫回 qmd。需要 Quarto 和 R；看頁面圖檔需要 Windows 版的 Word。說「建 qmd」「輸出 word」就會用到。

**mentor-coldread**（0.4.1）是給完成稿用的搭配 skill。它只讀稿子本身，像同領域的審稿人一樣讀，交出一張依嚴重度排序的發現表：主張與限定條件、範圍與動詞、數字、先用後定義的詞、方法邏輯、引用、報告標準，最後才看語言。不需要 mentor 的檔案。說「冷讀」「校稿」「投稿前檢查」就會用到。它只找問題、不改稿；「可以投了嗎」仍由 mentor-testing 的 Gate 5 回答。

## 安裝

到 [Releases](../../releases) 下載需要的檔案：

| 檔案 | 用在 |
|------|------|
| `mentor-skill.zip` | Claude.ai、Claude Desktop |
| `mentor-framing-skill.zip` | Claude.ai、Claude Desktop（幫想法定調，上傳方式相同） |
| `mentor-testing-skill.zip` | Claude.ai、Claude Desktop（跑關卡必備，上傳方式相同） |
| `mentor-writing-skill.zip` | Claude.ai、Claude Desktop（寫作 skill，上傳方式相同） |
| `mentor-voice-skill.zip` | Claude.ai、Claude Desktop（文風 skill，上傳方式相同） |
| `mentor-coldread-skill.zip` | Claude.ai、Claude Desktop（選用的冷讀 skill，上傳方式相同） |
| `paper-brew-skill.zip` | Claude.ai、Claude Desktop（濃縮包與泡開，上傳方式相同） |
| `mentor-apaquarto-skill.zip` | Claude Code（建 qmd 與輸出 Word，要在有 Quarto 的電腦上用） |
| `mentor-knowledge.zip` | ChatGPT（GPT／Project）、Gemini（Gem）、Claude Project |

### Claude（claude.ai／Desktop）
Settings → Capabilities → Skills → **Upload skill**，選 `mentor-skill.zip`。
（需開啟 Code execution and file creation。）

### Claude Code
```bash
/plugin marketplace add jiewenTsai/mentor-skill
/plugin install mentor@mentor-skill
```
或直接複製：`cp -r skills/mentor skills/mentor-framing skills/mentor-testing skills/mentor-writing skills/mentor-voice skills/mentor-coldread skills/paper-brew skills/mentor-apaquarto ~/.claude/skills/`

### ChatGPT
建立 GPT（Explore GPTs → Create → Configure），或建立一個 Project：
1. 把 `instructions.md` 的全文貼進 **Instructions**。
2. 把其餘 10 個檔案上傳到 **Knowledge**。

### Gemini
Gems → New Gem：
1. `instructions.md` 全文貼進 **Instructions**。
2. 其餘 10 個檔案加到 **Knowledge**（上限 10 個）。

### 命令列 agent（Codex CLI、Gemini CLI 等）
`skills/mentor/` 符合 Agent Skills 標準，複製到對應資料夾：

| 工具 | 位置 |
|------|------|
| Codex CLI | `~/.codex/skills/mentor/` |
| Gemini CLI | `~/.gemini/skills/mentor/` |
| 專案內、跨工具 | `.agents/skills/mentor/` |

## 怎麼開始

1. 開一個專案資料夾，從 `skills/mentor/templates/` 複製 `plan.md`、`log.md`、`tests-template.md`（改名為 `tests.md`）、`reviewer-notes.md` 和 `status.yaml`。`pack.md` 到第 1 期最後才用。
   網頁版沒有檔案存取：每次回覆結尾它會給你要更新的 plan.md 段落與 log 行，自己貼回存檔；新對話開頭把 plan.md 和 log.md 貼進去。
2. 手邊打開母論文 PDF，說「我有一個論文想法」或「我想 fork 這篇」。
3. 填完第 1 期的計畫後說「跑關卡」。最好在**新對話**裡只貼檔案來跑，建構和測試才真的分開。
4. 已經有稿子：說「這篇稿子幫我跑一次」。
5. 審稿回來了：附上審查意見，說「審稿回來了」。它先把每條意見掛到假設樹上（專案原有的樹，或從稿子重建的樹），才動文字；每條由你決定，回覆信最後寫。

## 檔案

```
skills/mentor/
  SKILL.md                 主流程（先讀這個）
  references/intuition.md  直覺卡：從已發表論文回推學到的模式
  references/glossary.md   名詞
  references/psychometrics.md  計量領域包
  references/revision.md   修稿模式：先把審查意見掛到樹上，再補分析、改文字、檢查、寫回覆信
  references/files.md      每個檔案放哪裡、用什麼格式
  templates/               plan.md、pack.md、log.md、tests-template.md、reviewer-notes.md、status.yaml
  scripts/check_pack.py    檢查濃縮包：核准、字數、study 數、圖表數
skills/mentor-framing/
  SKILL.md                 模式：幫想法定調、判讀論文的 framing
  references/framings.md   十種 framing 與三種假 framing（方法論文版）
skills/mentor-testing/
  SKILL.md                 關卡怎麼跑、可以寫哪些檔
  references/tests.md      所有關卡測試
skills/mentor-writing/
  SKILL.md                 模式：起草、潤稿、翻譯、cover letter、審稿回覆
  references/writing.md    寫作與翻譯規則
  references/adversarial.md 濃縮包的骨架讀和草稿的對抗步驟：角色、次數、標記、輪數、提示詞
  scripts/                 check_text.py（字數、圖表、用詞、數量詞）、check_scope.py（這次改了哪些地方）
skills/mentor-voice/
  SKILL.md                 模式：建立、校準、檢查、公開規則版
  references/voice.md      文風檔要量什麼、六個溫度做法、校準方式
  templates/voice-profile.md  空白文風檔（作者自己保管）
  examples/voice-profile-example.md  一份校準過的文風檔，只放規則
skills/mentor-coldread/
  SKILL.md                 冷讀流程與報告格式
  references/checklist.md  九道檢查：查什麼、注意什麼、去哪裡查
  references/qualifiers.md 從 116 篇已發表論文整理的十種限定條件
  references/evidence.md   每條規則的來源與第一次盲讀結果
skills/paper-brew/
  SKILL.md                 濃縮包怎麼寫、泡開的六個步驟、改稿時改哪一層
  templates/pack.md        空白濃縮包（和 mentor 的同一份）
  scripts/                 check_pack.py（和 mentor 的同一份）、md_to_apa_docx.py（沒有 Quarto 時的備用轉檔）
skills/mentor-apaquarto/
  SKILL.md                 專案結構、main.qmd、圖表樣式、Word 版本與改稿寫回
  scripts/build.py         輸出 draft、有版本號的 Word、純文字與頁面圖檔
  templates/zh_apa.lua     中文引用的標點
prompts/instructions.md    給 ChatGPT／Gemini 的精簡指令（< 8000 字元）
tests/                     程式的自動測試
scripts/build.sh           先跑程式測試，再產生 dist/ 的九個 zip
```

自己打包：`./scripts/build.sh`。推一個 `v*` tag，GitHub Actions 會自動建 Release 並附上九個 zip。

## 個人資料不放這裡

你的個人背景、資料庫 ID、資料夾路徑、書摘與 phrasebank 不要 commit。第一次使用時它會問你一次姓名、領域、職涯階段、目標讀者，寫在 plan.md 頂端。

## 來源

假設驅動方法取自管理顧問：Conn & McLean, *Bulletproof Problem Solving* (2019)；Chevallier, *Strategic Thinking in Complex Problem Solving* (2016)。假設樹的信心標籤與每葉 kill criterion 參考 Sruthi Reddy (MIT) 的 hypothesis-tree skill。論證與重要性主張的區分取自 Belcher, *Writing Your Journal Article in Twelve Weeks*。

## 授權

[CC BY 4.0](LICENSE)：可自由使用、修改、再散布，請註明出處（mentor, jwtsai）。

## 評估紀錄

實驗協定、評分與用量紀錄在另一個 repo：`mentor-skill-evals`。

## 狀態

v5.0 由 mentor-verse 4.5 簡化而來，依據一次新手試用與一份專家審查。完整歷史見 `CHANGELOG.md`。

**8.0.0 把工作重組成三期**（探索、形成、精修）：kill leaf 跑完有決策點，探索期倒數 21 天，形成期一天內只做組裝，精修期守住假設樹。建樹的方式和 7.1.0 相同，所以下面的還原實驗結果仍然適用。8.1.0 加了 `status.yaml`：把專案檔案整理成一份摘要，讓其他工具（例如進度面板）可以讀。**6.1.0** 只改了站 1（計畫與假設樹）。在同樣十篇新論文、同樣的作者回答下，盲評者有 8 篇偏好它的計畫勝過 6.0.3；樹的還原分數從 66 升到 80，挑中論文本身殺手葉的分數是 12/20 對 5/20。進步主要來自一個提問：當作者抱怨的是使用者的習慣時，它讓殺手葉留在 NEW 上。站 2 到 4 與 6.0.3 相同，只有寫作原則例外：中英文都用淺語、短鏈、倒三角、ABT、零基閱讀，取代原本的「口語→學術」對照表。 7.0.0 拿掉「跑分析前一定要先定門檻」：評審看不到私人 log，所以論文報告每一次分析，除非有公開的預先註冊，結果一律寫成「發現」。7.1.0 把站 1 改名為 framing，並加一個選用的第 0 步：作者只有想法時，mentor-framing 先檢查它是不是三種假 framing，再提出幾種 framing，每種附讀者讀前讀後的想法、diff 草稿和主張草稿。關卡移到 mentor-testing。第 1 到 6 步挑樹的方式沒改；檔案之間九處互相矛盾的說法統一了，兩條規則（單邊門檻、NEW 要鎖定哪個程序）補了一句說明，第 6 步最後加上交接區塊。7.0.1 把文風從 mentor-writing 拆成 mentor-voice，並公開一份校準過的文風檔當範例，只放規則。6.2.0 把寫作獨立成 mentor-writing，並加入作者文風。6.1.1 加了一條對話規則：作者偏離目前的關卡時，mentor 把想法記到 next-fork 清單，再重述唯一的下一步。

**6.0.3 是前一個穩定版。** 它在 32 篇從未看過的已發表論文上驗證過（第七到第十批）。同樣的作者回答會得到同樣的計畫（每次執行的差異小於評分誤差）。計畫中的主張約有八到九成被論文的實際結果支持，而且多數論文的主要風險都放在真正出問題的地方。最弱的一環是挑出方法論文的「殺手葉」（會讓整篇論文站不住的那個檢驗）：多數時候挑得出說得通的一個，但挑中論文本身那一個的比例約一半。
