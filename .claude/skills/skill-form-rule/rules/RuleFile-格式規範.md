# Rule 1 - 本 Form 只規範 rules 底下的檔案

- 必須：本 Form 只規範 Skill 的 `rules/` 底下的檔案。
- 不可：把本 Form 套用到 `SKILL.md`、Template 或 Script。

## Good Example

- 規則寫在 `rules/步驟規範.md`。

````markdown
rules/步驟規範.md

# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
```

## Bad Example

- 同一步做了兩件事。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`，並判斷這次是新建還是改寫
```
````

## Bad Example

- 同一份規則改寫在 `references/步驟規範.md`，不在 `rules/` 底下。

````markdown
references/步驟規範.md

# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
```

## Bad Example

- 同一步做了兩件事。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`，並判斷這次是新建還是改寫
```
````

# Rule 2 - RuleFile 的第一行必須是 Rule 1 標題

- 必須：RuleFile 的第一行是 `# Rule 1 - <Rule name>`。
- 不可：第一行之前出現前言、檔名標題或其他 Markdown。

## Good Example

- 第一行就是 `# Rule 1 - ...`，沒有前言。

````markdown
# Rule 1 - SKILL.md 在 frontmatter 之後的第一行必須是 # SOP

- 必須：`SKILL.md` 在 YAML frontmatter 之後的第一行是 `# SOP`。
- 不可：`# SOP` 上方出現任何 Markdown 內容。

## Good Example

- frontmatter 後直接進入 `# SOP`。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
```

## Bad Example

- `# SOP` 上方多了標題與說明。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# skill-form-sop

把 Skill 的流程寫成固定格式的 SOP。

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
```
````

## Bad Example

- 同一份 RuleFile 前面多了檔名標題與前言，第一行不再是 `# Rule 1 - ...`。

````markdown
# SOP 格式規範

寫入或檢查任何 Skill 的 `# SOP` 時遵守本規則。

# Rule 1 - SKILL.md 在 frontmatter 之後的第一行必須是 # SOP

- 必須：`SKILL.md` 在 YAML frontmatter 之後的第一行是 `# SOP`。
- 不可：`# SOP` 上方出現任何 Markdown 內容。

## Good Example

- frontmatter 後直接進入 `# SOP`。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
```

## Bad Example

- `# SOP` 上方多了標題與說明。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# skill-form-sop

把 Skill 的流程寫成固定格式的 SOP。

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
```
````

# Rule 3 - Rule 編號從 1 起連續

- 可以：一份 RuleFile 包含多條規則。
- 必須：每條規則使用 `# Rule N - <Rule name>`。
- 必須：N 從 1 起連續編號。
- 不可：跳號或重複編號。

## Good Example

- 同一份檔有兩條規則，編號從 1 起連續。

````markdown
# Rule 1 - SKILL.md 只能有一個 # SOP

- 必須：每個 Skill 的 `SKILL.md` 只能有一個 `# SOP` section，作為流程脊椎。
- 不可：同一份 `SKILL.md` 出現第二個 `# SOP`。

## Good Example

- 全檔只有一個 `# SOP`。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
```

## Bad Example

- 全檔沒有 `# SOP`。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
```

# Rule 2 - 每個 Phase 從 1 起連續編號

- 必須：N 從 1 起連續編號。
- 不可：跳號或重複編號。

## Good Example

- Phase 從 1 起連續編號。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`

## Phase 2 -- 切出 Phase 與 Step

1. THINK 依 rules/sop-格式規範.md 切出 Phase 與 Step
```

## Bad Example

- 第二個 Phase 寫成 `## Phase 3`，編號不連續。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`

## Phase 3 -- 切出 Phase 與 Step

1. THINK 依 rules/sop-格式規範.md 切出 Phase 與 Step
```
````

## Bad Example

- 同一份檔的第二條規則寫成 `# Rule 3`，編號不連續。

````markdown
# Rule 1 - SKILL.md 只能有一個 # SOP

- 必須：每個 Skill 的 `SKILL.md` 只能有一個 `# SOP` section，作為流程脊椎。
- 不可：同一份 `SKILL.md` 出現第二個 `# SOP`。

## Good Example

- 全檔只有一個 `# SOP`。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
```

## Bad Example

- 全檔沒有 `# SOP`。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
```

# Rule 3 - 每個 Phase 從 1 起連續編號

- 必須：N 從 1 起連續編號。
- 不可：跳號或重複編號。

## Good Example

- Phase 從 1 起連續編號。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`

## Phase 2 -- 切出 Phase 與 Step

1. THINK 依 rules/sop-格式規範.md 切出 Phase 與 Step
```

## Bad Example

- 第二個 Phase 寫成 `## Phase 3`，編號不連續。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`

## Phase 3 -- 切出 Phase 與 Step

1. THINK 依 rules/sop-格式規範.md 切出 Phase 與 Step
```
````

# Rule 4 - Rule name 只寫這條規則要守住的那一件事

- 必須：`<Rule name>` 寫這條規則要守住的那一件事。
- 不可：同一個 `<Rule name>` 同時寫兩件要守住的事。

## Good Example

- 名稱只寫「每個 Step 只做一個動作」這一件事。

````markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
- 不可：同一步同時做兩個動作。

## Good Example

- 一步只做一件事。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```

## Bad Example

- 同一步同時讀檔又判斷。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`，並判斷這次是新建還是改寫
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```
````

## Bad Example

- 同一條規則的名稱同時寫了「只做一個動作」與「動詞只能是固定四個」。

````markdown
# Rule 1 - 每個 Step 只做一個動作，且動詞只能是 READ、WRITE、THINK、DELEGATE

- 必須：每個 Step 只做一個動作。
- 不可：同一步同時做兩個動作。

## Good Example

- 一步只做一件事。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```

## Bad Example

- 同一步同時讀檔又判斷。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`，並判斷這次是新建還是改寫
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```
````

# Rule 5 - 每條規則以條列寫出描述

- 必須：規則標題下方用條列寫出要遵守的描述。
- 必須：描述用語遵守 [約束用語規範.md](約束用語規範.md)。
- 可以：需要對照資料時，用 markdown table。
- 可以：需要展示格式定義時，用 code section。

## Good Example

- 描述用條列寫出，並依約束用語規範標出強度。

````markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。
- 必須：每個 Step 只做一個動作。
- 可以：在行為裡補充條件，例如「若檔案還不存在，改 READ 使用者給的需求」。

## Good Example

- 一步只做一件事。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```

## Bad Example

- 同一步同時讀檔又判斷。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`，並判斷這次是新建還是改寫
```
````

## Bad Example

- 同一條規則拿掉條列描述，標題下直接進入 Example。

````markdown
# Rule 1 - 每個 Step 只做一個動作

## Good Example

- 一步只做一件事。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```

## Bad Example

- 同一步同時讀檔又判斷。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`，並判斷這次是新建還是改寫
```
````

# Rule 6 - 每條規則必須同時有 Good Example 與 Bad Example

- 必須：每條規則在描述之後，依序出現 `## Good Example` 與 `## Bad Example`。
- 必須：Good Example 與 Bad Example 都存在。

## Good Example

- 描述之後先 Good、再 Bad。

````markdown
# Rule 1 - Step 動詞只能是 READ、WRITE、THINK、DELEGATE

- 必須：每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。
- 必須：動詞只能是 `READ`、`WRITE`、`THINK`、`DELEGATE`。

## Good Example

- 動詞是允許的四個之一，且全大寫。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```

## Bad Example

- 動詞寫成 `Read`，不是允許的全大寫寫法。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. Read 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```
````

## Bad Example

- 同一條規則只有 Good Example，缺少 Bad Example。

````markdown
# Rule 1 - Step 動詞只能是 READ、WRITE、THINK、DELEGATE

- 必須：每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。
- 必須：動詞只能是 `READ`、`WRITE`、`THINK`、`DELEGATE`。

## Good Example

- 動詞是允許的四個之一，且全大寫。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```
````

# Rule 7 - Good Example 與 Bad Example 都要有短說明

- 必須：Good Example 先用一條短說明點出這個案例為何合格。
- 必須：Bad Example 先用一條短說明點出相對 Good Example 的差異或違反之處。
- 不可：Good Example 或 Bad Example 省略短說明。

## Good Example

- 兩段 Example 都先有一條短說明。

````markdown
# Rule 1 - Step 動詞只能是 READ、WRITE、THINK、DELEGATE

- 必須：每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。
- 必須：動詞只能是 `READ`、`WRITE`、`THINK`、`DELEGATE`。

## Good Example

- 動詞是允許的四個之一，且全大寫。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```

## Bad Example

- 動詞寫成 `Read`，不是允許的全大寫寫法。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. Read 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```
````

## Bad Example

- 同一條規則的兩段 Example 都省略了短說明。

````markdown
# Rule 1 - Step 動詞只能是 READ、WRITE、THINK、DELEGATE

- 必須：每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。
- 必須：動詞只能是 `READ`、`WRITE`、`THINK`、`DELEGATE`。

## Good Example

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```

## Bad Example

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. Read 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```
````

# Rule 8 - Example 案例本體必須包在 Code Section 裡

- 必須：Good Example 與 Bad Example 的案例本體都包在 code section 裡。
- 不可：把案例本體寫在 code section 外面。

## Good Example

- 短說明之後，案例本體包在 code section 裡。

````markdown
# Rule 1 - SOP 只描述流程動作

- 必須：SOP 只描述流程動作。
- 不可：把規則全文、樣板全文、腳本實作寫進 SOP。

## Good Example

- SOP 只保留流程步驟，規則改以路徑引用。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 2 -- 切出 Phase 與 Step

1. THINK 依 rules/sop-格式規範.md 切出 Phase 與 Step
```

## Bad Example

- 規則全文被寫進 SOP。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 2 -- 切出 Phase 與 Step

1. THINK 每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。動詞只能是 READ、WRITE、THINK、DELEGATE。每個 Step 只做一個動作。
```
````

## Bad Example

- 同一條規則的案例本體寫在 code section 外面。

````markdown
# Rule 1 - SOP 只描述流程動作

- 必須：SOP 只描述流程動作。
- 不可：把規則全文、樣板全文、腳本實作寫進 SOP。

## Good Example

- SOP 只保留流程步驟，規則改以路徑引用。

---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 2 -- 切出 Phase 與 Step

1. THINK 依 rules/sop-格式規範.md 切出 Phase 與 Step

## Bad Example

- 規則全文被寫進 SOP。

---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 2 -- 切出 Phase 與 Step

1. THINK 每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。動詞只能是 READ、WRITE、THINK、DELEGATE。每個 Step 只做一個動作。
````

# Rule 9 - Example 必須貼出完整檔案片段

- 必須：Example 貼出完整檔案片段，讓人看得出這條規則有沒有被遵守。
- 不可：只用抽象說明取代案例本體。

## Good Example

- code section 內貼出完整 `SKILL.md` 片段。

````markdown
# Rule 1 - SOP 只描述流程動作

- 必須：SOP 只描述流程動作。
- 不可：把規則全文、樣板全文、腳本實作寫進 SOP。

## Good Example

- SOP 只保留流程步驟，規則改以路徑引用。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 2 -- 切出 Phase 與 Step

1. THINK 依 rules/sop-格式規範.md 切出 Phase 與 Step
```

## Bad Example

- 規則全文被寫進 SOP。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 2 -- 切出 Phase 與 Step

1. THINK 每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。動詞只能是 READ、WRITE、THINK、DELEGATE。每個 Step 只做一個動作。
```
````

## Bad Example

- 同一條規則只用抽象說明取代完整檔案片段。

````markdown
# Rule 1 - SOP 只描述流程動作

- 必須：SOP 只描述流程動作。
- 不可：把規則全文、樣板全文、腳本實作寫進 SOP。

## Good Example

- SOP 只保留流程步驟，規則改以路徑引用。

```markdown
SOP 只保留流程步驟，規則改以路徑引用。
```

## Bad Example

- 規則全文被寫進 SOP。

```markdown
規則全文被寫進 SOP。
```
````

# Rule 10 - Good Example 與 Bad Example 必須是對照組

- 必須：同一條規則的 Good Example 與 Bad Example 使用同一份檔案片段。
- 必須：Bad Example 只改這條規則要判定的那一處，其餘內容與 Good Example 相同。
- 不可：Good Example 與 Bad Example 各展示互不相關的檔案片段。
- 不可：Bad Example 連帶改動這條規則沒有要判定的內容。

## Good Example

- Good 與 Bad 用同一份 `SKILL.md`，Bad 只把動詞改成未允許的寫法。

````markdown
# Rule 1 - Step 動詞只能是 READ、WRITE、THINK、DELEGATE

- 必須：每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。
- 必須：動詞只能是 `READ`、`WRITE`、`THINK`、`DELEGATE`。

## Good Example

- 動詞是允許的四個之一，且全大寫。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```

## Bad Example

- 動詞寫成 `Read`，不是允許的全大寫寫法。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. Read 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```
````

## Bad Example

- 同一條規則的 Bad Example 換成另一份片段，並同時改了動詞以外的內容。

````markdown
# Rule 1 - Step 動詞只能是 READ、WRITE、THINK、DELEGATE

- 必須：每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。
- 必須：動詞只能是 `READ`、`WRITE`、`THINK`、`DELEGATE`。

## Good Example

- 動詞是允許的四個之一，且全大寫。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```

## Bad Example

- 動詞寫成 `Read`，不是允許的全大寫寫法。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 2 -- 切出 Phase 與 Step

1. Think 依 rules/sop-格式規範.md 切出 Phase 與 Step
2. CHECK 依工作先後切出 Phase 與 Step
```
````

# Rule 11 - 每條規則只有一組 Good Example 與 Bad Example

- 必須：每條規則只有一組 Good Example 與 Bad Example。
- 必須：若需要另一組 Good Example 與 Bad Example 才能呈現這條規則的例子，拆成另一條規則。
- 不可：同一條規則出現多個 `## Good Example`。
- 不可：同一條規則出現多個 `## Bad Example`。

## Good Example

- 這條規則只有一組 Good Example 與 Bad Example。

````markdown
# Rule 1 - Step 動詞只能是 READ、WRITE、THINK、DELEGATE

- 必須：每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。
- 必須：動詞只能是 `READ`、`WRITE`、`THINK`、`DELEGATE`。

## Good Example

- 動詞是允許的四個之一，且全大寫。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```

## Bad Example

- 動詞寫成 `Read`，不是允許的全大寫寫法。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. Read 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```
````

## Bad Example

- 同一條規則多了一個 `## Bad Example`，出現兩組對照。

````markdown
# Rule 1 - Step 動詞只能是 READ、WRITE、THINK、DELEGATE

- 必須：每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。
- 必須：動詞只能是 `READ`、`WRITE`、`THINK`、`DELEGATE`。

## Good Example

- 動詞是允許的四個之一，且全大寫。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```

## Bad Example

- 動詞寫成 `Read`，不是允許的全大寫寫法。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. Read 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```

## Bad Example

- 動詞寫成 `CHECK`，不是允許的四個動詞。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. CHECK 目標 Skill 的 `SKILL.md`
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```
````
