# Rule 1 - 本 Form 只規範 templates 底下的樣板

- 必須：本 Form 只規範 Skill 的 `templates/` 底下的骨架與範例。
- 不可：把本 Form 套用到 `SKILL.md`、`rules/` 底下的 RuleFile 或 Script。

## Good Example

- 樣板寫在 `templates/class-diagram.mmd` 與 `templates/class-diagram.example.mmd`。

````markdown
templates/class-diagram.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

templates/class-diagram.example.mmd

classDiagram
    class Order {
        +submit()
    }
````

## Bad Example

- 同一份樣板改寫在 `references/class-diagram.mmd`，不在 `templates/` 底下。

````markdown
references/class-diagram.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

references/class-diagram.example.mmd

classDiagram
    class Order {
        +submit()
    }
````

# Rule 2 - 同一產出格式只對應一對骨架與範例

- 必須：同一種產出格式只保留一對骨架與範例。
- 不可：同一種產出格式拆成多對樣板，卻讓執行該步的 AI 每次都必須讀完全部。

## Good Example

- 類別圖這一種產出格式只留下一對骨架與範例。

````markdown
templates/class-diagram.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

templates/class-diagram.example.mmd

classDiagram
    class Order {
        +submit()
    }
````

## Bad Example

- 同一種產出格式又多了一對 `templates/class-diagram-v2.mmd` 與 `templates/class-diagram-v2.example.mmd`。

````markdown
templates/class-diagram.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

templates/class-diagram.example.mmd

classDiagram
    class Order {
        +submit()
    }

templates/class-diagram-v2.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

templates/class-diagram-v2.example.mmd

classDiagram
    class Order {
        +submit()
    }
````

# Rule 3 - 既有樣板已覆蓋該格式時維持原對

- 必須：目標 Skill 的 `templates/` 已有覆蓋這次產出格式的骨架與範例，且這次不改格式時，判斷為維持。
- 不可：既有樣板已覆蓋該格式且這次不改格式時，再新增另一對樣板。

## Good Example

- `templates/` 已有類別圖骨架與範例，這次仍產出同一種格式，判斷為維持。

````markdown
templates/class-diagram.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

templates/class-diagram.example.mmd

classDiagram
    class Order {
        +submit()
    }
````

## Bad Example

- `templates/` 已有類別圖骨架與範例，這次仍產出同一種格式，卻再新增一對樣板。

````markdown
templates/class-diagram.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

templates/class-diagram.example.mmd

classDiagram
    class Order {
        +submit()
    }

templates/class-diagram-copy.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

templates/class-diagram-copy.example.mmd

classDiagram
    class Order {
        +submit()
    }
````

# Rule 4 - 尚無對應樣板時新增一對

- 必須：目標 Skill 的 `templates/` 尚無覆蓋這次產出格式的骨架與範例時，判斷為新增。
- 不可：尚無對應樣板時，改去改寫另一種產出格式的既有樣板。

## Good Example

- `templates/` 只有提案說明樣板，這次要規範類別圖格式，判斷為新增類別圖這一對。

````markdown
templates/proposal-note.md

# {{title}}

{{summary}}

templates/proposal-note.example.md

# 訂單送出

使用者送出訂單後建立 Order。
````

## Bad Example

- 同一組 `templates/` 片段裡，尚無類別圖樣板，卻去改寫既有的提案說明樣板來充當類別圖。

````markdown
templates/proposal-note.md

classDiagram
    class {{className}} {
        {{member}}
    }

templates/proposal-note.example.md

classDiagram
    class Order {
        +submit()
    }
````

# Rule 5 - 既有樣板要改格式時改寫原對

- 必須：既有骨架或範例已覆蓋這次產出格式，且這次要改格式時，判斷為改寫該對樣板。
- 不可：改寫時另留一對舊骨架與舊範例。

## Good Example

- 這次要改類別圖格式，只改寫既有的 `class-diagram.mmd` 與 `class-diagram.example.mmd`。

````markdown
templates/class-diagram.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

templates/class-diagram.example.mmd

classDiagram
    class Order {
        +submit()
    }
````

## Bad Example

- 這次要改類別圖格式，卻另寫一對新檔，舊的骨架與範例仍留在 `templates/`。

````markdown
templates/class-diagram.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

templates/class-diagram.example.mmd

classDiagram
    class Order {
        +submit()
    }

templates/class-diagram-new.mmd

classDiagram
    class {{className}} {
        {{member}}
        {{relation}}
    }

templates/class-diagram-new.example.mmd

classDiagram
    class Order {
        +submit()
    }
    Order --> Item
````
