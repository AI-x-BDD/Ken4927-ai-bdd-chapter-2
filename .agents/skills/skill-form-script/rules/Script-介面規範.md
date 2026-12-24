# Rule 1 - 禁止互動提示

- 必須：所有輸入都來自命令列參數、環境變數或 stdin。
- 不可：在執行中等待 TTY 輸入、確認選單或密碼提示。

## Good Example

- 缺少必要參數時直接結束，並說明要補什麼。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import argparse
import sys

parser = argparse.ArgumentParser(description="檢查提交說明")
parser.add_argument("--message", required=True)
args = parser.parse_args()
print(args.message)
```

## Bad Example

- 同一支腳本改用 `input()` 等待使用者輸入。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

message = input("提交說明：")
print(message)
```

# Rule 2 - 必須提供 help

- 必須：入口腳本提供 `--help`。
- 必須：`--help` 寫出簡短描述、可用參數與至少一個用法例子。
- 不可：入口腳本沒有 `--help`。

## Good Example

- 使用 `argparse`，執行 `--help` 時能看到描述與參數。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import argparse

parser = argparse.ArgumentParser(
    description="檢查提交說明是否符合指定格式",
    epilog="Example: uv run --script scripts/檢查_提交說明.py --message \"feat: add login\"",
)
parser.add_argument("--message", required=True, help="完整提交說明")
parser.parse_args()
```

## Bad Example

- 同一支腳本只讀 `sys.argv`，沒有 `--help`。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import sys

print(sys.argv[1])
```

# Rule 3 - 錯誤訊息寫出發生什麼與預期什麼

- 必須：失敗時在 stderr 寫出發生什麼、預期什麼。
- 不可：只輸出空泛錯誤，例如 `Error: invalid input`。

## Good Example

- 錯誤訊息寫出收到的值與允許的值。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import argparse
import sys

parser = argparse.ArgumentParser(description="輸出檢查結果")
parser.add_argument("--format", choices=["json", "text"], default="json")
args = parser.parse_args()
if args.format not in {"json", "text"}:
    print(
        'Error: --format must be one of: json, text. Received: "%s"'
        % args.format,
        file=sys.stderr,
    )
    raise SystemExit(2)
```

## Bad Example

- 同一支腳本失敗時只寫 `Error: invalid input`。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import argparse
import sys

parser = argparse.ArgumentParser(description="輸出檢查結果")
parser.add_argument("--format", choices=["json", "text"], default="json")
args = parser.parse_args()
if args.format not in {"json", "text"}:
    print("Error: invalid input", file=sys.stderr)
    raise SystemExit(2)
```

# Rule 4 - 資料走 stdout，診斷走 stderr

- 必須：給後續步驟使用的結果寫到 stdout。
- 必須：進度、警告與錯誤寫到 stderr。
- 不可：把診斷訊息混進 stdout 的結果裡。

## Good Example

- 結果寫到 stdout，警告寫到 stderr。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import json
import sys

print("warning: using default format", file=sys.stderr)
print(json.dumps({"ok": True}))
```

## Bad Example

- 同一支腳本把警告跟結果一起寫到 stdout。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import json
import sys

print("warning: using default format")
print(json.dumps({"ok": True}))
```

# Rule 5 - 可供後續步驟使用的結果使用結構化輸出

- 必須：可供後續步驟解析的結果使用 JSON 這類結構化格式。
- 不可：把需要被解析的結果只寫成對齊空白的自由文字。

## Good Example

- 檢查結果以 JSON 寫到 stdout。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import json

print(json.dumps({"ok": True, "errors": []}))
```

## Bad Example

- 同一支腳本把檢查結果寫成對齊空白的自由文字。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("OK     True")
print("ERRORS 0")
```
