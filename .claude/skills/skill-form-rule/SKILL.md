---
name: skill-form-rule
description: 當要撰寫 Skill 時，只要涉及到 rules/ 底下 RuleFile 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 RuleFile 對象

1. READ 目標 Skill 的 `rules/` 目錄
2. READ 既有 RuleFile；若尚無 RuleFile，改 READ 使用者給的需求、對話紀錄與既有產出
3. THINK 依 [rules/RuleFile-切分規範.md](rules/RuleFile-切分規範.md) 判斷要維持、拆分，還是合併 RuleFile
4. THINK 依已載入的切分規範，用一句話寫下每份 RuleFile 要規範什麼

## Phase 2 -- 切出規則條目

1. THINK 依 [rules/RuleFile-格式規範.md](rules/RuleFile-格式規範.md) 與 [rules/約束用語規範.md](rules/約束用語規範.md) 切出每份 RuleFile 的規則條目
2. THINK 依已載入的格式規範，標出每條規則的 Good Example 與 Bad Example 要展示的完整檔案片段

## Phase 3 -- 寫入 RuleFile

1. WRITE 依已載入的格式規範與約束用語規範，把每份 RuleFile 寫入目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `rules/`，兩邊內容一致

## Phase 4 -- 檢查剛寫好的 RuleFile

1. READ 剛寫入的兩邊 RuleFile
2. THINK 對照已載入的切分規範、格式規範與約束用語規範，找出不合格處
3. WRITE 依已載入的格式規範與約束用語規範，把不合格處改回兩邊 RuleFile，保持一致
4. READ 剛改回的兩邊 RuleFile
5. THINK 若仍不合格，回到本 Phase 第 2 步

## Phase 5 -- 若 SOP 提到的路徑失效則交給 skill-form-sop 改寫

1. READ 目標 Skill 兩邊的 `SKILL.md`
2. THINK 依已載入的切分規範，判斷拆分或合併是否使 SOP 提到的 RuleFile 路徑失效
3. DELEGATE 若路徑失效，把 SOP 改寫交給 [skill-form-sop](../skill-form-sop/SKILL.md)
