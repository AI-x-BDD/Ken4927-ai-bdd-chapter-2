# Rule 1 - description 同時寫出做什麼與何時觸發

- 必須：`description` 寫出這支 Skill 做什麼，以及何時該被使用。
- 不可：`description` 只寫名稱，或只寫用途、不寫觸發時機。

## Good Example

- `description` 同時寫出編排創建／優化，以及何時必須使用。

```markdown
---
name: skill-engineering
description: 編排 skill-form-sop、skill-derive-rule、skill-derive-template 與 skill-derive-script，以模組化方式創建新 Skill 或優化既有 Skill。當使用者要創建 Skill、改寫或優化既有 Skill、把既有 Skill 收成 SOP 與按需載入的部位、或對某次 Skill 產出不滿意並要求找出根因時，就必須使用此 Skill。
---
```

## Bad Example

- 同一份 frontmatter 的 `description` 只寫名稱。

```markdown
---
name: skill-engineering
description: skill-engineering
---
```

# Rule 2 - description 寫入目標 Skill 的 SKILL.md

- 必須：`description` 寫入目標 Skill 的 `SKILL.md`。
- 不可：把 `description` 寫入目標 Skill 目錄以外的 `SKILL.md`。

## Good Example

- `description` 寫入目標 Skill 的 `SKILL.md`。

```markdown
SKILL.md

---
name: skill-engineering
description: 編排 Form 與 Derive，以模組化方式創建新 Skill 或優化既有 Skill。當使用者要創建或優化 Skill 時，就必須使用此 Skill。
---
```

## Bad Example

- 同一份 `description` 改寫入目標 Skill 目錄以外的 `SKILL.md`。

```markdown
../other-skill/SKILL.md

---
name: skill-engineering
description: 編排 Form 與 Derive，以模組化方式創建新 Skill 或優化既有 Skill。當使用者要創建或優化 Skill 時，就必須使用此 Skill。
---
```

# Rule 3 - 不可把 SOP 或規則全文寫進 description

- 必須：`description` 只保留用途與觸發時機。
- 不可：把 Phase、Step、Rule 全文或樣板內容寫進 `description`。

## Good Example

- `description` 只寫用途與觸發時機。

```markdown
---
name: skill-engineering
description: 編排 Form 與 Derive，以模組化方式創建新 Skill 或優化既有 Skill。當使用者要創建或優化 Skill 時，就必須使用此 Skill。
---
```

## Bad Example

- 同一份 frontmatter 把 SOP 步驟寫進 `description`。

```markdown
---
name: skill-engineering
description: 先判斷入口，再寫預期，再做根因分析，再畫目標架構，再呼叫 skill-form-sop。當使用者要創建或優化 Skill 時，就必須使用此 Skill。
---
```
