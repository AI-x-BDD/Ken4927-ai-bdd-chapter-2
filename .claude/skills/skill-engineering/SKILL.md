---
name: skill-engineering
description: 編排 skill-form-sop、skill-derive-rule、skill-derive-template 與 skill-derive-script，以模組化方式創建新 Skill 或優化既有 Skill。當使用者要創建 Skill、改寫或優化既有 Skill、把既有 Skill 收成 SOP 與按需載入的部位、或對某次 Skill 產出不滿意並要求找出根因時，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 判斷這次的入口

1. READ 使用者這次的話與當下對話
2. READ 被點名 Skill 的目錄；若尚未點名且對話裡沒有既有 Skill，記下尚無目標 Skill
3. THINK 依 [rules/入口判斷規範.md](rules/入口判斷規範.md) 判定這次是新建、優化，還是把尚未模組化的既有 Skill 收成這套格式

## Phase 2 -- 寫下這次要達成的預期

1. READ 使用者這次的話、當下對話，以及目標 Skill 的 `SKILL.md`；若尚無目標 Skill，略過這份讀取
2. THINK 依 [rules/預期釐清規範.md](rules/預期釐清規範.md) 以終為始寫下這次的預期結果、觸發時機、成功樣貌與失敗樣貌；仍缺的內容向使用者補問
3. WRITE 複製 [templates/預期說明.md](templates/預期說明.md)，對照 [templates/預期說明.example.md](templates/預期說明.example.md)，依 Place Holder 改寫後把預期說明交給使用者
4. THINK 依 [rules/閘門確認規範.md](rules/閘門確認規範.md) 等待使用者確認這份預期；若使用者修正預期，回到本 Phase 第 2 步

## Phase 3 -- 優化時找出根因並等待確認

1. THINK 若這次是新建，結束本 Phase
2. DELEGATE 以 `uv run --script` 執行 [scripts/盤點_呼叫鏈.py](scripts/盤點_呼叫鏈.py)，並傳入 `--skill-name` 為目標 Skill 目錄名；若找不到 `uv`，先以 `python -m pip install uv` 安裝，Windows 若 `python` 不在 PATH 則改試 `py -m pip install uv`，再執行一次
3. READ 盤點結果列出的每一支 Skill 的 `SKILL.md`、`rules/`、`templates/` 與 `scripts/`
4. THINK 依 [rules/根因分析規範.md](rules/根因分析規範.md) 還原現況，重走 Skill 鏈上每一支的 SOP、Rule、Template、Script 與載入時機，判定根因落在哪一支 Skill 的哪一個部位
5. WRITE 複製 [templates/根因分析報告.md](templates/根因分析報告.md)，對照 [templates/根因分析報告.example.md](templates/根因分析報告.example.md)，依 Place Holder 改寫後把根因分析報告交給使用者
6. THINK 依已載入的閘門確認規範，等待使用者 Confirm 這份根因分析；若使用者不同意預期、現況或根因，回到本 Phase 第 4 步

## Phase 4 -- 畫出完成後的目標架構

1. READ 已確認的預期說明；若這次是優化，再 READ 已確認的根因分析報告
2. THINK 依 [rules/目標架構規範.md](rules/目標架構規範.md) 先依預期重畫完成後的 SOP、每一步要掛的部位、description，以及既有部位要保留、改寫、刪除還是新增

## Phase 5 -- 提出編排並等待確認

1. WRITE 複製 [templates/編排提案.md](templates/編排提案.md)，對照 [templates/編排提案.example.md](templates/編排提案.example.md)，依 Place Holder 改寫後把目標架構、刪除清單與將呼叫的子 Skill 交給使用者
2. THINK 依已載入的閘門確認規範，等待使用者 Confirm 這份編排；若使用者修正目標架構或刪除清單，回到 Phase 4 第 2 步

## Phase 6 -- 寫入或改寫目標 SOP

1. DELEGATE 使用者 Confirm 編排之後，把目標 SOP 交給 [skill-form-sop](../skill-form-sop/SKILL.md) 寫入或改寫

## Phase 7 -- 依目標架構改寫各部位

1. THINK 依 [rules/編排分流規範.md](rules/編排分流規範.md) 判定每一個目標 Step 要維持短步驟，還是要掛 Rule、Template 或 Script
2. DELEGATE 目標 Step 要在執行時把關時，把該 Step 交給 [skill-derive-rule](../skill-derive-rule/SKILL.md)
3. DELEGATE 目標 Step 要約束生成檔格式時，把該 Step 交給 [skill-derive-template](../skill-derive-template/SKILL.md)
4. DELEGATE 目標 Step 要把可重複的確定性工作交給腳本時，把該 Step 交給 [skill-derive-script](../skill-derive-script/SKILL.md)
5. DELEGATE 既有 RuleFile 要整份改寫或合併時，把該批規則交給 [skill-form-rule](../skill-form-rule/SKILL.md)
6. DELEGATE 既有樣板要整份改寫時，把該對樣板交給 [skill-form-template](../skill-form-template/SKILL.md)
7. DELEGATE 既有腳本要整份改寫時，把該批腳本交給 [skill-form-script](../skill-form-script/SKILL.md)
8. WRITE 依 [rules/清檔規範.md](rules/清檔規範.md) 刪除已標為刪除、且不再被目標 SOP 指向的 RuleFile、樣板與腳本

## Phase 8 -- 寫入 description 並重走驗收

1. WRITE 依 [rules/description撰寫規範.md](rules/description撰寫規範.md) 把已確認的觸發條件寫入目標 Skill 的 `SKILL.md` 的 `description`
2. READ 目標 Skill 剛完成的 `SKILL.md`、`rules/`、`templates/` 與 `scripts/`
3. THINK 依 [rules/驗收規範.md](rules/驗收規範.md) 重走新 SOP 一遍，核對是否達成已確認的預期、載入是否只發生在需要的 Step、已刪部位是否仍被點名
4. THINK 若仍不合格，依不合格處回到 Phase 6 或 Phase 7
