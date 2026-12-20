---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。完成 Phase 3 寫入後一定要執行 Phase 4 檢查，未合格不得對使用者宣告 SOP 或目標 Skill 已完成。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`；若檔案還不存在，改 READ 使用者給的需求、對話紀錄與既有產出
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
3. THINK 用一句話寫下目標 Skill 的職責

## Phase 2 -- 依規則切出 Phase 與 Step

1. READ 本 skill 目錄下的 [rules/sop-格式規範.md](rules/sop-格式規範.md)
2. THINK 依工作先後切出 Phase 與 Step
3. THINK 標出哪些 Step 之後需要 Rule、Template 或 Script

## Phase 3 -- 依規則寫入 SOP

1. WRITE 依已讀規則把 `# SOP` 寫入目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`，兩邊內容一致
2. THINK 寫入完成後必須進入 Phase 4，未完成 Phase 4 不得向使用者宣告 SOP 或目標 Skill 已完成

## Phase 4 -- 依規則檢查剛寫好的 SOP

1. READ 剛寫入的兩份 `# SOP`
2. READ 本 skill 目錄下的 [rules/sop-格式規範.md](rules/sop-格式規範.md)
3. THINK 對照規則找出不合格處
4. WRITE 把不合格處改回兩份 SOP，保持一致
5. READ 剛改回的 `# SOP`
6. THINK 若仍不合格，回到本 Phase 第 3 步
7. THINK 確認 SOP 已合格後，才可向使用者宣告 SOP 撰寫完成
