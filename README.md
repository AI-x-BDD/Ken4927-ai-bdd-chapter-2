# Ken4927-ai-bdd-chapter-2

自己做出 Skill Engineering，再用它優化道館一的三支 Skills

## 關於這個 repo

我在這個 repo 整理了
- 依第二章 workshop「由下而上」的建造流程，實作 SOP、Rule、Template、Script 的 Form 與 Derive 共七支 skill primitives
- 組合成能「創建」與「優化」Skill 的 /skill-engineering orchestrator
相關的 skills，

最後用它把道館一的三支 Skills 逐一模組化並優化

## 結構說明

| 路徑 | 內容 |
|---|---|
| `.claude/skills/` | Claude Code 格式的 skills |
| `.agents/skills/` | Codex／.agents 格式的 skills |
| `VERSION` | template 版本 |

## 道館作業

本 repo 用於繳交 `自己做出 Skill Engineering，再用它優化道館一的三支 Skills`：

1. 我依《AI x BDD》課程平台道館頁列出的題目與完成條件，完成該館要求的 skills。
2. ~~我錄製了一支 1 分鐘內的 demo 影片，呈現 skill 的實際執行過程。~~
3. 我在《AI x BDD》課程平台的道館頁貼上本 repo 連結與影片連結，完成繳交。

## Skills 與設計想法

以下說明這個 repo 收錄的 skills，以及我設計時的考量。

### `skill-form-sop`

- **用途**：撰寫或改寫 Skill 的 `# SOP`，讓每個 Skill 都有可執行的流程脊椎；寫入後依路徑規範與格式規範檢查，不合格就改到合格。
- **使用時機**：要撰寫或改寫 Skill，且內容涉及流程（SOP）時。
- **設計想法**：希望之後寫的每個 Skill 都以 `# SOP` 當骨幹，Phase 與 Step 寫到 AI 能直接執行。規則、樣板、腳本拆到 SOP 外面，SOP 只保留最短可執行步驟。會載入的檔第一次用到時才寫出路徑並載入，之後再用到時只點名已載入的檔。寫完必須再對照規範檢查，避免只寫入就宣告完成。
- **驗證狀態**：已驗證。已在本 repo 用來撰寫與改寫其他 Skill 的 SOP。

### `skill-form-rule`

- **用途**：撰寫或改寫 Skill 在 `rules/` 底下的 RuleFile。先判斷要維持、拆分還是合併，再依格式規範與約束用語規範寫入；寫完檢查到合格。若拆分或合併讓 SOP 提到的路徑失效，就把 SOP 改寫交給 `skill-form-sop`。
- **使用時機**：要撰寫或改寫 Skill，且內容涉及 `rules/` 底下 RuleFile 時。
- **設計想法**：規則不寫進 SOP。同一份 RuleFile 只規範同一個職責；切分、格式、約束用語各自成檔。每條規則用「必須／不可／可以」寫清楚，並附完整檔案片段的 Good Example 與 Bad Example，讓 AI 能對照判斷合格與否。寫完必須再檢查，避免只寫入就宣告完成。
- **驗證狀態**：已驗證。已在本 repo 用來撰寫與改寫其他 Skill 的 Rule。

### `skill-derive-rule`

- **用途**：在已有 SOP 的 Skill 上，針對使用者指定的一個 Step，展開該步執行時要遵守的規則；寫入 Rule 後，把該 Step 改成執行時才載入對應 Rule File，並檢查沒有提前載入或漏把關。
- **使用時機**：要針對流程中某一個 Step 按需疊加規則、執行該步時才把關，或要把規則從「一開始全載入」改成「執行到該步才載入」時。
- **設計想法**：承接 Form 系列的拆檔思維，但把工作焦點放在「哪一個 Step 執行時要多把關什麼」。先對齊指定 Step 與現有載入關係，再把規則內容交給 `skill-form-rule` 寫入，載入時機交給 `skill-form-sop` 改寫 SOP，最後用執行時把關檢查避免規則外洩到其他 Step。讓 SOP 維持短步驟，規則隨執行逐步載入。
- **驗證狀態**：已驗證。已在本 repo 用來為既有 Skill 的指定 Step 衍伸 Rule 並調整載入時機。

### `skill-form-template`

- **用途**：撰寫或改寫 Skill 在 `templates/` 底下的樣板。每一份樣板由骨架與範例兩個檔組成；先判斷要維持、新增還是改寫，再依命名規範與格式規範寫入；寫完檢查到合格。若改寫讓 SOP 提到的路徑失效，就把 SOP 改寫交給 `skill-form-sop`。
- **使用時機**：要撰寫或改寫 Skill，且內容涉及 `templates/` 底下樣板時。
- **設計想法**：當某個 Step 要約束的是生成檔案的格式，就用 Template，骨架全文就是可複製的樣板，Place Holder 寫成 `{{欄位名}}`。骨架命名為 `<template-name>.<ext>`，範例命名為 `<template-name>.example.<ext>`，讓執行該步的 AI 複製骨架、對照範例、再改寫欄位。樣板不寫進 SOP。
- **驗證狀態**：已驗證。

### `skill-derive-template`

- **用途**：在已有 SOP 的 Skill 上，針對使用者指定的一個 Step，若該步要約束的是生成檔案的格式，就展開該步要套用的樣板；寫入骨架與範例後，把該 Step 改成執行時才同時載入這兩份檔，並檢查沒有提前載入或漏參考。
- **使用時機**：要針對流程中某一個 Step 按需疊加 Template、執行該步時才載入骨架與範例時。
- **設計想法**：關係對齊 `skill-derive-rule` 與 `skill-form-rule`。先對齊指定 Step，並判斷該步走 Template 還是條列式規則；樣板內容交給 `skill-form-template` 寫入，載入時機交給 `skill-form-sop` 改寫 SOP。回寫時同時寫出骨架與範例兩條路徑，讓執行該步的 AI 知道兩份檔都要參考。
- **驗證狀態**：已驗證。

### `skill-form-script`

- **用途**：撰寫或改寫 Skill 在 `scripts/` 底下的 Python 腳本。先判斷要維持、新增還是改寫，再依切分、命名、依賴、介面與執行規範寫入兩邊目錄；寫完檢查到合格。若改寫讓 SOP 提到的路徑失效，就把 SOP 改寫交給 `skill-form-sop`。
- **使用時機**：要撰寫或改寫 Skill，且內容涉及 `scripts/` 底下 Python 腳本時。
- **設計想法**：當某個 Step 要把可重複、可自動化的工作交給腳本，就用 Script；腳本帶 PEP 723 依賴、清楚的 CLI 介面與錯誤處理，SOP 裡只保留委派語句，實作細節與規範拆到 `rules/` 與腳本本體。寫完必須再對照規範檢查，避免只寫入就宣告完成。
- **驗證狀態**：已驗證。

### `skill-derive-script`

- **用途**：在已有 SOP 的 Skill 上，針對使用者指定的一個 Step，若該步要把職責委派給可自動化執行的 Python 腳本，就展開並寫入腳本；再把該 Step 改成執行時才委派這支腳本，並檢查沒有提前委派或漏委派。
- **使用時機**：要針對流程中某一個 Step 按需疊加 Script、執行該步時才把職責交給 Python 腳本時。
- **設計想法**：關係對齊 `skill-derive-rule`／`skill-derive-template` 與對應的 Form skill。先對齊指定 Step，並判斷該步走 Script、條列式規則還是樣板；腳本內容交給 `skill-form-script` 寫入，委派時機交給 `skill-form-sop` 改寫 SOP，最後用執行時委派檢查避免腳本外洩到其他 Step。
- **驗證狀態**：已驗證。

## 交流

這些 skills 歡迎直接取用，或依你的專案調整。如果有使用上的問題或改進建議，歡迎開 issue 與我討論。

---

## 官方宣告（以下區塊請保留）

本 repo 為[水球軟體學院](https://world.waterballsa.tw)《AI x BDD：規格驅動全自動化開發術》課程的學員產出，用於公告課程中道館作業的展示，並依[官方 Template](https://github.com/AI-x-BDD/aixbdd-skill-homework-template) 建立。

《AI x BDD：規格驅動全自動化開發術》課程四大特色：

1. **【軟工方法論＋結果導向】**
   只談 AI coding 不談軟工方法論，是不學無術！課程中強調結果導向的開發方法：只要訂好驗收標準，就可以 One-Shot 開發到位！
2. **【最完整的 SDD 概念與實作】**
   市面上最完整的 SDD 課程，一次教你 Skills、SDD、TDD、BDD 的知識與實踐，輕鬆實踐高效可靠全自動開發。
3. **【企業級實戰導入】**
   用企業級實踐導入高規格，不只學會工具，更知道如何舉一反三完全客製化企業專案需求。
4. **【課程教學方式與物超所值】**
   這是一堂理論、實務跟實戰三者兼具的 SDD 線上課程，用工作坊級別的學習體驗，不是只是教概念，而是直接帶著做！

[了解更多課程內容說明](https://waterballs.tw/Ghl6O)

## 開源專案：AI x BDD

水球老師把這套 AI x BDD 的方法論做成開源 pipeline skill：把產品迭代寫成 Gherkin，再一路帶到 RED → GREEN → REFACTOR。

覺得有幫助，歡迎給它一顆 Star：

[![Star Waterball-Software-Academy/aixbdd](https://img.shields.io/github/stars/Waterball-Software-Academy/aixbdd?style=social)](https://github.com/Waterball-Software-Academy/aixbdd)

## 相關問題洽詢管道

1. [水球軟體學院 LINE 官方帳號](https://lin.ee/STIsOLZ)
2. 客服信箱：[support@waterballsa.tw](mailto:support@waterballsa.tw)
3. [水球軟體學院（社群）Discord](https://discord.gg/Ymjz7NmZXn)

---

© 2026 水球球特務有限公司版權所有，侵害必究。
