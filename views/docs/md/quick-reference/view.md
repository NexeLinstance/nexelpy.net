# View

/// html | section
## Creating a View

:::nexelcode{ title="home.py"}
from nexelpy import Route, View

@Route("/")
async def home():
    x = View(__file__, title="NexelPy")
    return x.RESPONSE()
:::nexelcodeend

- Create an instance of the `View` class.
- At the end, return the response by calling `x.RESPONSE()`.
- The `x` object gives you access to tools for building a view and adding content to the page.
///

/// html | section
## Creating Elements

Standard HTML tags are available through their tag names on the `View` object.

:::nexelcode{ title="home.py"}
x.h1("This is a heading")
x.p("This is a paragraph")
x.button("Click me!")
:::nexelcodeend
///

/// html | section
## Element Parameters

All HTML tags use the same parameters.

:::nexelcode{ title="Elements"}
x.p(text, parent, props, **attributes)
:::nexelcodeend

| Item | Type | Description |
| ---- | ---- | ----------- |
| `text` | `str` | The text inside the element. |
| `parent` | View element | The parent element that this element is added to. |
| `props` | `str` | Boolean HTML attributes that do not take a separate value, such as `checked` and `disabled`. Separate multiple attributes with spaces. |
| `**attributes` | Keyword arguments | Accepts HTML attributes as key-value pairs. You can add standard or custom attributes. |

- If `parent` is `None`, the element is added to `body`. Otherwise, you can pass an element created with the same `View` instance as the parent.
- Since `class` is a reserved Python keyword, use `Class` with a capital `C` to set the CSS class.
- To use a hyphen in an attribute name, use two underscores (`__`). This convention applies throughout NexelPy. For example, `data__number=24` becomes the `data-number="24"` attribute.
///

/// html | section
## Examples

#### Adding Attributes

:::nexelcode{ title="example" modal="#view-attributes"}
x.h1(
    "This is a heading",
    id="title",
    Class="bg-red text-dark",
    style="width:300px;height:100px",
    data__number=24
)
:::nexelcodeend

<dialog id="view-attributes">
:::nexelcode{class="language-html" title="HTML output"}
<h1 id="title" class="bg-red text-dark" style="width:300px;height:100px" data-number="24">This is a heading</h1>
:::nexelcodeend
</dialog>

<br>

#### Setting a Parent Element

:::nexelcode{ title="example" modal="#view-set-parent"}
my_div = x.div(Class="container")
x.h1("This is a heading", parent=my_div)
:::nexelcodeend

<dialog id="view-set-parent">
:::nexelcode{class="language-html" title="HTML output"}
<div class="container">
    <h1>This is a heading</h1>
</div>
:::nexelcodeend
</dialog>

<br>

#### Creating Nested Elements with `with`

:::nexelcode{title="example" modal="#view-embedded-parent"}
with x.section(Class="container"):
    with x.div(Class="row"):
        with x.div(Class="col-6"):
            x.p("This is the left column")

        with x.div(Class="col-6"):
            x.p("This is the right column")
:::nexelcodeend

<dialog id="view-embedded-parent">
:::nexelcode{class="language-html" title="HTML output"}
<section class="container">
    <div class="row">
        <div class="col-6">
            <p>This is the left column</p>
        </div>
        <div class="col-6">
            <p>This is the right column</p>
        </div>
    </div>
</section>
:::nexelcodeend
</dialog>

<br>

#### Creating Elements in a Loop

:::nexelcode{title="example" modal="#element-with-loop"}
with x.ul():
    for i in range(1, 11):
        x.li(f"List item {i}")
:::nexelcodeend

<dialog id="element-with-loop">
:::nexelcode{class="language-html" title="HTML output"}
<ul>
    <li>List item 1</li>
    <li>List item 2</li>
    <li>List item 3</li>
    <li>List item 4</li>
    <li>List item 5</li>
    <li>List item 6</li>
    <li>List item 7</li>
    <li>List item 8</li>
    <li>List item 9</li>
    <li>List item 10</li>
</ul>
:::nexelcodeend
</dialog>
///

/// html | section
## HTML Document Structure and Adding CSS and JavaScript

When you create a `View` instance, the basic HTML document structure—including the `html`, `head`, and `body` tags—is created automatically. You don’t need to create these tags yourself; just add the elements you need to the document tree.

The main document elements are available through these properties:

- `x.htmlTag`: the `html` element
- `x.headTag`: the `head` element
- `x.bodyTag`: the `body` element

You can set `parent` to add CSS and JavaScript file links or inline code to `head`:

:::nexelcode{title="example" modal="#view-link-library"}
x.link(parent=x.headTag, rel="stylesheet", href="/static/style.css")
x.script(parent=x.headTag, src="/static/script.js", type="module", props="defer")
x.style("h1 {color:red;} p {color:blue;}", parent=x.headTag)
:::nexelcodeend

<dialog id="view-link-library">
:::nexelcode{class="language-html" title="HTML output"}
<head>
    <meta charset="UTF-8"/>
    <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
    <title>NexelPy</title>
    <link rel="stylesheet" href="/static/style.css"/>
    <script src="/static/script.js" type="module" defer></script>
    <style>
        h1 {
            color: red;
        }

        p {
            color: blue;
        }
    </style>
</head>
:::nexelcodeend
</dialog>
///

/// html | section
## Inserting Raw HTML

Instead of creating elements with the `View` tools, you can insert regular HTML into the entire view or a specific part of it. This method also accepts a `parent` argument, so you can add the content to `body` or another element.

:::nexelcode{title="example"}
x.raw_html("""
    <h1>This is a heading</h1>
    <p>This is a paragraph.</p>
""")
:::nexelcodeend
///
