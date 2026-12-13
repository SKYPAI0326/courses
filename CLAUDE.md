# 弄一下工作室 — 課程網頁專案規範

> ## ⚠️ 已拆倉課程（禁止在此倉庫修改，請改開獨立新倉）
>
> 以下課程已依「做法 1」獨立拆倉，本倉庫 `courses/<slug>/` 內現僅保留**極輕量靜態轉址空殼**（及少數防直連下載檔）。
> **嚴禁在本倉庫修改或覆蓋以下目錄內的 HTML**：若本機仍有未推送改動，**切勿直接 `git pull` 或強推覆寫**，請將改動搬移至對應新倉提交。
>
> | 舊路徑（僅轉址空殼） | 新獨立倉庫（SSOT） | 新站發布網址 |
> | :--- | :--- | :--- |
> | `courses/gen-image/` | https://github.com/SKYPAI0326/course-gen-image | https://skypai0326.github.io/course-gen-image/ |
> | `courses/canva-video-teaching/` | https://github.com/SKYPAI0326/course-canva-video-teaching | https://skypai0326.github.io/course-canva-video-teaching/ |
> | `courses/uiux-designer/` | https://github.com/SKYPAI0326/course-uiux-designer | https://skypai0326.github.io/course-uiux-designer/ |
> | `courses/acp-pr/` | https://github.com/SKYPAI0326/course-acp-pr | https://skypai0326.github.io/course-acp-pr/ |
> | `courses/ai-beginner-practical/` | https://github.com/SKYPAI0326/course-ai-beginner-practical | https://skypai0326.github.io/course-ai-beginner-practical/ |
> | `courses/gen-ai-36h/` | https://github.com/SKYPAI0326/course-gen-ai-36h | https://skypai0326.github.io/course-gen-ai-36h/ |
> | `courses/digital-marketing-70h/` | https://github.com/SKYPAI0326/course-digital-marketing-70h | https://skypai0326.github.io/course-digital-marketing-70h/ |
> | `courses/line-stickers/` | https://github.com/SKYPAI0326/course-line-stickers | https://skypai0326.github.io/course-line-stickers/ |
> | `courses/office-ai/` | https://github.com/SKYPAI0326/course-office-ai | https://skypai0326.github.io/course-office-ai/ |
> | `courses/digital-content-growth-126h/` | https://github.com/SKYPAI0326/course-digital-content-growth-126h | https://skypai0326.github.io/course-digital-content-growth-126h/ |
> | `courses/n8n/` | https://github.com/SKYPAI0326/course-n8n | https://skypai0326.github.io/course-n8n/ |
> | `courses/gemini-notebooklm-workshop/` | https://github.com/SKYPAI0326/course-gemini-notebooklm-workshop | https://skypai0326.github.io/course-gemini-notebooklm-workshop/ |
> | `courses/gen-ai-140h/` | https://github.com/SKYPAI0326/course-gen-ai-140h | https://skypai0326.github.io/course-gen-ai-140h/ |
> | `courses/simple-ai/` | https://github.com/SKYPAI0326/course-simple-ai | https://skypai0326.github.io/course-simple-ai/ |
> | `courses/ccs-foundations/` | https://github.com/SKYPAI0326/course-ccs-foundations | https://skypai0326.github.io/course-ccs-foundations/ |
> | `courses/career-pivot-mid/` | https://github.com/SKYPAI0326/course-career-pivot-mid | https://skypai0326.github.io/course-career-pivot-mid/ |
> | `courses/ntub-seo-ga4/` | https://github.com/SKYPAI0326/course-ntub-seo-ga4 | https://skypai0326.github.io/course-ntub-seo-ga4/ |
> | `courses/make-ai-workflow/` | https://github.com/SKYPAI0326/course-make-ai-workflow | https://skypai0326.github.io/course-make-ai-workflow/ |
> | `courses/office-ai-cases/` | https://github.com/SKYPAI0326/course-office-ai-cases | https://skypai0326.github.io/course-office-ai-cases/ |
> | `courses/career-guidance/` | https://github.com/SKYPAI0326/course-career-guidance | https://skypai0326.github.io/course-career-guidance/ |
> | `courses/gemini-ai/` | https://github.com/SKYPAI0326/course-gemini-ai | https://skypai0326.github.io/course-gemini-ai/ |
> | `courses/acp-ae/` | https://github.com/SKYPAI0326/course-acp-ae | https://skypai0326.github.io/course-acp-ae/ |
> | `courses/prompt-basic/` | https://github.com/SKYPAI0326/course-prompt-basic | https://skypai0326.github.io/course-prompt-basic/ |
> | `courses/ntub-gtm-adtech/` | https://github.com/SKYPAI0326/course-ntub-gtm-adtech | https://skypai0326.github.io/course-ntub-gtm-adtech/ |
> | `courses/gtm/` | https://github.com/SKYPAI0326/course-gtm | https://skypai0326.github.io/course-gtm/ |
> | `courses/ipas-ai-beginner/` | https://github.com/SKYPAI0326/course-ipas-ai-beginner | https://skypai0326.github.io/course-ipas-ai-beginner/ |
> | `courses/ai-workshop/` | https://github.com/SKYPAI0326/course-ai-workshop | https://skypai0326.github.io/course-ai-workshop/ |
> | `courses/codex-basic/` | https://github.com/SKYPAI0326/course-codex-basic | https://skypai0326.github.io/course-codex-basic/ |
> | `courses/admin-ai-assistant/` | https://github.com/SKYPAI0326/course-admin-ai-assistant | https://skypai0326.github.io/course-admin-ai-assistant/ |
> | `courses/personal-automation/` | https://github.com/SKYPAI0326/course-personal-automation | https://skypai0326.github.io/course-personal-automation/ |
> | `courses/sql-server-instructor-training/` | https://github.com/SKYPAI0326/course-sql-server-instructor-training | https://skypai0326.github.io/course-sql-server-instructor-training/ |
> | `courses/ACP Firefly/` | https://github.com/SKYPAI0326/course-acp-firefly | （無 Pages／Private） |
> | `courses/ai-dataanalytics/` | https://github.com/SKYPAI0326/course-ai-dataanalytics | （無 Pages） |
> | `courses/accounting-function-lab/` | https://github.com/SKYPAI0326/course-accounting-function-lab | （無 Pages） |
> | `courses/ai-901-exam-prep/` | https://github.com/SKYPAI0326/course-ai-901-exam-prep | （無 Pages） |
> | `courses/course-manager/` | https://github.com/SKYPAI0326/tool-course-manager | （無 Pages／Private） |
> | `courses/output/` | https://github.com/SKYPAI0326/archive-courses-output | （無 Pages／Private） |


---

## ⚡ 頁面合規檢查（所有 HTML 檢查/修正先讀這裡）

任何 HTML 頁面的**結構、SEO、設計系統、禁用組件**檢查 **一律跑 lint**，不靠自己 grep：

```bash
python3 docs/lint-page.py <file.html>     # 單頁
python3 docs/lint-page.py courses/<slug>/ # 整課
python3 docs/lint-page.py --all           # 全站
python3 docs/lint-page.py --changed       # 只查 git staged 檔
```

- **Exit 0** = 無 BLOCKER，可放行
- **Exit 1** = 有 BLOCKER，看輸出修正
- `--no-warn` 只看 BLOCKER + ERROR
- `--summary` 只看統計

**`docs/lint-page.py` 是 HTML 規則的機器強制真相源**。設計規範的人類版 SSOT 在 `_規範/design-tokens.md`（見下方「設計系統」表格）。要改規則：人類版改 `design-tokens.md`，機器強制改 `lint-page.py`，**兩者必須同步**。不要在本檔或 skill 文件追加散文規則。

### 頁面修正完、commit 前

- `python3 docs/build-search-index.py`（重建搜尋索引）
- `python3 docs/build-sitemap.py`（重建 sitemap）
- `git commit`（pre-commit hook 自動再跑一次 lint，BLOCKER 會擋下）

### 新課上線

見 `_規範/課程製作團隊系統手冊.md` v2.0，或直接跑 `/course-register <slug>`。

---

## 課程建立觸發流程

看到「課程、講義、工作坊、教材、Module、章節、步驟頁」等關鍵詞，**主動詢問後執行**，不等 `/build-course-page`。

### Step 0（必做）：讀課程大綱
執行任何頁面建立前，先嘗試讀取 `_outlines/{slug}.md`：
- **存在** → 從 frontmatter 取得主題色、學員背景、工具；從章節列表推導前後頁；略過已知資訊的詢問
- **不存在** → 繼續下方詢問流程

### 詢問流程（大綱不存在時）
- **全新課程**：一次詢問名稱、學員、工具、Module 數量、機構、主題色；同步建立 `_outlines/{slug}.md`
- **新增步驟頁**：詢問 Module 編號、節次（如 3.1）、標題、操作內容
- **執行前必讀**同目錄現有 HTML，確認主題色與導覽格式

---

## 飛輪規則

錯誤與學員卡關先依 `_規範/飛輪規則.md` 開頭的「分流」處理；設計或修改課程前、課程任務結束時，依同檔的知識庫日誌說明查詢與記錄。多數只需修正實例，不新增條文，也不寫在 CLAUDE.md。需要排入工作的項目依 `_規範/循環作業.md` 開成任務卡。

---

## 回答行為規則

- 直接回答，第一行就是答案，不要開場白（禁止「好的！」「當然！」「Great question!」）
- 不要結尾客套話（禁止「希望這有幫助」「如有問題請告知」）
- 不要重複或改寫我的問題，直接執行
- 不確定的事情直接說「我不確定」，不要猜測或捏造
- 只做我要求的範圍，不要主動改動我沒提到的檔案或區塊
- 不要加入我沒要求的功能或「順便優化」
- 同一個檔案不要重複讀取
- 回應先說具體情境、行動與結果；預設不用「不是 X，而是 Y」等制式對照，只有必要時保留
- 比較、列舉、總結照內容自然使用；不硬湊三項、不加無必要的破折號插句、不用制式邀問結尾
- 輸出前自檢能否改成更直接自然的句子，清楚準確優先於工整對稱

---

## 模型使用規則

依任務路由模型；模型名稱以 Claude Code 目前可選清單為準。環境不支援切換時，維持現用模型，不重複提示。

- 課程架構、學員契約、跨檔案修復、驗證、長內容整理、MarkItDown 文件轉換 → Opus 5.5
- HTML／CSS 視覺層級、版面一致性、既有頁面美化 → Opus 5.5
- 格式化、索引／sitemap 重建、機械式批次檢查 → Sonnet 5.5
- Codex 不是預設執行者：只在使用者明確要求時呼叫（例如要一份不同模型的設計或程式第二意見）。課程內容（講義文字、學員頁、下載物內容）一律走共學，不交給 Codex。

推理強度依工作風險與目前授權設定，不在規範中預設 `max`。需要提示時只說一句：「建議使用 [模型]」。

---

## 專案基本資訊

- **專案名稱**：弄一下工作室（課程專用網頁）
- **專案路徑**：`/Users/paichenwei/Library/Mobile Documents/com~apple~CloudDocs/01-PROJECTS/課程專用網頁`
- **課程資料夾**：`courses/` 下的 `ai-workshop/`、`gemini-ai/`、`gtm/`、`n8n/`、`office-ai/`
- **命名對照表**：`COURSES.md`（各課程資料夾說明）
- **規範資料夾**：`_規範/`（v4 重構後進 repo，含 design-tokens / lesson-template / 模板等 SSOT；排除 `_規範/課程密碼對照表.md` 與 `_規範/archive/`）

---

## 設計系統

**色彩 / 字型 / 版面 / 禁用 / SEO / 單元頁範本**規則 **不在本檔列出**，一律以下列真相源為準：

| 真相源 | 用途 |
|-------|------|
| `_規範/design-tokens.md` | 設計系統人類閱讀版（CSS 變數、字型尺度、組件白名單、SEO 模板、metadata 規格、遷移狀態）|
| `_規範/lesson-template-v3.html` | **單元頁**骨架，新增單元頁從這份複製 |
| `_規範/course-index-editorial-strict.html` | **總覽頁** SSOT — Editorial 家族（嚴格派 --c-main，新認證/教學課優先採用）|
| `_規範/course-index-module-landing.html` | **總覽頁** SSOT — Module Landing 家族（landing 性質、含 hero CTA、modules-grid）|
| `_規範/course-index-lesson-section.html` | **總覽頁** SSOT — Lesson Section 家族（v4 扁平 part + 多色 band + PRAC 區）|
| `_規範/操作型講義.md` | **內容組織原則** SSOT — 適用「低原理、高操作」商業培訓課程，含對話示範元件家族（dialog-box / expected-output / demo-flow）+ 課後素材包規範 |
| `_規範/講義改寫SOP.md` | **整課改寫流程** SSOT — PM 規格制（Claude 寫規格與檢查、GPT 承作）、規格書必備規則、精簡驗證、上線步驟 |
| `docs/lint-page.py` | 機器強制版（BLOCKER/ERROR/WARN 規則）。`python3 docs/lint-page.py <file>` 自動驗 |

**要調整規則？** 改 `design-tokens.md` + `lint-page.py`。**不要**在本檔或 skill 文件追加散文規則。

**新建單元頁？** 複製 `_規範/lesson-template-v3.html` → 填佔位符 → 跑 lint → 跑 `build-search-index.py` + `build-sitemap.py`。

**要做「低原理、高操作」改寫？** 讀 `_規範/操作型講義.md` 走 SOP。觸發詞：「低原理高操作」「操作型講義」「改成適配低講解高操作」「商業培訓改寫」。樣板課程：`courses/office-ai/`。

**要整課或整個 Part 重寫既有講義？** 讀 `_規範/講義改寫SOP.md` 走流程。觸發詞：「整課改寫」「講義重寫」「不說人話／偏離主題／編號太多」「照 gen-ai-36h 的做法改」。樣板課程：`courses/gen-ai-36h/`。

---

## 檔案命名規則

| 類型 | 格式 | 範例 |
|------|------|------|
| 課程資料夾 | 小寫連字號英文 | `gemini-ai/`、`office-ai/` |
| 課程總覽頁 | `index.html` | — |
| 單元頁 | `CH[章]-[節].html` | `CH1-1.html` |
| 實例演練頁 | `PRAC[章]-[節].html` | `PRAC1-1.html` |
| 模組總覽頁 | `module[N].html` | `module1.html` |
| 課程大綱文件 | `course-outline.docx` | — |

---

## 編碼規範

- 縮排：2 個空格
- 語言：HTML5 + CSS3 + 原生 JavaScript（非必要不引入框架）
- 中文編碼：UTF-8，`<meta charset="UTF-8">`
- 圖片路徑使用相對路徑
- 所有 HTML/CSS/JS 寫在單一檔案內（除非特別指定分離）
- CSS 使用 minified 單行格式（節省檔案大小）
- 不新增 JavaScript 依賴，互動效果用純 CSS 或 inline event handler
- 觸及 3 個以上檔案的任務，先列出要改哪些檔案與每步驗收標準，再動手
- 修改前必須讀取目標檔案，確認現況再動手
- 局部修改用精準替換，不重寫整個檔案
- 完成前確認所有修改的連結與邏輯正確，再回報完成

---

## 輸出格式

- 程式碼直接給，不需要解釋每一行（除非我問）
- 若需說明，三句話以內
- 若有多個選項，列出最多兩個並說明差異

## 內部教案與規劃文件位址（2026-12-14 公私分離）
- 本課程講師教案（`_lessons/`）與內部品質關卡／規劃文件已於 `2026-12-14` 依公私分離原則遷入私有倉庫：
  - https://github.com/SKYPAI0326/private-course-lessons/tree/main/courses
- 公開倉僅保留學員講義頁面、公開資源與 `_outlines/` 大綱。
