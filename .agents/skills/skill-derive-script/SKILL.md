---
name: skill-derive-script
description: 給定好一個已經撰寫好 SOP 的 Skill，使用者想要針對某個步驟，去展開該步驟要委派執行的 Python 腳本，那此時就必須呼叫此 Skill。當使用者指定流程中的某一個步驟、要求該步驟執行時才把職責交給 Python 腳本，或要在既有 SOP 上逐步疊加 Script 時，也必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認要展開腳本的步驟

1. READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`
2. THINK 依 [rules/指定Step對上規範.md](rules/指定Step對上規範.md) 標出使用者指定的那一個 Step
3. THINK 標出該 Step 目前委派了哪些 Script
4. THINK 依 [rules/規則樣板或腳本判斷規範.md](rules/規則樣板或腳本判斷規範.md) 判斷這個 Step 要約束的是可自動化執行的腳本職責；若該步要約束的是條列式規則，停止並請使用者改走 skill-derive-rule；若該步要約束的是生成檔案的格式，停止並請使用者改走 skill-derive-template
5. THINK 用一句話寫下這支腳本要完成什麼

## Phase 2 -- 把這次的腳本交給 skill-form-script 寫入

1. DELEGATE 確認腳本職責之後，把這次要寫入的 Python 腳本交給 [skill-form-script](../skill-form-script/SKILL.md)，範圍限於使用者指定的那個 Step 執行時要委派的腳本

## Phase 3 -- 把該 Step 改成執行時才委派這支腳本

1. READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `scripts/` 裡這次寫入的 Python 腳本
2. THINK 依 [rules/回寫腳本路徑規範.md](rules/回寫腳本路徑規範.md) 標出使用者指定的那個 Step 在執行時要委派的腳本路徑
3. DELEGATE 路徑標出之後，依已載入的回寫腳本路徑規範，把該 Step 的委派改寫交給 [skill-form-sop](../skill-form-sop/SKILL.md)：尚未委派這支腳本就改成執行該步時才委派，已委派但路徑仍是舊英文檔名就改成這次寫入的中文路徑，已委派且路徑已是這次寫入的中文路徑就維持既有委派方式，其他 Phase 與 Step 維持原樣

## Phase 4 -- 確認該 Step 只在執行時委派這支腳本

1. READ 目標 Skill 兩邊剛改寫的 `SKILL.md`
2. THINK 依 [rules/執行時委派檢查規範.md](rules/執行時委派檢查規範.md) 找出使用者指定的那個 Step 執行時沒有委派這次的腳本，或在尚不需要它的 Step 先委派了它的地方
3. THINK 若有不合格處，回到 Phase 3
