---
name: skill-derive-template
description: 給定好一個已經撰寫好 SOP 的 Skill，使用者想要針對某個步驟，去展開該步驟生成檔案時要套用的樣板，那此時就必須呼叫此 Skill。當使用者指定流程中的某一個步驟、要求該步驟執行時才載入骨架與範例，或要在既有 SOP 上逐步疊加 Template 時，也必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認要展開樣板的步驟

1. READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`
2. THINK 依 [rules/指定Step對上規範.md](rules/指定Step對上規範.md) 標出使用者指定的那一個 Step
3. THINK 標出該 Step 目前載入了哪些 Template
4. THINK 依 [rules/格式或規則判斷規範.md](rules/格式或規則判斷規範.md) 判斷這個 Step 要約束的是生成檔案的格式；若該步要約束的是條列式規則，停止並請使用者改走 skill-derive-rule
5. THINK 用一句話寫下這份樣板要長成什麼

## Phase 2 -- 把這次的樣板交給 skill-form-template 寫入

1. DELEGATE 確認樣板內容之後，把這次要寫入的骨架與範例交給 [skill-form-template](../skill-form-template/SKILL.md)，範圍限於使用者指定的那個 Step 執行時要套用的樣板

## Phase 3 -- 把該 Step 改成執行時才載入骨架與範例

1. READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `templates/` 裡這次寫入的骨架與範例
2. THINK 依 [rules/回寫雙檔路徑規範.md](rules/回寫雙檔路徑規範.md) 標出使用者指定的那個 Step 在執行時要參考的骨架路徑與範例路徑
3. DELEGATE 兩條路徑標出之後，依已載入的回寫雙檔路徑規範，把該 Step 的載入改寫交給 [skill-form-sop](../skill-form-sop/SKILL.md)：尚未載入這兩份檔就改成執行該步時才載入，已載入但路徑仍是舊英文檔名就改成這次寫入的中文路徑，已載入且路徑已是這次寫入的中文路徑就維持既有載入方式，其他 Phase 與 Step 維持原樣

## Phase 4 -- 確認該 Step 只在執行時參考這兩份樣板

1. READ 目標 Skill 兩邊剛改寫的 `SKILL.md`
2. THINK 依 [rules/執行時參考檢查規範.md](rules/執行時參考檢查規範.md) 找出使用者指定的那個 Step 執行時沒有同時參考骨架與範例，或在尚不需要它們的 Step 先載入了它們的地方
3. THINK 若有不合格處，回到 Phase 3
