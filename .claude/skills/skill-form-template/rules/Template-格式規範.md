# Rule 1 - 骨架整份檔案就是樣板

- 必須：骨架檔的全文就是可複製的樣板。
- 不可：骨架檔出現前言、使用說明、規則條列或其他不屬於產出格式的內容。

## Good Example

- 骨架檔從 `classDiagram` 開始，全文都是要複製的樣板。

````markdown
templates/class-diagram.mmd

classDiagram
    class {{className}} {
        {{member}}
    }
````

## Bad Example

- 同一份骨架檔前面多了使用說明，全文不再只是樣板。

````markdown
templates/class-diagram.mmd

複製本檔後，把 Place Holder 改成實際類別名稱。

classDiagram
    class {{className}} {
        {{member}}
    }
````

# Rule 2 - 執行該步時複製骨架再改寫 Place Holder

- 必須：骨架讓執行該步的 AI 複製全文後，依 Place Holder 改寫內容或參數。
- 不可：骨架要求執行該步的 AI 先依條列規則自行發明格式，再填內容。

## Good Example

- 骨架已給出 `classDiagram` 結構，執行該步時複製後改寫 `{{className}}` 與 `{{member}}`。

````markdown
templates/class-diagram.mmd

classDiagram
    class {{className}} {
        {{member}}
    }
````

## Bad Example

- 同一份骨架改成條列規則，沒有可複製的樣板全文。

````markdown
templates/class-diagram.mmd

- 必須：使用 classDiagram。
- 必須：每個類別有名稱與成員。
````

# Rule 3 - 範例是骨架填完後的完整檔案

- 必須：範例檔展示同一份骨架把 Place Holder 填完後的完整內容。
- 必須：骨架裡出現的每個 Place Holder，範例裡都有對應的已填內容。
- 不可：範例留下尚未填寫的 Place Holder。
- 不可：範例改用與骨架不同的結構。

## Good Example

- 範例把 `{{className}}` 填成 `Order`，把 `{{member}}` 填成 `+submit()`。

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

- 同一對樣板的範例仍留著 `{{className}}`，沒有展示填完後的完整檔案。

````markdown
templates/class-diagram.mmd

classDiagram
    class {{className}} {
        {{member}}
    }

templates/class-diagram.example.mmd

classDiagram
    class {{className}} {
        +submit()
    }
````

# Rule 4 - 範例整份檔案就是填完的產出

- 必須：範例檔的全文就是填完 Place Holder 後的產出。
- 不可：範例檔出現前言、對照說明或其他不屬於產出格式的內容。

## Good Example

- 範例檔從 `classDiagram` 開始，全文都是填完後的類別圖。

````markdown
templates/class-diagram.example.mmd

classDiagram
    class Order {
        +submit()
    }
````

## Bad Example

- 同一份範例檔前面多了對照說明，全文不再只是填完的產出。

````markdown
templates/class-diagram.example.mmd

下面是把骨架填完後的例子。

classDiagram
    class Order {
        +submit()
    }
````
