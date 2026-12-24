---
name: skill-form-script
description: 當要撰寫 Skill 時，只要涉及到 scripts/ 底下 Python 腳本的撰寫，就必須使用此 Skill。
---

# SOP

## Phase 1 -- 確認這次要寫的 Script 對象

1. READ 目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `scripts/` 目錄
2. READ 既有 Python 腳本；若尚無腳本，改 READ 使用者給的需求、對話紀錄與既有產出
3. THINK 依 [rules/Script-切分規範.md](rules/Script-切分規範.md) 判斷要維持、新增，還是改寫腳本
4. THINK 依已載入的切分規範，用一句話寫下每支腳本要完成什麼

## Phase 2 -- 切出腳本檔名、依賴與介面

1. THINK 依 [rules/Script-命名規範.md](rules/Script-命名規範.md) 決定每支腳本的檔名
2. THINK 依 [rules/Script-依賴規範.md](rules/Script-依賴規範.md) 決定每支腳本的 PEP 723 依賴與 Python 版本
3. THINK 依 [rules/Script-介面規範.md](rules/Script-介面規範.md) 標出每支腳本的 CLI 介面、輸入、輸出與錯誤處理

## Phase 3 -- 寫入 Python 腳本

1. WRITE 依已載入的命名規範、依賴規範與介面規範，並依 [rules/Script-執行規範.md](rules/Script-執行規範.md)，把每支 Python 腳本寫入目標 Skill 在 `.agents/skills/` 與 `.claude/skills/` 的 `scripts/`，兩邊內容一致

## Phase 4 -- 檢查剛寫好的腳本

1. READ 剛寫入的兩邊 Python 腳本
2. THINK 對照已載入的切分規範、命名規範、依賴規範、介面規範與執行規範，找出不合格處
3. WRITE 依已載入的命名規範、依賴規範、介面規範與執行規範，把不合格處改回兩邊腳本，保持一致
4. READ 剛改回的兩邊腳本
5. THINK 若仍不合格，回到本 Phase 第 2 步

## Phase 5 -- 若 SOP 提到的路徑失效則交給 skill-form-sop 改寫

1. READ 目標 Skill 兩邊的 `SKILL.md`
2. THINK 依已載入的切分規範與命名規範，判斷改寫或改名是否使 SOP 提到的 Script 路徑失效
3. DELEGATE 若路徑失效，把 SOP 改寫交給 [skill-form-sop](../skill-form-sop/SKILL.md)
