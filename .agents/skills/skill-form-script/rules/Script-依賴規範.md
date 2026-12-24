# Rule 1 - 標準庫能完成時不加入第三方套件

- 必須：標準庫能完成該腳本職責時，`dependencies` 維持空列表。
- 不可：標準庫能完成時仍加入第三方套件。

## Good Example

- 只使用標準庫，`dependencies` 是空列表。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import json
import sys

print(json.dumps({"ok": True}))
```

## Bad Example

- 同一支腳本只做 JSON 輸出，卻加入標準庫已能完成的第三方套件。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "orjson>=3.10,<4",
# ]
# ///

import orjson
import sys

print(orjson.dumps({"ok": True}).decode())
```

# Rule 2 - 入口腳本必須有 PEP 723 script 區塊

- 必須：入口腳本在程式碼之前寫出 PEP 723 的 `# /// script` 區塊。
- 必須：區塊以 `# /// script` 開始，以 `# ///` 結束。
- 不可：入口腳本省略這塊 metadata。
- 可以：只被入口腳本匯入的 helper 模組省略這塊 metadata。

## Good Example

- 入口腳本在程式碼之前有完整的 `# /// script` 區塊。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
```

## Bad Example

- 同一支入口腳本省略了 `# /// script` 區塊。

```python
print("ok")
```

# Rule 3 - dependencies 即使為空也必須寫出

- 必須：`# /// script` 區塊寫出 `dependencies` 欄位。
- 必須：沒有第三方套件時，`dependencies` 寫成空列表。
- 不可：省略 `dependencies` 欄位。

## Good Example

- 沒有第三方套件時，仍寫出 `dependencies = []`。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
```

## Bad Example

- 同一支腳本的 metadata 省略了 `dependencies`。

```python
# /// script
# requires-python = ">=3.11"
# ///

print("ok")
```

# Rule 4 - 第三方套件使用 PEP 508 版本範圍

- 必須：需要第三方套件時，把套件寫進該入口腳本的 `dependencies`。
- 必須：每個套件使用 PEP 508 版本範圍，例如 `"beautifulsoup4>=4.12,<5"`。
- 不可：只在註解、SOP 或旁邊的 `requirements.txt` 聲明第三方套件。
- 可以：為入口腳本產生 `uv lock --script` 的 lockfile；沒有 lockfile 仍合格。

## Good Example

- 第三方套件寫在腳本自己的 `dependencies`，並帶版本範圍。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "beautifulsoup4>=4.12,<5",
# ]
# ///

from bs4 import BeautifulSoup

print(BeautifulSoup("<p>ok</p>", "html.parser").get_text())
```

## Bad Example

- 同一支腳本匯入了 `bs4`，但 `dependencies` 仍是空列表。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

from bs4 import BeautifulSoup

print(BeautifulSoup("<p>ok</p>", "html.parser").get_text())
```

# Rule 5 - 必須寫出 requires-python

- 必須：`# /// script` 區塊寫出 `requires-python`。
- 必須：`requires-python` 使用合法的版本指定，例如 `">=3.11"`。
- 不可：省略 `requires-python`。

## Good Example

- metadata 寫出 `requires-python = ">=3.11"`。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
```

## Bad Example

- 同一支腳本的 metadata 省略了 `requires-python`。

```python
# /// script
# dependencies = []
# ///

print("ok")
```

# Rule 6 - 不可另建專案檔來聲明這支腳本的依賴

- 必須：這支腳本的依賴只聲明在該入口腳本的 PEP 723 區塊。
- 不可：為這支腳本另建 `requirements.txt`、`pyproject.toml`，或在 Skill 目錄建立 `.venv`。
- 可以：入口腳本旁邊保留 `uv lock --script` 產生的 `.lock` 檔。

## Good Example

- 依賴只寫在 `scripts/擷取_文字.py` 的 PEP 723 區塊。

````markdown
scripts/擷取_文字.py

# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "beautifulsoup4>=4.12,<5",
# ]
# ///

from bs4 import BeautifulSoup

print(BeautifulSoup("<p>ok</p>", "html.parser").get_text())
````

## Bad Example

- 同一支腳本旁邊又多了 `scripts/requirements.txt` 來聲明依賴。

````markdown
scripts/擷取_文字.py

# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "beautifulsoup4>=4.12,<5",
# ]
# ///

from bs4 import BeautifulSoup

print(BeautifulSoup("<p>ok</p>", "html.parser").get_text())

scripts/requirements.txt

beautifulsoup4>=4.12,<5
````
