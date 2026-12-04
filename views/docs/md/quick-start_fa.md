# شروع سریع

/// html | section
## نصب

:::nexelcode{id="pip-install" title="terminal"}
pip install nexelpy
:::nexelcodeend
///

/// html | section
## ساخت فایل اصلی

:::nexelcode{id="create-main-file" title="main.py"}
from nexelpy import Nexelpy

app = Nexelpy(__file__)

if __name__ == "__main__":
    app.run()
:::nexelcodeend

- `__file__` یک متغیر ویژه‌ی Python است که مسیر فایل جاری را در اختیار NexelPy می‌گذارد. این مسیر برای تشخیص دقیق مسیرها و آدرس‌دهی نسبی استفاده می‌شود و ورودی لازم برای کلاس‌های NexelPy است.
- نام فایل اصلی پروژه را `main.py` و نمونه‌ی برنامه را `app` بگذارید. این نام‌گذاری، قرارداد پیشنهادی NexelPy برای یکدست‌ماندن پروژه‌هاست و اجرای برنامه با Uvicorn را نیز ساده می‌کند.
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

- توابعی که NexelPy در برنامه اجرا می‌کند—از جمله Route handlerها و توابع پلاگین—باید به‌صورت async تعریف شوند. از `async def` استفاده کنید.
- یک نمونه از کلاس `View` بسازید. از طریق شیء `x` می‌توانید عناصر HTML و ابزارهای ساخت View را به کار ببرید.
- در پایان، با فراخوانی `x.RESPONSE()` پاسخ View را برگردانید. این متد  آرگومانی نمی‌گیرد.

### خطاهای رایج

- فراموش‌کردن `return x.RESPONSE()` در پایان تابع
- برگرداندن `x` به‌جای فراخوانی متد `x.RESPONSE()`
- ندادن `__file__` هنگام ساخت نمونه‌ی `View`
///

/// html | section
## اجرای پروژه

- **در محیط محلی: ** در ترمینال دستور `python main. py` را اجرا کنید. همچنین می‌توانید در VS Code یا PyCharm از گزینه‌ی اجرای فایل Python استفاده کنید.
- **نکته‌ی فنی: ** متد `run () ` برای محیط توسعه طراحی شده و قابلیت‌هایی مانند Auto Reload و Debug Mode را فراهم می‌کند. برای محیط Production، این تابع اجرا نمیشه و یویکورن مستقیم اپ رو ران میکنه.

برنامه به‌صورت محلی در این نشانی در دسترس خواهد بود:

`http://127.0.0.1:8000`
///

/// html | section
## بارگذاری مجدد خودکار

پس از اجرای پروژه، reloader فایل‌های Python را زیر نظر می‌گیرد. با ذخیره‌کردن تغییرات در یک فایل Python، برنامه به‌صورت خودکار دوباره راه‌اندازی می‌شود تا تغییرات اعمال شوند.
///
