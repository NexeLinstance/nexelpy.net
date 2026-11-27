

# شروع سریع

<div class="copy-to-clipboard" dir="ltr">
<img src="/static/icon/copy-white.png" data-src-copy="/static/icon/copy-white.png" data-src-copied="/static/icon/check-white.png" 
click='[ ["copyClipboard", "#pip-install"],["getAttr", "this", "data-src-copied", "check"],["setAttr", "this", "src", "{check}"],
["wait", 700],["getAttr", "this", "data-src-copy", "copy"],["setAttr", "this", "src", "{copy}"]]'>
terminal </div></div>
<pre dir="ltr" >
<code id="pip-install" class="language-nexelpy">pip install nexelpy

</code>
</pre>


### ساخت فایل اصلی
<div class="copy-to-clipboard" dir="ltr">
<img src="/static/icon/copy-white.png" data-src-copy="/static/icon/copy-white.png" data-src-copied="/static/icon/check-white.png" 
click='[ ["copyClipboard", "#create-main-file"],["getAttr", "this", "data-src-copied", "check"],["setAttr", "this", "src", "{check}"],
["wait", 700],["getAttr", "this", "data-src-copy", "copy"],["setAttr", "this", "src", "{copy}"]]'>
main.py </div>
<pre dir="ltr">
<code id="create-main-file" class="language-nexelpy">
from nexelpy import Nexelpy

app = Nexelpy(__file__)

if __name__ == "__main__":
    app.run()
</code>
</pre>

<li>
 متد جادویی <code>__file__</code> تقریباً در تمام کلاس‌های نکسل‌پای یک ورودی اجباری است. این ورودی برای مسیریابی دقیق و آدرس‌دهی نسبی استفاده می‌شود. 
</li>
<li>
نام فایل اصلی پروژه را <code>main</code> و نام نمونه (Instance) ساخته‌شده را <code>app</code> بگذارید؛ ابزار Uvicorn در سرور با همین نام‌ها پروژه را اجرا (Run) می‌کند.
</li>
<br>

### ساخت روت و ویو در ماژول main
<div class="copy-to-clipboard" dir="ltr">
<img src="/static/icon/copy-white.png" data-src-copy="/static/icon/copy-white.png" data-src-copied="/static/icon/check-white.png" 
click='[ ["copyClipboard", "#root-view"],["getAttr", "this", "data-src-copied", "check"],["setAttr", "this", "src", "{check}"],
["wait", 700],["getAttr", "this", "data-src-copy", "copy"],["setAttr", "this", "src", "{copy}"]]'>
main.py </div>
<pre dir="ltr">
<code id="root-view" class="language-nexelpy">
from nexelpy import Nexelpy, View

app = Nexelpy(__file__)

@app.route("/")
async def home():
    x = View(__file__)
    x.h1("hello world from nexelpy")
    return x.Response()

if __name__ == "__main__":
    app.run()
</code>
</pre>
<li> نکسل‌پای صرفاً از حالت <code>async</code> پشتیبانی می‌کند؛ برای ساخت روت‌ها از توابع معمولی (غیرهمگام) استفاده نکنید، در غیر این صورت با خطا مواجه شده و پروژه متوقف می‌شود.</li>
<li>از کلاس View یک نمونه بسازید. از طریق آبجکت <code>x</code> به تمامی تگ‌های HTML و سایر امکانات جهت ساخت ویو دسترسی خواهید داشت.</li>
<li>در انتها متد <code dir="ltr">Response()</code> را ریترن کنید. این متد ورودی ندارد. 
    <ul> 
<h5>اشتباهات رایج :</h5>
    <li>فراموش کردن <code dir="ltr">return x.Response()</code> در انتهای ویو</li>
    <li>نوشتن <code dir="ltr">return x</code> به جای متد <code dir="ltr">Response()</code></li>
    <li>فراموشی <code dir="ltr">__file__</code> در ورودی کلاس View</li>
    </ul>
</li>

### اجرای پروژه

+ **در محیط محلی (Local):** از دستور زیر در ترمینال استفاده کنید: `python main.py`. همچنین می‌توانید از دکمه Run Python File در VS Code یا PyCharm بهره ببرید.

+ **نکته فنی:** متد <code dir="ltr">run()</code> مخصوص محیط توسعه طراحی شده و قابلیت‌هایی نظیر Auto-reload و Debug Mode را ارائه می‌دهد. برای محیط‌های Production (سرور)، از روش‌های استاندارد جایگزین استفاده کنید.

ویو در لوکال با این آدرس در دسترس است:
`http://127.0.0.1:8000`

### بارگذاری خودکار (Auto Reload)

ریلودر پس از اجرای پروژه، فایل‌های **پایتون** را به‌صورت مداوم پایش (Watch) می‌کند. با ذخیره (Save) هرگونه تغییر در کدهای **پایتون**، پروژه به‌صورت خودکار بازنشانی (Restart) می‌شود تا تغییرات جدید بلافاصله اعمال گردند.

----


