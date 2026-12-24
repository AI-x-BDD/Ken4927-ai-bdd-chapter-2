# Rule 1 - 骨架檔名是樣板名字加上格式

- 必須：骨架檔名寫成 `<template-name>.<ext>`。
- 必須：`<ext>` 使用該步真正要產出的格式，例如 `.mmd`、`.md`、`.json`。
- 不可：骨架檔名省略副檔名，或改用與產出格式不符的副檔名。

## Good Example

- 類別圖骨架寫成 `類別圖.mmd`。

````markdown
templates/類別圖.mmd

classDiagram
    class {{className}} {
        {{member}}
    }
````

## Bad Example

- 同一份骨架寫成 `類別圖`，沒有副檔名。

````markdown
templates/類別圖

classDiagram
    class {{className}} {
        {{member}}
    }
````

# Rule 2 - 範例檔名在格式前加上 example

- 必須：範例檔名寫成 `<template-name>.example.<ext>`。
- 必須：範例與骨架使用同一個 `<template-name>` 與同一個 `<ext>`。
- 不可：範例檔名省略 `.example`，或改用與骨架不同的名字或副檔名。

## Good Example

- 類別圖範例寫成 `類別圖.example.mmd`。

````markdown
templates/類別圖.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

templates/類別圖.example.mmd

classDiagram
    class Order {
        +submit()
    }
````

## Bad Example

- 同一對樣板的範例寫成 `類別圖-example.mmd`，沒有在格式前加上 `.example`。

````markdown
templates/類別圖.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

templates/類別圖-example.mmd

classDiagram
    class Order {
        +submit()
    }
````

# Rule 3 - Place Holder 寫成雙大括號欄位名

- 必須：骨架裡的 Place Holder 寫成 `{{欄位名}}`。
- 不可：Place Holder 改用 `<欄位名>`、`[欄位名]` 或其他未約定的寫法。

## Good Example

- 骨架用 `{{className}}` 與 `{{member}}` 標出要改寫的欄位。

````markdown
templates/類別圖.mmd

classDiagram
    class {{className}} {
        {{member}}
    }
````

## Bad Example

- 同一份骨架把 Place Holder 寫成 `<className>` 與 `<member>`。

````markdown
templates/類別圖.mmd

classDiagram
    class <className> {
        <member>
    }
````

# Rule 4 - 樣板寫入目標 Skill 兩邊的 templates

- 必須：骨架與範例寫入目標 Skill 在 `.agents/skills/<skill-name>/templates/` 與 `.claude/skills/<skill-name>/templates/`。
- 必須：兩邊的骨架內容一致，兩邊的範例內容一致。
- 不可：只寫入其中一邊，或兩邊內容不一致。

## Good Example

- `.agents/skills/plan-with-class-diagram/templates/` 與 `.claude/skills/plan-with-class-diagram/templates/` 都有同一對類別圖樣板。

````markdown
.agents/skills/plan-with-class-diagram/templates/類別圖.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

.claude/skills/plan-with-class-diagram/templates/類別圖.mmd

classDiagram
    class {{className}} {
        {{member}}
    }
````

## Bad Example

- 同一對樣板只寫入 `.claude/skills/plan-with-class-diagram/templates/`，`.agents/skills/` 這邊沒有。

````markdown
.claude/skills/plan-with-class-diagram/templates/類別圖.mmd

classDiagram
    class {{className}} {
        {{member}}
    }
````

# Rule 5 - 樣板名字使用中文

- 必須：`<template-name>` 使用中文。
- 不可：`<template-name>` 改用英文、空白或連字號，或中英混寫。
- 可以：範例檔名保留 `.example` 這個格式標記。

## Good Example

- 類別圖骨架寫成 `類別圖.mmd`。

````markdown
templates/類別圖.mmd

classDiagram
    class {{className}} {
        {{member}}
    }
````

## Bad Example

- 同一份骨架寫成 `class-diagram.mmd`，樣板名字是英文。

````markdown
templates/class-diagram.mmd

classDiagram
    class {{className}} {
        {{member}}
    }
````

# Rule 6 - 改寫既有樣板時改成中文檔名

- 必須：改寫既有骨架或範例時，若舊檔名的 `<template-name>` 不是中文，改成符合本規範的中文檔名。
- 必須：`.agents/skills/` 與 `.claude/skills/` 兩邊都改成同一個中文檔名。
- 必須：改名後刪除兩邊的舊檔。
- 不可：改寫後仍沿用英文檔名，或只改其中一邊。

## Good Example

- 既有 `templates/class-diagram.mmd` 與 `templates/class-diagram.example.mmd` 改寫後，兩邊都改成 `templates/類別圖.mmd` 與 `templates/類別圖.example.mmd`，舊檔已刪除。

````markdown
.agents/skills/plan-with-class-diagram/templates/類別圖.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

.agents/skills/plan-with-class-diagram/templates/類別圖.example.mmd

classDiagram
    class Order {
        +submit()
    }

.claude/skills/plan-with-class-diagram/templates/類別圖.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

.claude/skills/plan-with-class-diagram/templates/類別圖.example.mmd

classDiagram
    class Order {
        +submit()
    }
````

## Bad Example

- 同一組改寫後，內容已更新，兩邊檔名仍是 `templates/class-diagram.mmd` 與 `templates/class-diagram.example.mmd`。

````markdown
.agents/skills/plan-with-class-diagram/templates/class-diagram.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

.agents/skills/plan-with-class-diagram/templates/class-diagram.example.mmd

classDiagram
    class Order {
        +submit()
    }

.claude/skills/plan-with-class-diagram/templates/class-diagram.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

.claude/skills/plan-with-class-diagram/templates/class-diagram.example.mmd

classDiagram
    class Order {
        +submit()
    }
````
