# مستندات رسمی NexelPy
/// html | section
به مستندات NexelPy خوش آمدید!<br>
اینجا می‌توانید با ساخت و اجرای برنامه‌های وب با NexelPy آشنا شوید، جزئیات هر کلاس و ابزار را جداگانه بررسی کنید.

## شروع سریع

اگر تازه با NexelPy آشنا شده‌اید، از بخش Quick Reference شروع کنید.<br>
در آنجا با راه‌اندازی پروژه و ساخت اولین برنامه آشنا می‌شوید و می‌توانید برای استفاده در پروژه‌هایتان، ورودی‌ها و سینتکس متد‌ها را سریع پیدا کنید، نمونه‌کدها را کپی کنید و به کار ببرید.<br>
برای آشنایی عمیق‌تر با نحوه‌ی کار هر کلاس و ابزار، به بخش اختصاصی آن مراجعه کنید؛ آنجا جزئیات و مثال‌های بیشتری را خواهید یافت.

## نصب

:::nexelcode{id="pip-install" title="terminal"}
pip install nexelpy
:::nexelcodeend
///


/// html | section
## اجزا اصلی NexelPy
<div class="list-group list-group-flush border rounded shadow-sm mb-4" dir="ltr">
  <a href="#" class="list-group-item list-group-item-action py-2.5"><strong>NexelPy</strong> <small class="text-muted">(main app)</small></a>
  <a href="#" class="list-group-item list-group-item-action py-2.5"><strong>Routing</strong> <small class="text-muted">(with auto-registration)</small></a>
  <a href="#" class="list-group-item list-group-item-action py-2.5"><strong>View</strong></a>
  <a href="#" class="list-group-item list-group-item-action py-2.5"><strong>Plugin</strong></a>
  <a href="#" class="list-group-item list-group-item-action py-2.5"><strong>Vapi</strong></a>
  <a href="#" class="list-group-item list-group-item-action py-2.5"><strong>RestApi</strong></a>
  <a href="#" class="list-group-item list-group-item-action py-2.5"><strong>Nextyle</strong></a>
  <a href="#" class="list-group-item list-group-item-action py-2.5"><strong>Nexcript</strong></a>
  <a href="#" class="list-group-item list-group-item-action py-2.5"><strong>QuickEvent</strong></a>
  <a href="#" class="list-group-item list-group-item-action py-2.5"><strong>Statics</strong> <small class="text-muted">(without mounting)</small></a>
  <a href="#" class="list-group-item list-group-item-action py-2.5"><strong>Pathing</strong> <small class="text-muted">(relative URLs and paths)</small></a>
</div>
///

/// html | section
## قبل از شروع
برای اینکه راحت‌تر با مثال‌ها و توضیحات همراه شوی، آشنایی مقدماتی با مفاهیم وب کمک می‌کند؛ از جمله:

- HTTP و متدهای آن
- Route
- Request و Response
- API
- HTML و CSS
- Header
- Cookie و Session

اگر بعضی از این مفاهیم برایت تازه‌اند، نگران نباش؛ لازم نیست همه را از قبل کامل بدانی. این آشنایی فقط کمک می‌کند مثال‌ها و کاربرد قابلیت‌های NexelPy را بهتر درک کنی. تمرکز این مستندات روی کار با NexelPy و ابزارهای همراه آن است.
///


/// html | section
## ساخت Route و View در فایل اصلی

:::nexelcode{id="root-view" title="main.py"}
from nexelpy import Nexelpy, View

app = Nexelpy(__file__)

@app.route("/")
async def home():
    x = View(__file__)
    x.h1("سلام از NexelPy")
    return x.RESPONSE()

if __name__ == "__main__":
    app.run()
:::nexelcodeend


///

/// html | section
## اجرای پروژه

<b>در محیط محلی: </b> در ترمینال دستور `python main.py` را اجرا کنید. همچنین می‌توانید در VS Code یا PyCharm از گزینه‌ی اجرای فایل Python استفاده کنید.

برنامه به‌صورت محلی در این نشانی در دسترس خواهد بود:

`http://127.0.0.1:8000`

## بارگذاری مجدد خودکار

پس از اجرای پروژه، reloader فایل‌های Python را زیر نظر می‌گیرد. با ذخیره‌کردن تغییرات در یک فایل Python، برنامه به‌صورت خودکار دوباره راه‌اندازی می‌شود تا تغییرات اعمال شوند.
///
