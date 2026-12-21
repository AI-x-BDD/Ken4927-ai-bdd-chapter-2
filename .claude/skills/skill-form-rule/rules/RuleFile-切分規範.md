# Rule 1 - 同一份 RuleFile 只規範同一個職責

- 必須：撰寫或改寫 RuleFile 前，自行判斷這批規則要放同一份、拆成多份，還是把既有多份合併。
- 必須：同一份 RuleFile 只規範同一個職責。
- 必須：若一組規則已形成可獨立閱讀的另一個職責，拆成另一份 RuleFile。
- 不可：等使用者提出後才判斷拆分或合併。
- 必須：拆分或合併後，每份 RuleFile 仍從 `# Rule 1` 起連續編號。
- 可以：兩份 RuleFile 職責不同、但其中一份引用另一份時，維持拆分。

## Good Example

- 格式骨架與約束用語是兩個職責，拆成兩份。

````markdown
rules/RuleFile-格式規範.md

# Rule 1 - RuleFile 的第一行必須是 Rule 1 標題

- 必須：RuleFile 的第一行是 `# Rule 1 - <Rule name>`。
- 不可：第一行之前出現前言、檔名標題或其他 Markdown。

## Good Example

- 第一行就是 `# Rule 1 - ...`。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

## Bad Example

- 第一行是檔名標題。

```markdown
# SOP 格式規範

# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

rules/約束用語規範.md

# Rule 1 - 必須、不可、可以各有固定意思

- 必須：`必須：` 表示沒做到就不合格。
- 必須：`不可：` 表示做了就不合格。
- 必須：`可以：` 表示允許但不強制；沒做仍合格。
- 不可：自行改寫或重新定義 `必須：`、`不可：`、`可以：` 的意思。

## Good Example

- 三個用語都依固定意思使用。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
- 可以：在行為裡補充條件。
```

## Bad Example

- 把 `可以：` 重新定義成「建議要做」。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
- 可以：表示最好這樣做，沒做就不合格。
```
````

## Bad Example

- 同一組片段裡，格式骨架那份 RuleFile 又寫進約束用語，兩個職責混在一起。

````markdown
rules/RuleFile-格式規範.md

# Rule 1 - RuleFile 的第一行必須是 Rule 1 標題

- 必須：RuleFile 的第一行是 `# Rule 1 - <Rule name>`。
- 不可：第一行之前出現前言、檔名標題或其他 Markdown。

## Good Example

- 第一行就是 `# Rule 1 - ...`。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

## Bad Example

- 第一行是檔名標題。

```markdown
# SOP 格式規範

# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

# Rule 2 - 必須、不可、可以各有固定意思

- 必須：`必須：` 表示沒做到就不合格。
- 必須：`不可：` 表示做了就不合格。
- 必須：`可以：` 表示允許但不強制；沒做仍合格。
- 不可：自行改寫或重新定義 `必須：`、`不可：`、`可以：` 的意思。

## Good Example

- 三個用語都依固定意思使用。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
- 可以：在行為裡補充條件。
```

## Bad Example

- 把 `可以：` 重新定義成「建議要做」。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
- 可以：表示最好這樣做，沒做就不合格。
```

rules/約束用語規範.md

# Rule 1 - 必須、不可、可以各有固定意思

- 必須：`必須：` 表示沒做到就不合格。
- 必須：`不可：` 表示做了就不合格。
- 必須：`可以：` 表示允許但不強制；沒做仍合格。
- 不可：自行改寫或重新定義 `必須：`、`不可：`、`可以：` 的意思。

## Good Example

- 三個用語都依固定意思使用。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
- 可以：在行為裡補充條件。
```

## Bad Example

- 把 `可以：` 重新定義成「建議要做」。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
- 可以：表示最好這樣做，沒做就不合格。
```
````

# Rule 2 - 不可把同一職責拆成多份 RuleFile

- 必須：若多份 RuleFile 規範同一職責，且總是一起被用到，合併成一份。
- 不可：只因規則條數多就拆檔。
- 不可：把同一職責拆成多份，卻讓讀者每次都必須讀完全部。

## Good Example

- 同一組 `rules/` 片段裡，格式骨架這一個職責留在同一份 RuleFile。

````markdown
rules/RuleFile-格式規範.md

# Rule 1 - RuleFile 的第一行必須是 Rule 1 標題

- 必須：RuleFile 的第一行是 `# Rule 1 - <Rule name>`。
- 不可：第一行之前出現前言、檔名標題或其他 Markdown。

## Good Example

- 第一行就是 `# Rule 1 - ...`。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

## Bad Example

- 第一行是檔名標題。

```markdown
# SOP 格式規範

# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

# Rule 2 - 每條規則必須同時有 Good Example 與 Bad Example

- 必須：每條規則在描述之後，依序出現 `## Good Example` 與 `## Bad Example`。
- 必須：Good Example 與 Bad Example 都存在。

## Good Example

- 描述之後先 Good、再 Bad。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。
```

## Bad Example

- 只有 Good Example，缺少 Bad Example。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。
```
````

## Bad Example

- 同一組 `rules/` 片段裡，格式骨架這一個職責被拆成兩份，讀者每次都必須把這些檔全部讀完。

````markdown
rules/RuleFile-第一行.md

# Rule 1 - RuleFile 的第一行必須是 Rule 1 標題

- 必須：RuleFile 的第一行是 `# Rule 1 - <Rule name>`。
- 不可：第一行之前出現前言、檔名標題或其他 Markdown。

## Good Example

- 第一行就是 `# Rule 1 - ...`。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

## Bad Example

- 第一行是檔名標題。

```markdown
# SOP 格式規範

# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

rules/RuleFile-Example.md

# Rule 1 - 每條規則必須同時有 Good Example 與 Bad Example

- 必須：每條規則在描述之後，依序出現 `## Good Example` 與 `## Bad Example`。
- 必須：Good Example 與 Bad Example 都存在。

## Good Example

- 描述之後先 Good、再 Bad。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。
```

## Bad Example

- 只有 Good Example，缺少 Bad Example。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。
```
````

# Rule 3 - 合併後只保留一份 RuleFile

- 必須：合併後只保留一份承接該職責的 RuleFile。
- 不可：合併後仍留下已被併入的舊 RuleFile。

## Good Example

- 同一組 `rules/` 片段裡，合併後只留下一份承接該職責的 RuleFile。

````markdown
rules/RuleFile-格式規範.md

# Rule 1 - RuleFile 的第一行必須是 Rule 1 標題

- 必須：RuleFile 的第一行是 `# Rule 1 - <Rule name>`。
- 不可：第一行之前出現前言、檔名標題或其他 Markdown。

## Good Example

- 第一行就是 `# Rule 1 - ...`。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

## Bad Example

- 第一行是檔名標題。

```markdown
# SOP 格式規範

# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

# Rule 2 - 每條規則必須同時有 Good Example 與 Bad Example

- 必須：每條規則在描述之後，依序出現 `## Good Example` 與 `## Bad Example`。
- 必須：Good Example 與 Bad Example 都存在。

## Good Example

- 描述之後先 Good、再 Bad。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。
```

## Bad Example

- 只有 Good Example，缺少 Bad Example。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。
```
````

## Bad Example

- 同一組 `rules/` 片段裡，合併後仍留下已被併入的舊 RuleFile。

````markdown
rules/RuleFile-格式規範.md

# Rule 1 - RuleFile 的第一行必須是 Rule 1 標題

- 必須：RuleFile 的第一行是 `# Rule 1 - <Rule name>`。
- 不可：第一行之前出現前言、檔名標題或其他 Markdown。

## Good Example

- 第一行就是 `# Rule 1 - ...`。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

## Bad Example

- 第一行是檔名標題。

```markdown
# SOP 格式規範

# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

# Rule 2 - 每條規則必須同時有 Good Example 與 Bad Example

- 必須：每條規則在描述之後，依序出現 `## Good Example` 與 `## Bad Example`。
- 必須：Good Example 與 Bad Example 都存在。

## Good Example

- 描述之後先 Good、再 Bad。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。
```

## Bad Example

- 只有 Good Example，缺少 Bad Example。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。
```

rules/RuleFile-Example.md

# Rule 1 - 每條規則必須同時有 Good Example 與 Bad Example

- 必須：每條規則在描述之後，依序出現 `## Good Example` 與 `## Bad Example`。
- 必須：Good Example 與 Bad Example 都存在。

## Good Example

- 描述之後先 Good、再 Bad。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。
```

## Bad Example

- 只有 Good Example，缺少 Bad Example。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。
```
````

# Rule 4 - 合併後從 Rule 1 起連續編號

- 必須：被併入的規則依合併後順序，從 `# Rule 1` 起連續編號。
- 不可：合併後沿用舊檔各自的編號，造成跳號或重複編號。

## Good Example

- 合併後的 RuleFile 從 `# Rule 1` 起連續編號。

````markdown
# Rule 1 - RuleFile 的第一行必須是 Rule 1 標題

- 必須：RuleFile 的第一行是 `# Rule 1 - <Rule name>`。
- 不可：第一行之前出現前言、檔名標題或其他 Markdown。

## Good Example

- 第一行就是 `# Rule 1 - ...`。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

## Bad Example

- 第一行是檔名標題。

```markdown
# SOP 格式規範

# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

# Rule 2 - 每條規則必須同時有 Good Example 與 Bad Example

- 必須：每條規則在描述之後，依序出現 `## Good Example` 與 `## Bad Example`。
- 必須：Good Example 與 Bad Example 都存在。

## Good Example

- 描述之後先 Good、再 Bad。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。
```

## Bad Example

- 只有 Good Example，缺少 Bad Example。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。
```
````

## Bad Example

- 同一份合併後的檔裡，第二條規則沿用舊編號寫成 `# Rule 1`。

````markdown
# Rule 1 - RuleFile 的第一行必須是 Rule 1 標題

- 必須：RuleFile 的第一行是 `# Rule 1 - <Rule name>`。
- 不可：第一行之前出現前言、檔名標題或其他 Markdown。

## Good Example

- 第一行就是 `# Rule 1 - ...`。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

## Bad Example

- 第一行是檔名標題。

```markdown
# SOP 格式規範

# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。
```

# Rule 1 - 每條規則必須同時有 Good Example 與 Bad Example

- 必須：每條規則在描述之後，依序出現 `## Good Example` 與 `## Bad Example`。
- 必須：Good Example 與 Bad Example 都存在。

## Good Example

- 描述之後先 Good、再 Bad。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。
```

## Bad Example

- 只有 Good Example，缺少 Bad Example。

```markdown
# Rule 1 - 每個 Step 只做一個動作

- 必須：每個 Step 只做一個動作。

## Good Example

- 一步只做一件事。
```
````
