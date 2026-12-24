# Rule 1 - 本 Form 只規範 scripts 底下的 Python 腳本

- 必須：本 Form 只規範 Skill 的 `scripts/` 底下的 Python 腳本。
- 不可：把本 Form 套用到 `SKILL.md`、`rules/` 底下的 RuleFile、Template、Shell Script 或其他語言的腳本。

## Good Example

- 腳本寫在 `scripts/檢查_提交說明.py`。

````markdown
scripts/檢查_提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
````

## Bad Example

- 同一支腳本改寫在 `references/檢查_提交說明.py`，不在 `scripts/` 底下。

````markdown
references/檢查_提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
````

# Rule 2 - 一支入口腳本完成一個可委派步驟

- 必須：SOP 裡一個要委派的 Step，只對應一支入口腳本。
- 必須：入口腳本完成該 Step 要自動化的那一件事。
- 不可：同一支入口腳本同時承擔兩個互不相關的 Step。
- 可以：同一支入口腳本被多個 Step 重複委派，只要每次做的是同一件事。

## Good Example

- `scripts/檢查_提交說明.py` 只負責檢查提交說明。

````markdown
scripts/檢查_提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""檢查提交說明是否符合指定格式。"""

print("ok")
````

## Bad Example

- 同一支 `scripts/檢查_提交說明.py` 同時檢查提交說明又改寫版本號，兩件互不相關的事混在一起。

````markdown
scripts/檢查_提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""檢查提交說明是否符合指定格式，並改寫版本號。"""

print("ok")
````

# Rule 3 - helper 模組可以存在，但 SOP 只指向入口腳本

- 可以：入口腳本把共用函式放到同目錄的 helper 模組。
- 必須：SOP 的 `DELEGATE` 只指向入口腳本。
- 不可：SOP 把 helper 模組當成要執行的腳本。
- 必須：helper 模組與入口腳本一起寫入目標 Skill 的 `scripts/`。

## Good Example

- 下面三份檔要一起看：SOP 只執行入口腳本 `scripts/檢查_提交說明.py`；入口腳本再匯入 helper `scripts/提供_提交規則.py`。

SKILL.md

```markdown
---
name: check-commit-message
description: 檢查提交說明是否符合指定格式。未驗證。
---

# SOP

## Phase 1 -- 檢查提交說明

1. DELEGATE 以 `uv run --script` 執行 [scripts/檢查_提交說明.py](scripts/檢查_提交說明.py)
```

scripts/檢查_提交說明.py

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""入口腳本：檢查提交說明。SOP 執行的是這一支。"""

from 提供_提交規則 import is_valid

print(is_valid("feat: add login"))
```

scripts/提供_提交規則.py

```python
"""helper 模組：只提供函式給入口腳本匯入，SOP 不執行這一支。"""


def is_valid(message: str) -> bool:
    return ": " in message
```

## Bad Example

- 同一組三份檔裡，只有 SKILL.md 改了：SOP 改成執行 helper `scripts/提供_提交規則.py`。入口腳本與 helper 內容不變。

SKILL.md

```markdown
---
name: check-commit-message
description: 檢查提交說明是否符合指定格式。未驗證。
---

# SOP

## Phase 1 -- 檢查提交說明

1. DELEGATE 以 `uv run --script` 執行 [scripts/提供_提交規則.py](scripts/提供_提交規則.py)
```

scripts/檢查_提交說明.py

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""入口腳本：檢查提交說明。SOP 執行的是這一支。"""

from 提供_提交規則 import is_valid

print(is_valid("feat: add login"))
```

scripts/提供_提交規則.py

```python
"""helper 模組：只提供函式給入口腳本匯入，SOP 不執行這一支。"""


def is_valid(message: str) -> bool:
    return ": " in message
```

# Rule 4 - 改寫後只保留仍被使用的腳本

- 必須：改寫後只保留仍被 SOP 指向的入口腳本，以及這些入口腳本仍匯入的 helper 模組。
- 不可：改寫後仍留下已不被任何入口腳本使用的舊腳本或舊 helper。

## Good Example

- 改寫後只留下仍被使用的 `scripts/檢查_提交說明.py`。

````markdown
scripts/檢查_提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
````

## Bad Example

- 同一組 `scripts/` 裡，改寫後仍留下已不被使用的 `scripts/封存_提交說明.py`。

````markdown
scripts/檢查_提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")

scripts/封存_提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("legacy")
````
