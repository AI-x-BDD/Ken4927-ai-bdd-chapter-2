# Rule 1 - 腳本檔放在 scripts 底下

- 必須：入口腳本與 helper 模組都放在目標 Skill 的 `scripts/`。
- 不可：把腳本放到 `scripts/` 以外的目錄。

## Good Example

- 入口腳本寫在 `scripts/檢查_提交說明.py`。

````markdown
scripts/檢查_提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
````

## Bad Example

- 同一支腳本寫在 Skill 根目錄的 `檢查_提交說明.py`。

````markdown
檢查_提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
````

# Rule 2 - 檔名寫成動詞加名詞

- 必須：入口腳本與 helper 模組檔名都寫成 `<動詞>_<名詞>.py`。
- 必須：`<動詞>` 與 `<名詞>` 以底線連接。
- 不可：檔名省略動詞或名詞，或改用空白、連字號。

## Good Example

- 檢查提交說明的入口腳本寫成 `檢查_提交說明.py`。

````markdown
scripts/檢查_提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
````

## Bad Example

- 同一支腳本寫成 `提交說明.py`，看不出要做的動作。

````markdown
scripts/提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
````

# Rule 3 - 副檔名必須是 py

- 必須：Python 腳本的副檔名是 `.py`。
- 不可：省略副檔名，或改用 `.sh`、`.pyw` 或其他副檔名。

## Good Example

- 入口腳本副檔名是 `.py`。

````markdown
scripts/檢查_提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
````

## Bad Example

- 同一支腳本寫成 `scripts/檢查_提交說明.sh`。

````markdown
scripts/檢查_提交說明.sh

#!/bin/sh
python3 scripts/檢查_提交說明.py
````

# Rule 4 - 動詞與名詞使用中文

- 必須：入口腳本與 helper 模組檔名裡的 `<動詞>` 與 `<名詞>` 都使用中文。
- 不可：檔名改用英文，或中英混寫。

## Good Example

- 檢查提交說明的入口腳本寫成 `檢查_提交說明.py`。

````markdown
scripts/檢查_提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
````

## Bad Example

- 同一支腳本寫成 `check_commit.py`，動詞與名詞都是英文。

````markdown
scripts/check_commit.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
````

# Rule 5 - 改寫既有腳本時改成中文檔名

- 必須：改寫既有入口腳本或 helper 模組時，若舊檔名不是中文 `<動詞>_<名詞>.py`，改成符合本規範的中文檔名。
- 必須：`.agents/skills/` 與 `.claude/skills/` 兩邊都改成同一個中文檔名。
- 必須：改名後刪除兩邊的舊檔。
- 不可：改寫後仍沿用英文檔名，或只改其中一邊。

## Good Example

- 既有 `scripts/check_commit.py` 改寫後，兩邊都改成 `scripts/檢查_提交說明.py`，舊檔已刪除。

````markdown
.agents/skills/check-commit-message/scripts/檢查_提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")

.claude/skills/check-commit-message/scripts/檢查_提交說明.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
````

## Bad Example

- 同一組改寫後，內容已更新，兩邊檔名仍是 `scripts/check_commit.py`。

````markdown
.agents/skills/check-commit-message/scripts/check_commit.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")

.claude/skills/check-commit-message/scripts/check_commit.py

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
````
