# Rule 1 - 入口腳本必須能以 uv run --script 執行

- 必須：入口腳本寫成可用 `uv run --script <scripts/檔名.py>` 執行。
- 必須：執行時由 `uv` 讀取該腳本的 PEP 723 區塊並準備依賴。
- 不可：要求先手動建立 venv、先 `pip install`，或先啟用某個環境才能跑。

## Good Example

- 入口腳本帶有 PEP 723 區塊，可直接交給 `uv run --script`。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
```

## Bad Example

- 同一支腳本改成必須先啟用 Skill 目錄裡的 `.venv` 才能執行。

```python
# 先執行 source .venv/bin/activate
print("ok")
```

# Rule 2 - 不可把 shebang 當成唯一執行方式

- 必須：跨平台執行方式以 `uv run --script` 為準。
- 不可：把 `#!/usr/bin/env -S uv run --script` 或其他 shebang 當成唯一執行方式。
- 可以：腳本保留 shebang，但不能依賴它才能在 Windows 執行。

## Good Example

- 腳本沒有依賴 shebang，執行時使用 `uv run --script scripts/檢查_提交說明.py`。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

print("ok")
```

## Bad Example

- 同一支腳本只靠 shebang 執行，並省略 PEP 723 區塊，Windows 無法用同一條 `uv run --script` 執行。

```python
#!/usr/bin/env -S uv run --script

print("ok")
```

# Rule 3 - 找不到 uv 時先安裝再執行

- 必須：執行入口腳本前若找不到 `uv`，先安裝 `uv`，再執行同一條 `uv run --script`。
- 必須：安裝指令優先使用 `python -m pip install uv`。
- 必須：Windows 上若 `python` 不在 PATH，改試 `py -m pip install uv`。
- 不可：找不到 `uv` 時改成未宣告依賴的 `python scripts/<檔名>.py`，並假裝第三方套件已可用。

## Good Example

- 執行說明寫出先確認 `uv`，找不到就安裝，再執行腳本。

```markdown
1. 執行 `uv run --script scripts/檢查_提交說明.py`
2. 若找不到 `uv`，執行 `python -m pip install uv`；Windows 若 `python` 不在 PATH，改試 `py -m pip install uv`
3. 再執行一次 `uv run --script scripts/檢查_提交說明.py`
```

## Bad Example

- 同一份執行說明在找不到 `uv` 時，改成直接 `python scripts/檢查_提交說明.py`。

```markdown
1. 執行 `uv run --script scripts/檢查_提交說明.py`
2. 若找不到 `uv`，改執行 `python scripts/檢查_提交說明.py`
```
