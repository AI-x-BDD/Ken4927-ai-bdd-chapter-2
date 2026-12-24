---
name: skill-form-template
description: 當要撰寫 Skill 時，只要涉及到 templates/ 底下樣板的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 Template 對象

1. READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `templates/` 目錄
2. READ 既有骨架與範例；若尚無樣板，改 READ 使用者給的需求、對話紀錄與既有產出
3. THINK 依 [rules/Template-切分規範.md](rules/Template-切分規範.md) 判斷要維持、新增，還是改寫樣板
4. THINK 依已載入的切分規範，用一句話寫下每份樣板要規範什麼格式

## Phase 2 -- 切出骨架與範例

1. THINK 依 [rules/Template-命名規範.md](rules/Template-命名規範.md) 決定每份樣板的檔名、副檔名與 Place Holder
2. THINK 依 [rules/Template-格式規範.md](rules/Template-格式規範.md) 標出骨架要保留的固定結構，以及範例要填入的完整內容

## Phase 3 -- 寫入骨架與範例

1. WRITE 依已載入的命名規範與格式規範，把每份骨架與範例寫入目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `templates/`，兩邊內容一致

## Phase 4 -- 檢查剛寫好的樣板

1. READ 剛寫入的兩邊骨架與範例
2. THINK 對照已載入的切分規範、命名規範與格式規範，找出不合格處
3. WRITE 依已載入的命名規範與格式規範，把不合格處改回兩邊骨架與範例，保持一致
4. READ 剛改回的兩邊骨架與範例
5. THINK 若仍不合格，回到本 Phase 第 2 步

## Phase 5 -- 若 SOP 提到的路徑失效則交給 skill-form-sop 改寫

1. READ 目標 Skill 兩邊的 `SKILL.md`
2. THINK 依已載入的切分規範與命名規範，判斷改寫或改名是否使 SOP 提到的 Template 路徑失效
3. DELEGATE 若路徑失效，把 SOP 改寫交給 [skill-form-sop](../skill-form-sop/SKILL.md)
