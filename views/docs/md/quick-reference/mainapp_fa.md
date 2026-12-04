# کلاس Nexelpy
/// html | section
:::nexelcode{ title="main.py"}
from nexelpy import Nexelpy

app = Nexelpy(__file__)

if __name__ == "__main__" :  
    app.run() 
:::nexelcodeend
///

/// html | section

### Nexelpy()
###### کلاس `Nexelpy` برای ساخت اپلیکیشن اصلی استفاده می‌شود.
:::nexelcode{ title="main.py"}
app = Nexelpy(__file__,mountStatics,secretKey,ignore_watch_dirs)
:::nexelcodeend

| Item              | type | descript |
| ------------------| ---- |--------- |
|`__file__`|Special variable|مسیر فایل فعلی را برای مسیریابی در اختیار برنامه قرار می‌دهد.|
|mountStatics|bool|مشخص می‌کند فایل‌های استاتیک توسط Nexelpy سرو شوند یا نه.|
|secretKey|str|کلید مخفی برنامه برای تولید رمز.|
|ignore_watch_dirs|list|فهرست پوشه‌هایی که ریلودر نباید تغییرات آن‌ها را بررسی کند.|
///

/// html | section
## توابع Nexelpy
---
### app.run()
###### فراخوانی `run()` باید داخل شرط `if __name__ == "__main__":` قرار بگیرد. این تابع برای اجرای محلی برنامه است و نباید برای اجرای برنامه در محیط پروداکشن استفاده شود.
:::nexelcode{ title="run()"}
app.run(host,port)
:::nexelcodeend
| Item              | type | descript |
| ------------------| ---- |--------- |
|host|str|آدرس میزبان؛ مقدار پیش‌فرض: `127.0.0.1`.|
|port|int|شمارهٔ پورت؛ مقدار پیش‌فرض: `8000`.|

### @app.route()
###### با این دکوریتور می‌توانید در ماژول اصلی برنامه یک یا چند رووت تعریف کنید.
###### این دکوریتور از طریق نمونهٔ `app` در ماژول اصلی در دسترس است. .
:::nexelcode{ title="route()"}
@app.route(route,methods,prefix)
:::nexelcodeend
| Item              | type | descript |
| ------------------| ---- |--------- |
|route|str|آدرس رووت.|
|methods|list|متدهای مجاز، فقط `["GET", "POST"]`.|
|prefix|str|پیشوند رووت.|

### app.add_manual_route()
###### از این تابع برای ثبت دستی رووت استفاده می‌شود. اگر تابعی ناهمگام را در ماژول دیگری تعریف کرده‌اید، می‌توانید آن را با این متد ثبت کنید.
###### روش‌ها اختصاصی ثبت رووت در بخش‌ بعدی توضیح داده می‌شود.
:::nexelcode{ title="app.add_manual_route()"}
app.add_manual_route(route,methods,prefix,func)
:::nexelcodeend
| Item              | type | descript |
| ------------------| ---- |--------- |
|route|str|آدرس رووت.|
|methods|list|متدهای مجاز، مانند `["GET", "POST"]`.|
|prefix|str|پیشوند رووت.|
|func|function|تابع ناهمگامی که برای رووت ثبت می‌شود.|
///
`
