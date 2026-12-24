# Rule 1 - 唯一對上時只標出那一個 Step

- 必須：使用者的指定唯一對上一個編號 Step 時，標出結果只寫該 Step 的 Phase、編號與步驟原文。
- 不可：唯一對上時，標出結果同時寫入另一個 Step。

## Good Example

- 使用者指定「第 2 步」，只對上一個編號 Step，標出結果只寫這一個。

```markdown
# 標出紀錄

## 使用者指定

第 2 步

## 目標 Skill 的 SKILL.md

---
name: skill-derive-script
description: 給定好一個已經撰寫好 SOP 的 Skill，使用者想要針對某個步驟，去展開該步驟要委派執行的 Python 腳本，那此時就必須呼叫此 Skill。
---

# SOP

## Phase 1 -- 確認要展開腳本的步驟

1. READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`
2. THINK 標出使用者指定的那一個 Step

## 標出結果

- Phase：Phase 1 -- 確認要展開腳本的步驟
- 編號：2
- 原文：THINK 標出使用者指定的那一個 Step
```

## Bad Example

- 同一份標出紀錄在唯一對上第 2 步時，又多寫了第 1 步。

```markdown
# 標出紀錄

## 使用者指定

第 2 步

## 目標 Skill 的 SKILL.md

---
name: skill-derive-script
description: 給定好一個已經撰寫好 SOP 的 Skill，使用者想要針對某個步驟，去展開該步驟要委派執行的 Python 腳本，那此時就必須呼叫此 Skill。
---

# SOP

## Phase 1 -- 確認要展開腳本的步驟

1. READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`
2. THINK 標出使用者指定的那一個 Step

## 標出結果

- Phase：Phase 1 -- 確認要展開腳本的步驟
- 編號：2
- 原文：THINK 標出使用者指定的那一個 Step
- Phase：Phase 1 -- 確認要展開腳本的步驟
- 編號：1
- 原文：READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`
```

# Rule 2 - 沒有 SOP 時先向使用者確認

- 必須：目標 Skill 的 `SKILL.md` 沒有 `# SOP` 時，標出結果改為先向使用者確認，並且不寫任何 Step。
- 不可：沒有 `# SOP` 時仍標出一個 Step。

## Good Example

- `SKILL.md` 沒有 `# SOP`，標出結果先向使用者確認，沒有寫 Step。

```markdown
# 標出紀錄

## 使用者指定

第 2 步

## 目標 Skill 的 SKILL.md

---
name: skill-derive-script
description: 給定好一個已經撰寫好 SOP 的 Skill，使用者想要針對某個步驟，去展開該步驟要委派執行的 Python 腳本，那此時就必須呼叫此 Skill。
---

# 說明

這個 Skill 用來展開某個步驟的腳本。

## 標出結果

先向使用者確認。目標 Skill 的 `SKILL.md` 沒有 `# SOP`，不標出 Step。
```

## Bad Example

- 同一份標出紀錄在沒有 `# SOP` 時，仍標出一個 Step。

```markdown
# 標出紀錄

## 使用者指定

第 2 步

## 目標 Skill 的 SKILL.md

---
name: skill-derive-script
description: 給定好一個已經撰寫好 SOP 的 Skill，使用者想要針對某個步驟，去展開該步驟要委派執行的 Python 腳本，那此時就必須呼叫此 Skill。
---

# 說明

這個 Skill 用來展開某個步驟的腳本。

## 標出結果

- Phase：Phase 1 -- 確認要展開腳本的步驟
- 編號：2
- 原文：THINK 標出使用者指定的那一個 Step
```

# Rule 3 - 對上零個 Step 時先向使用者確認

- 必須：目標 Skill 已有 `# SOP`，但使用者的指定對不上任何編號 Step 時，標出結果改為先向使用者確認，並且不寫任何 Step。
- 不可：把 Phase 標題或其他非編號 Step 的內容標成 Step。

## Good Example

- 使用者指定的是 Phase 標題，對不上任何編號 Step，標出結果先向使用者確認。

```markdown
# 標出紀錄

## 使用者指定

Phase 1 -- 確認要展開腳本的步驟

## 目標 Skill 的 SKILL.md

---
name: skill-derive-script
description: 給定好一個已經撰寫好 SOP 的 Skill，使用者想要針對某個步驟，去展開該步驟要委派執行的 Python 腳本，那此時就必須呼叫此 Skill。
---

# SOP

## Phase 1 -- 確認要展開腳本的步驟

1. READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`
2. THINK 標出使用者指定的那一個 Step

## 標出結果

先向使用者確認。指定對不上任何編號 Step，不標出 Step。
```

## Bad Example

- 同一份標出紀錄把 Phase 標題標成一個 Step。

```markdown
# 標出紀錄

## 使用者指定

Phase 1 -- 確認要展開腳本的步驟

## 目標 Skill 的 SKILL.md

---
name: skill-derive-script
description: 給定好一個已經撰寫好 SOP 的 Skill，使用者想要針對某個步驟，去展開該步驟要委派執行的 Python 腳本，那此時就必須呼叫此 Skill。
---

# SOP

## Phase 1 -- 確認要展開腳本的步驟

1. READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`
2. THINK 標出使用者指定的那一個 Step

## 標出結果

- Phase：Phase 1 -- 確認要展開腳本的步驟
- 編號：無
- 原文：Phase 1 -- 確認要展開腳本的步驟
```

# Rule 4 - 對上超過一個 Step 時先向使用者確認

- 必須：使用者的指定對上超過一個編號 Step 時，標出結果改為先向使用者確認，列出對上的 Step，並且不從中挑一個。
- 不可：對上超過一個 Step 時自行挑一個標出。

## Good Example

- 「THINK 的那一步」對上兩個 Step，標出結果先確認並列出兩者，沒有挑一個。

```markdown
# 標出紀錄

## 使用者指定

THINK 的那一步

## 目標 Skill 的 SKILL.md

---
name: skill-derive-script
description: 給定好一個已經撰寫好 SOP 的 Skill，使用者想要針對某個步驟，去展開該步驟要委派執行的 Python 腳本，那此時就必須呼叫此 Skill。
---

# SOP

## Phase 1 -- 確認要展開腳本的步驟

1. READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`
2. THINK 標出使用者指定的那一個 Step
3. THINK 標出該 Step 目前委派了哪些 Script

## 標出結果

先向使用者確認。對上超過一個 Step，不從中挑一個。

- Phase：Phase 1 -- 確認要展開腳本的步驟
- 編號：2
- 原文：THINK 標出使用者指定的那一個 Step
- Phase：Phase 1 -- 確認要展開腳本的步驟
- 編號：3
- 原文：THINK 標出該 Step 目前委派了哪些 Script
```

## Bad Example

- 同一份標出紀錄在對上兩個 Step 時，自行挑了第 2 步。

```markdown
# 標出紀錄

## 使用者指定

THINK 的那一步

## 目標 Skill 的 SKILL.md

---
name: skill-derive-script
description: 給定好一個已經撰寫好 SOP 的 Skill，使用者想要針對某個步驟，去展開該步驟要委派執行的 Python 腳本，那此時就必須呼叫此 Skill。
---

# SOP

## Phase 1 -- 確認要展開腳本的步驟

1. READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`
2. THINK 標出使用者指定的那一個 Step
3. THINK 標出該 Step 目前委派了哪些 Script

## 標出結果

- Phase：Phase 1 -- 確認要展開腳本的步驟
- 編號：2
- 原文：THINK 標出使用者指定的那一個 Step
```
