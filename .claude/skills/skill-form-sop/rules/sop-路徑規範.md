# Rule 1 - SOP 只保留最短可執行步驟

- 必須：SOP 只保留完成該 Skill 職責所需的最短可執行步驟。
- 不可：加入沒有新的讀取、寫入、判斷或委派結果的步驟。
- 不可：為了銜接 Phase、宣告完成或重述前文而增加步驟。

## Good Example

- 每一步都在做完成職責所需的事，沒有銜接或宣告用的多餘步驟。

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

## Phase 3 -- 寫入 SOP

1. WRITE 依 [rules/sop-格式規範.md](rules/sop-格式規範.md) 把 `# SOP` 寫入目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`，兩邊內容一致
```

## Bad Example

- 同一份 `SKILL.md` 在寫入之後多了「進入下一 Phase」，這一步沒有新的執行結果。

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

## Phase 3 -- 寫入 SOP

1. WRITE 依 [rules/sop-格式規範.md](rules/sop-格式規範.md) 把 `# SOP` 寫入目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`，兩邊內容一致
2. THINK 寫入完成後進入下一 Phase
```

# Rule 2 - 不可出現前情提要型 Step

- 不可：Step 只回顧已完成的工作、重述前文，或宣告即將進入的 Phase。
- 必須：每個 Step 都做出當下要執行的讀取、寫入、判斷或委派。

## Good Example

- 寫入之後直接進入檢查；檢查段的每一步都在讀、判斷或改回。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 3 -- 寫入 SOP

1. WRITE 依 [rules/sop-格式規範.md](rules/sop-格式規範.md) 把 `# SOP` 寫入目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`，兩邊內容一致

## Phase 4 -- 檢查剛寫好的 SOP

1. READ 剛寫入的兩份 `# SOP`
2. THINK 對照已載入的路徑規範與格式規範，找出不合格處
3. WRITE 依已載入的格式規範，把不合格處改回兩份 SOP，保持一致
```

## Bad Example

- 同一份 `SKILL.md` 多了「寫入完成後進入 Phase 4」，只在回顧進度並宣告下一階段。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 3 -- 寫入 SOP

1. WRITE 依 [rules/sop-格式規範.md](rules/sop-格式規範.md) 把 `# SOP` 寫入目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`，兩邊內容一致
2. THINK 寫入完成後進入 Phase 4；未完成 Phase 4 不得宣告完成

## Phase 4 -- 檢查剛寫好的 SOP

1. READ 剛寫入的兩份 `# SOP`
2. THINK 對照已載入的路徑規範與格式規範，找出不合格處
3. WRITE 依已載入的格式規範，把不合格處改回兩份 SOP，保持一致
```

# Rule 3 - 不可預先把會載入的檔講一輪

- 必須：SOP 會載入的檔包含 Rule File、Template、Script，以及其他 SOP 用到時才載入的檔。
- 不可：在真正需要依該檔做事之前，先用 Step 摘要、複述或講解該檔內容。
- 必須：該檔內容留在該檔；SOP 在用到該檔時載入或點名它，再直接做當下的判斷、寫入、套用或執行。

## Good Example

- 切步驟的那一步提到路徑規範，沒有先把該檔內容講一輪。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 2 -- 切出 Phase 與 Step

1. THINK 依 [rules/sop-路徑規範.md](rules/sop-路徑規範.md) 切出 Phase 與 Step
2. THINK 依已載入的路徑規範，標出哪些 Step 用到 Rule File、Template、Script 或其他 SOP 會載入的檔；第一次用到時寫出路徑並載入，之後再用到時點名已載入的檔
```

## Bad Example

- 同一份 `SKILL.md` 先用 THINK 把該檔內容講一輪，才開始切步驟。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 2 -- 切出 Phase 與 Step

1. THINK 先說明規則：SOP 要走最短路徑，不可出現前情提要型 Step，SOP 會載入的檔只在用到的那一步被提到
2. THINK 依 [rules/sop-路徑規範.md](rules/sop-路徑規範.md) 切出 Phase 與 Step
3. THINK 依已載入的路徑規範，標出哪些 Step 用到 Rule File、Template、Script 或其他 SOP 會載入的檔；第一次用到時寫出路徑並載入，之後再用到時點名已載入的檔
```

# Rule 4 - 會載入的檔第一次用到時以路徑載入

- 必須：第一次真正依 SOP 會載入的檔做判斷、寫入、套用或執行時，在該步寫出路徑並載入該檔。
- 不可：為了讀取 SOP 會載入的檔，另外設置專門的 Phase 或獨立的 `READ` Step。

## Good Example

- 第一次用到時，在該步寫出路徑並載入。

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

## Phase 4 -- 檢查剛寫好的 SOP

1. READ 剛寫入的兩份 `# SOP`
2. THINK 對照已載入的路徑規範與格式規範，找出不合格處
```

## Bad Example

- 同一份 `SKILL.md` 先用獨立的 `READ` Step 讀該檔，下一步才開始切步驟或寫入。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 2 -- 切出 Phase 與 Step

1. READ 本 skill 目錄下的 [rules/sop-路徑規範.md](rules/sop-路徑規範.md)
2. THINK 依 [rules/sop-路徑規範.md](rules/sop-路徑規範.md) 切出 Phase 與 Step
3. THINK 依已載入的路徑規範，標出哪些 Step 用到 Rule File、Template、Script 或其他 SOP 會載入的檔；第一次用到時寫出路徑並載入，之後再用到時點名已載入的檔

## Phase 3 -- 寫入 SOP

1. READ 本 skill 目錄下的 [rules/sop-格式規範.md](rules/sop-格式規範.md)
2. WRITE 依 [rules/sop-格式規範.md](rules/sop-格式規範.md) 把 `# SOP` 寫入目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`，兩邊內容一致

## Phase 4 -- 檢查剛寫好的 SOP

1. READ 剛寫入的兩份 `# SOP`
2. THINK 對照已載入的路徑規範與格式規範，找出不合格處
```

# Rule 5 - 已載入的檔之後只點名

- 必須：同一份 SOP 會載入的檔已經載入之後，後續再用到時點名該檔。
- 不可：已經載入過的 SOP 會載入的檔再次寫成會觸發重讀的路徑，或再次載入。

## Good Example

- 後面再用到時點名已載入的檔，不再重讀。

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

## Phase 4 -- 檢查剛寫好的 SOP

1. READ 剛寫入的兩份 `# SOP`
2. THINK 對照已載入的路徑規範與格式規範，找出不合格處
```

## Bad Example

- 同一份 `SKILL.md` 在 Phase 4 再次寫出路徑，會觸發重讀。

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

## Phase 4 -- 檢查剛寫好的 SOP

1. READ 剛寫入的兩份 `# SOP`
2. THINK 對照 [rules/sop-路徑規範.md](rules/sop-路徑規範.md) 與 [rules/sop-格式規範.md](rules/sop-格式規範.md)，找出不合格處
```

# Rule 6 - 會載入的檔在需要用到的那一步才載入

- 必須：SOP 會載入的檔在需要依它做事的那一步才載入。
- 不可：在流程開始時，或在尚不需要該檔時，先把全部 SOP 會載入的檔讀完或點名。

## Good Example

- 切路徑時才載入路徑規範；寫入時才載入格式規範。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 目標 Skill 的 `SKILL.md`；若檔案還不存在，改 READ 使用者給的需求、對話紀錄與既有產出
2. THINK 判斷這次是新建 SOP，還是改寫既有 SOP

## Phase 2 -- 切出 Phase 與 Step

1. THINK 依 [rules/sop-路徑規範.md](rules/sop-路徑規範.md) 切出 Phase 與 Step

## Phase 3 -- 寫入 SOP

1. WRITE 依 [rules/sop-格式規範.md](rules/sop-格式規範.md) 把 `# SOP` 寫入目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`，兩邊內容一致

## Phase 4 -- 檢查剛寫好的 SOP

1. READ 剛寫入的兩份 `# SOP`
2. THINK 對照已載入的路徑規範與格式規範，找出不合格處
```

## Bad Example

- 同一份 `SKILL.md` 在 Phase 1 尚未需要依該檔做事，就先把兩份 SOP 會載入的檔全部讀完。

```markdown
---
name: skill-form-sop
description: 當要撰寫 Skill 時，只要涉及到流程 (SOP) 的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 SOP 對象

1. READ 本 skill 目錄下的 [rules/sop-路徑規範.md](rules/sop-路徑規範.md)
2. READ 本 skill 目錄下的 [rules/sop-格式規範.md](rules/sop-格式規範.md)
3. READ 目標 Skill 的 `SKILL.md`；若檔案還不存在，改 READ 使用者給的需求、對話紀錄與既有產出
4. THINK 判斷這次是新建 SOP，還是改寫既有 SOP

## Phase 2 -- 切出 Phase 與 Step

1. THINK 依 [rules/sop-路徑規範.md](rules/sop-路徑規範.md) 切出 Phase 與 Step

## Phase 3 -- 寫入 SOP

1. WRITE 依 [rules/sop-格式規範.md](rules/sop-格式規範.md) 把 `# SOP` 寫入目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `SKILL.md`，兩邊內容一致

## Phase 4 -- 檢查剛寫好的 SOP

1. READ 剛寫入的兩份 `# SOP`
2. THINK 對照已載入的路徑規範與格式規範，找出不合格處
```

# Rule 7 - DELEGATE Step 寫出路徑

- 必須：若某 Step 需要執行腳本或其他 Skill，在該 `DELEGATE` Step 寫出路徑。
- 不可：`DELEGATE` Step 只寫交給誰，卻不寫路徑。

## Good Example

- `DELEGATE` 寫出 `skill-form-sop` 的路徑。

```markdown
---
name: skill-form-rule
description: 當要撰寫 Skill 時，只要涉及到 rules/ 底下 RuleFile 的撰寫，就必須使用此 Skill。未驗證。
---

# SOP

## Phase 5 -- 若 SOP 提到的路徑失效則交給 skill-form-sop 改寫

1. READ 目標 Skill 兩邊的 `SKILL.md`
2. THINK 依已載入的切分規範，判斷拆分或合併是否使 SOP 提到的 RuleFile 路徑失效
3. DELEGATE 若路徑失效，把 SOP 改寫交給 [skill-form-sop](../skill-form-sop/SKILL.md)
```

## Bad Example

- 同一份 `SKILL.md` 的 `DELEGATE` 只寫交給 `skill-form-sop`，沒有寫出路徑。

```markdown
---
name: skill-form-rule
description: 當要撰寫 Skill 時，只要涉及到 rules/ 底下 RuleFile 的撰寫，就必須使用此 Skill。未驗證。
---

# SOP

## Phase 5 -- 若 SOP 提到的路徑失效則交給 skill-form-sop 改寫

1. READ 目標 Skill 兩邊的 `SKILL.md`
2. THINK 依已載入的切分規範，判斷拆分或合併是否使 SOP 提到的 RuleFile 路徑失效
3. DELEGATE 若路徑失效，把 SOP 改寫交給 skill-form-sop
```

# Rule 8 - DELEGATE Step 寫出執行時機

- 必須：若某 Step 需要執行腳本或其他 Skill，在該 `DELEGATE` Step 寫出執行時機。
- 不可：`DELEGATE` Step 只寫交給誰，卻不寫何時執行。

## Good Example

- `DELEGATE` 寫出「若路徑失效」這個執行時機。

```markdown
---
name: skill-form-rule
description: 當要撰寫 Skill 時，只要涉及到 rules/ 底下 RuleFile 的撰寫，就必須使用此 Skill。未驗證。
---

# SOP

## Phase 5 -- 若 SOP 提到的路徑失效則交給 skill-form-sop 改寫

1. READ 目標 Skill 兩邊的 `SKILL.md`
2. THINK 依已載入的切分規範，判斷拆分或合併是否使 SOP 提到的 RuleFile 路徑失效
3. DELEGATE 若路徑失效，把 SOP 改寫交給 [skill-form-sop](../skill-form-sop/SKILL.md)
```

## Bad Example

- 同一份 `SKILL.md` 的 `DELEGATE` 沒有寫出何時執行。

```markdown
---
name: skill-form-rule
description: 當要撰寫 Skill 時，只要涉及到 rules/ 底下 RuleFile 的撰寫，就必須使用此 Skill。未驗證。
---

# SOP

## Phase 5 -- 若 SOP 提到的路徑失效則交給 skill-form-sop 改寫

1. READ 目標 Skill 兩邊的 `SKILL.md`
2. THINK 依已載入的切分規範，判斷拆分或合併是否使 SOP 提到的 RuleFile 路徑失效
3. DELEGATE 把 SOP 改寫交給 [skill-form-sop](../skill-form-sop/SKILL.md)
```
