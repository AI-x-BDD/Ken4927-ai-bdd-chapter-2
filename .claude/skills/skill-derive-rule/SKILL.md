---
name: skill-derive-rule
description: 給定好一個已經撰寫好 SOP 的 Skill，使用者想要針對某個步驟，去展開該步驟需要遵守的規則，那此時就必須呼叫此 Skill。當使用者指定流程中的某一個步驟、要求該步驟執行時才把關、按需載入額外的 Rule File，或要在既有 SOP 上逐步疊加規則時，也必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認要展開規則的步驟

1. READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`
2. THINK 依 [rules/指定Step對上規範.md](rules/指定Step對上規範.md) 標出使用者指定的那一個 Step
3. THINK 標出該 Step 目前載入了哪些 Rule File
4. THINK 用一句話寫下這個 Step 執行時要多把關什麼

## Phase 2 -- 把這次的規則交給 skill-form-rule 寫入

1. DELEGATE 確認把關內容之後，把這次要疊加的規則交給 [skill-form-rule](../skill-form-rule/SKILL.md)，範圍限於使用者指定的那個 Step 執行時要遵守的規則

## Phase 3 -- 把該 Step 改成執行時才載入 Rule File

1. READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `rules/` 裡這次寫入的 Rule File
2. THINK 標出使用者指定的那個 Step 在執行時要依哪一份 Rule File 把關
3. DELEGATE 路徑標出之後，把該 Step 的載入改寫交給 [skill-form-sop](../skill-form-sop/SKILL.md)：尚未載入這份 Rule File 就改成執行該步時才載入，已經載入就維持既有載入方式，其他 Phase 與 Step 維持原樣

## Phase 4 -- 確認該 Step 只在執行時依這份 Rule File 把關

1. READ 目標 Skill 兩邊剛改寫的 `SKILL.md`
2. THINK 依 [rules/執行時把關檢查規範.md](rules/執行時把關檢查規範.md) 找出使用者指定的那個 Step 執行時沒有依這次的 Rule File 把關，或在尚不需要它的 Step 先載入了它的地方
3. THINK 若有不合格處，回到 Phase 3
