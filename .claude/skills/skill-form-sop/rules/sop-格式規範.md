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

1. READ 目標 Skill 的 `SKILL.md`；若檔案還不存在，改 READ 使用者給的需求、對話紀錄與既有產出
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
3. THINK 用一句話寫下目標 Skill 的職責
```

## Bad Example

- 同一份 `SKILL.md` 多了第二個 `# SOP`。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`；若檔案還不存在，改 READ 使用者給的需求、對話紀錄與既有產出
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
3. THINK 用一句話寫下目標 Skill 的職責

# SOP
```

# Rule 2 - SKILL.md 在 frontmatter 之後的第一行必須是 # SOP

- 必須：`SKILL.md` 在 frontmatter 之後的第一行是 `# SOP`。
- 可以：YAML frontmatter 出現在 `# SOP` 之前。
- 不可：`# SOP` 上方出現任何 Markdown 內容。

## Good Example

- frontmatter 之後第一行就是 `# SOP`。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`；若檔案還不存在，改 READ 使用者給的需求、對話紀錄與既有產出
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
3. THINK 用一句話寫下目標 Skill 的職責
```

## Bad Example

- 同一份 `SKILL.md` 在 `# SOP` 上方多了標題。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# skill-form-sop

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`；若檔案還不存在，改 READ 使用者給的需求、對話紀錄與既有產出
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
3. THINK 用一句話寫下目標 Skill 的職責
```

# Rule 3 - 每個 Phase 使用固定標題

- 必須：每個 Phase 使用 `## Phase N -- <phase 標題>`。
- 不可：Phase 標題省略 `--`，或改用其他層級標題。

## Good Example

- Phase 標題使用 `## Phase N -- <phase 標題>`。

```markdown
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
```

## Bad Example

- 同一份 `SKILL.md` 的第二段寫成 `## Phase 2: 切出 Phase 與 Step`，沒有使用固定標題格式。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`；若檔案還不存在，改 READ 使用者給的需求、對話紀錄與既有產出
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
3. THINK 用一句話寫下目標 Skill 的職責

## Phase 2: 切出 Phase 與 Step

1. THINK 依 [rules/sop-路徑規範.md](rules/sop-路徑規範.md) 切出 Phase 與 Step
2. THINK 依已載入的路徑規範，標出哪些 Step 用到 Rule File、Template、Script 或其他 SOP 會載入的檔；第一次用到時寫出路徑並載入，之後再用到時點名已載入的檔
```

# Rule 4 - 每個 Phase 從 1 起連續編號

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

1. READ 目標 Skill 的 `SKILL.md`；若檔案還不存在，改 READ 使用者給的需求、對話紀錄與既有產出
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
3. THINK 用一句話寫下目標 Skill 的職責

## Phase 2 -- 切出 Phase 與 Step

1. THINK 依 [rules/sop-路徑規範.md](rules/sop-路徑規範.md) 切出 Phase 與 Step
2. THINK 依已載入的路徑規範，標出哪些 Step 用到 Rule File、Template、Script 或其他 SOP 會載入的檔；第一次用到時寫出路徑並載入，之後再用到時點名已載入的檔
```

## Bad Example

- 同一份 `SKILL.md` 的第二段寫成 `## Phase 3`，編號不連續。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`；若檔案還不存在，改 READ 使用者給的需求、對話紀錄與既有產出
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
3. THINK 用一句話寫下目標 Skill 的職責

## Phase 3 -- 切出 Phase 與 Step

1. THINK 依 [rules/sop-路徑規範.md](rules/sop-路徑規範.md) 切出 Phase 與 Step
2. THINK 依已載入的路徑規範，標出哪些 Step 用到 Rule File、Template、Script 或其他 SOP 會載入的檔；第一次用到時寫出路徑並載入，之後再用到時點名已載入的檔
```

# Rule 5 - 每個 Phase 只完成一件階段性的事

- 必須：每個 Phase 只完成一件階段性的事。
- 不可：同一段同時做確認對象、切步驟與寫入。

## Good Example

- Phase 1 只確認對象，Phase 2 只切步驟。

```markdown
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
```

## Bad Example

- 同一份 `SKILL.md` 的 Phase 2 同時切步驟又寫入 SOP。

```markdown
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
3. WRITE 把 `# SOP` 寫入目標 Skill 的 `SKILL.md`
```

# Rule 6 - Phase 標題寫成這一段要做什麼

- 必須：Phase 標題寫成這一段要做什麼。
- 不可：Phase 標題只寫空泛動作，例如「處理一下」。

## Good Example

- Phase 標題寫出這一段要確認對象、切出步驟。

```markdown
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
```

## Bad Example

- 同一份 `SKILL.md` 的 Phase 2 標題寫成「處理一下」，看不出這一段要做什麼。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`；若檔案還不存在，改 READ 使用者給的需求、對話紀錄與既有產出
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
3. THINK 用一句話寫下目標 Skill 的職責

## Phase 2 -- 處理一下

1. THINK 依 [rules/sop-路徑規範.md](rules/sop-路徑規範.md) 切出 Phase 與 Step
2. THINK 依已載入的路徑規範，標出哪些 Step 用到 Rule File、Template、Script 或其他 SOP 會載入的檔；第一次用到時寫出路徑並載入，之後再用到時點名已載入的檔
```

# Rule 7 - 每個 Step 使用固定格式

- 必須：每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。
- 不可：Step 省略編號，或改用其他清單寫法。

## Good Example

- 每一步都使用 `N. <動詞> <此步驟要做的行為>`。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 4 -- 檢查剛寫好的 SOP

1. READ 剛寫入的兩份 `# SOP`
2. THINK 對照已載入的路徑規範與格式規範，找出不合格處
3. WRITE 依已載入的格式規範，把不合格處改回兩份 SOP，保持一致
4. READ 剛改回的 `# SOP`
5. THINK 若仍不合格，回到本 Phase 第 2 步
```

## Bad Example

- 同一份 `SKILL.md` 的第一步寫成 `- READ ...`，沒有使用固定格式。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 4 -- 檢查剛寫好的 SOP

- READ 剛寫入的兩份 `# SOP`
2. THINK 對照已載入的路徑規範與格式規範，找出不合格處
3. WRITE 依已載入的格式規範，把不合格處改回兩份 SOP，保持一致
4. READ 剛改回的 `# SOP`
5. THINK 若仍不合格，回到本 Phase 第 2 步
```

# Rule 8 - Step 動詞只能是 READ、WRITE、THINK、DELEGATE

- 必須：動詞只能是 `READ`、`WRITE`、`THINK`、`DELEGATE`。
- 不可：動詞使用未允許的寫法，例如 `Read`、`CHECK`。

| 動詞 | 意義 |
|---|---|
| `READ` | 讀檔或讀輸入 |
| `WRITE` | 寫檔或寫產出 |
| `THINK` | 做判斷與切分 |
| `DELEGATE` | 把這一步交給 Script 或其他 Skill |

## Good Example

- 每一步都以允許的全大寫動詞開頭。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 4 -- 檢查剛寫好的 SOP

1. READ 剛寫入的兩份 `# SOP`
2. THINK 對照已載入的路徑規範與格式規範，找出不合格處
3. WRITE 依已載入的格式規範，把不合格處改回兩份 SOP，保持一致
4. READ 剛改回的 `# SOP`
5. THINK 若仍不合格，回到本 Phase 第 2 步
```

## Bad Example

- 同一份 `SKILL.md` 的第一步動詞寫成 `Read`，不是允許的全大寫寫法。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 4 -- 檢查剛寫好的 SOP

1. Read 剛寫入的兩份 `# SOP`
2. THINK 對照已載入的路徑規範與格式規範，找出不合格處
3. WRITE 依已載入的格式規範，把不合格處改回兩份 SOP，保持一致
4. READ 剛改回的 `# SOP`
5. THINK 若仍不合格，回到本 Phase 第 2 步
```

# Rule 9 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
- 不可：同一步同時做兩個動作。
- 可以：在行為裡補充條件，例如「若檔案還不存在，改 READ 使用者給的需求」。

## Good Example

- 每一步只做一個動作。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`；若檔案還不存在，改 READ 使用者給的需求、對話紀錄與既有產出
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```

## Bad Example

- 同一份 `SKILL.md` 的第一步同時讀檔又判斷。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`；若檔案還不存在，改 READ 使用者給的需求、對話紀錄與既有產出，並判斷這次是新建 SOP，還是改寫既有 SOP
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP
```

# Rule 10 - Step 行為寫到 AI 能直接執行

- 必須：行為寫到 AI 能直接執行：要讀什麼、想什麼、產出什麼，或委派給誰。
- 不可：只寫空泛動作，例如「處理一下」或「做好檢查」。

## Good Example

- 每一步都寫出要讀什麼、判斷什麼或寫回什麼。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 4 -- 檢查剛寫好的 SOP

1. READ 剛寫入的兩份 `# SOP`
2. THINK 對照已載入的路徑規範與格式規範，找出不合格處
3. WRITE 依已載入的格式規範，把不合格處改回兩份 SOP，保持一致
```

## Bad Example

- 同一份 `SKILL.md` 的第二步只寫「做好檢查」，看不出要判斷什麼。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 4 -- 檢查剛寫好的 SOP

1. READ 剛寫入的兩份 `# SOP`
2. THINK 做好檢查
3. WRITE 依已載入的格式規範，把不合格處改回兩份 SOP，保持一致
```

# Rule 11 - SOP 只描述流程動作

- 必須：SOP 只描述流程動作。
- 不可：把規則全文、樣板全文、腳本實作寫進 SOP。

## Good Example

- SOP 只保留流程步驟，內容留在 SOP 會載入的檔。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 2 -- 切出 Phase 與 Step

1. THINK 依 [rules/sop-路徑規範.md](rules/sop-路徑規範.md) 切出 Phase 與 Step
2. THINK 依已載入的路徑規範，標出哪些 Step 用到 Rule File、Template、Script 或其他 SOP 會載入的檔；第一次用到時寫出路徑並載入，之後再用到時點名已載入的檔

## Phase 3 -- 寫入 SOP

1. WRITE 依 [rules/sop-格式規範.md](rules/sop-格式規範.md) 把 `# SOP` 寫入目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`，兩邊內容一致
```

## Bad Example

- 同一份 `SKILL.md` 把規則全文寫進 Phase 2 的第二步。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 2 -- 切出 Phase 與 Step

1. THINK 依 [rules/sop-路徑規範.md](rules/sop-路徑規範.md) 切出 Phase 與 Step
2. THINK 每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。動詞只能是 READ、WRITE、THINK、DELEGATE。每個 Step 只做一個動作。

## Phase 3 -- 寫入 SOP

1. WRITE 依 [rules/sop-格式規範.md](rules/sop-格式規範.md) 把 `# SOP` 寫入目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`，兩邊內容一致
```
