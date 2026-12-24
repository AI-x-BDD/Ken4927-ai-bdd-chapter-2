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
- 必須：`<動詞>` 與 `<名詞>` 使用中文，並以底線連接。
- 不可：檔名省略動詞或名詞，或改用英文、空白、連字號。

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
