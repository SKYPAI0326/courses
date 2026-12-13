# 課程專用網頁共用入口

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


本檔適用於整個 repository；`courses/AGENTS.md` 與各子目錄的 `AGENTS.md` 仍須接續載入。

- 錯誤與學員卡關先依 `_規範/飛輪規則.md` 開頭的「分流」處理；設計或修改課程前、課程任務結束時，依同檔的知識庫日誌說明查詢與記錄。
- 需要排入工作的項目依 `_規範/循環作業.md` 開成任務卡；領取或執行任務卡時，遵守該檔的分派表、證據等級與運作規則。

## 內部教案與規劃文件位址（2026-12-14 公私分離）
- 本課程講師教案（`_lessons/`）與內部品質關卡／規劃文件已於 `2026-12-14` 依公私分離原則遷入私有倉庫：
  - https://github.com/SKYPAI0326/private-course-lessons/tree/main/courses
- 公開倉僅保留學員講義頁面、公開資源與 `_outlines/` 大綱。
