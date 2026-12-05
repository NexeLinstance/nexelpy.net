# View

/// html | section
## ساخت یک View

:::nexelcode{ title="home.py"}
from nexelpy import Route, View

@Route("/")
async def home():
    x = View(__file__, title="NexelPy")
    return x.RESPONSE()
:::nexelcodeend

- از کلاس `View` یک نمونه بسازید.
- در پایان، پاسخ را با فراخوانی `x.RESPONSE()` برگردانید.
- از طریق شیء `x` به ابزارهای ساخت View و افزودن محتوا به صفحه دسترسی دارید.
///

/// html | section
## ساخت المنت‌ها

تگ‌های استاندارد HTML از طریق نام تگ در شیء `View` در دسترس هستند.

:::nexelcode{ title="home.py"}
x.h1("This is a heading")
x.p("This is a paragraph")
x.button("Click me!")
:::nexelcodeend
///

/// html | section
## ورودی‌های المنت‌ها

ورودی‌های تگ‌های HTML یکسان هستند.

:::nexelcode{ title="Elements"}
x.p(text, parent, props, **attributes)
:::nexelcodeend

| Item | Type | Description |
| ---- | ---- | ----------- |
| `text` | `str` | متن داخل المنت. |
| `parent` | View element | المنت والدی که این المنت داخل آن ساخته می‌شود. |
| `props` | `str` | ویژگی‌های بولی HTML که مقدار جداگانه ندارند؛ مانند `checked` و `disabled`. چند ویژگی را با فاصله از هم جدا کنید. |
| `**attributes` | Keyword arguments | ویژگی‌های HTML را به‌صورت جفت‌های کلید و مقدار می‌پذیرد. می‌توانید ویژگی استاندارد یا سفارشی اضافه کنید؛ |

- اگر `parent` برابر `None` باشد، المنت به `body` اضافه می‌شود. در غیر این صورت، می‌توانید یک المنت ساخته‌شده با همان نمونه‌ی `View` را به‌عنوان والد بدهید.
- چون `class` کلمه‌ی رزروشده‌ی Python است، برای تعیین کلاس CSS از `Class` با حرف C بزرگ استفاده کنید.
- برای نوشتن خط تیره در نام ویژگی‌ها، از دو آندرلاین (`__`) استفاده کنید. این قاعده در سراسر NexelPy به کار می‌رود؛ برای مثال، `data__number=24` به ویژگی `data-number="24"` تبدیل می‌شود.
///



/// html | section
## چند مثال

#### افزودن ویژگی‌ها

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

#### تعیین المنت والد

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

#### ساخت المنت‌های تو در تو با `with`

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

#### ساخت المنت‌ها با حلقه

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
## ساختار سند HTML و افزودن فایل‌های CSS و JavaScript

هنگام ساخت نمونه‌ی `View`، ساختار اولیه‌ی سند HTML شامل تگ‌های `html`، `head` و `body` به‌صورت خودکار ایجاد می‌شود. لازم نیست این تگ‌ها را دستی بسازید؛ المنت‌های موردنیازتان را به درخت سند اضافه کنید.

تگ‌های اصلی سند از طریق ویژگی‌های زیر در دسترس هستند:

- `x.htmlTag`: المنت `html`
- `x.headTag`: المنت `head`
- `x.bodyTag`: المنت `body`

می‌توانید با تعیین `parent`، لینک فایل‌های CSS و JavaScript یا کدهای درون‌خطی را به `head` اضافه کنید:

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
## درج HTML خام

به‌جای ساخت المنت‌ها با ابزارهای `View`، می‌توانید HTML معمولی را در کل View یا بخشی از آن درج کنید. این متد ورودی `parent` را هم می‌پذیرد تا محتوا را به `body` یا المنت دیگری اضافه کنید.

:::nexelcode{title="example"}
x.raw_html("""
    <h1>This is a heading</h1>
    <p>This is a paragraph.</p>
""")
:::nexelcodeend
///
