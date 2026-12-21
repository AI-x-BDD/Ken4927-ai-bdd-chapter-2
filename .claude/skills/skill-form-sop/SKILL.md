---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`；若檔案還不存在，改 READ 使用者給的需求、對話紀錄與既有產出
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
3. THINK 用一句話寫下目標 Skill 的職責

## Phase 2 -- 切出 Phase 與 Step

1. THINK 依 [rules/sop-路徑規範.md](rules/sop-路徑規範.md) 切出 Phase 與 Step
2. THINK 依已載入的路徑規範，標出哪些 Step 用到 Rule File、Template、Script 或其他 SOP 會載入的檔；第一次用到時寫出路徑並載入，之後再用到時點名已載入的檔

## Phase 3 -- 寫入 SOP

1. WRITE 依 [rules/sop-格式規範.md](rules/sop-格式規範.md) 把 `# SOP` 寫入目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`，兩邊內容一致

## Phase 4 -- 檢查剛寫好的 SOP

1. READ 剛寫入的兩份 `# SOP`
2. THINK 對照已載入的路徑規範與格式規範，找出不合格處
3. WRITE 依已載入的格式規範，把不合格處改回兩份 SOP，保持一致
4. READ 剛改回的 `# SOP`
5. THINK 若仍不合格，回到本 Phase 第 2 步
