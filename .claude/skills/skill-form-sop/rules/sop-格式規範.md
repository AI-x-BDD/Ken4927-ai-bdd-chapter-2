# SOP 格式規範

寫入或檢查任何 Skill 的 `# SOP` 時遵守本規則。

## 結構

1. 每個 Skill 的 `SKILL.md` 必須有且只有一個 `# SOP` section，作為流程脊椎。
2. `# SOP` 上方不得有任何 Markdown 內容；`SKILL.md` 在 frontmatter 之後的第一行必須是 `# SOP`。（僅允許 YAML frontmatter 出現在 `# SOP` 之前。）
3. 驗證狀態、何時使用、方法說明等不寫在 `# SOP` 上方。
4. 每個 Phase 使用 `## Phase N -- <phase 標題>`，N 從 1 起連續編號。
5. 每個 Phase 只完成一件階段性的事；標題寫成這一段做完會得到什麼。

## Step

1. 每個 Step 使用 `N. <動詞> <此步驟要做的行為>`。
2. 動詞只能是 `READ`、`WRITE`、`THINK`、`DELEGATE`。
3. 每個 Step 只做一個動作。
4. `READ` 讀檔或讀輸入；`WRITE` 寫檔或寫產出；`THINK` 做判斷與切分；`DELEGATE` 把這一步交給 Script 或其他 Skill。
5. 行為寫到 AI 能直接執行：要讀什麼、想什麼、產出什麼，或委派給誰。

## 職責邊界

1. SOP 只描述流程動作。
2. 規則全文、樣板全文、腳本實作不寫進 SOP。
3. 若某 Step 需要遵守規則、套用樣板或執行腳本，在該 Step 寫出路徑與讀取或執行時機。

## 完成條件

1. 依 [skill-form-sop](../SKILL.md) 撰寫或改寫 `# SOP` 時，必須完成該 skill 的 Phase 4 檢查並修正至合格。
2. Phase 4 未合格前，不得對使用者宣告 SOP 已完成，亦不得宣告含該 SOP 的目標 Skill 已完成。
