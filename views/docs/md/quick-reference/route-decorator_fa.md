# Route Decorator

/// html | section
:::nexelcode{ title="home.py"}
from nexelpy import Route

@Route("/")
async def home():
    pass
:::nexelcodeend
///

/// html | section
### `@Route()`

###### از این دکوریتور برای تعریف Route در ماژول‌های پروژه استفاده کنید. هنگام راه‌اندازی برنامه، NexelPy ماژول‌های Python پروژه را اسکن می‌کند و Routeهایی را که با `@Route` تعریف شده‌اند، به‌صورت خودکار ثبت می‌کند. فایل اصلی برنامه اسکن نمی‌شود؛ برای تعریف Route در آن فایل از `@app.route()` استفاده کنید.

:::nexelcode{ title="@Route()"}
@Route(route, methods, prefix)
:::nexelcodeend

| Item | Type | Description |
| ---- | ---- | ----------- |
| `route` | `str` | مسیر Route. |
| `methods` | `list` | متدهای مجاز؛ فقط `GET` و `POST` پشتیبانی می‌شوند. |
| `prefix` | `str` | پیشوندی که به مسیر Route اضافه می‌شود. |

- نام تابع Route لازم نیست در ماژول یا پروژه یکتا باشد.
- تابعی که با `@Route` تعریف می‌کنید باید `async` باشد. توابع synchronous برای تعریف Route پشتیبانی نمی‌شوند.
///

/// html | section
### Prefix

از `prefix` برای گروه‌بندی Routeها استفاده کنید؛ برای نمونه، می‌توانید Routeهای بخش فروش را زیر پیشوند `/product` قرار دهید. NexelPy مقدار `prefix` و `route` را با هم ترکیب می‌کند تا مسیر نهایی را بسازد. این گروه‌بندی همچنین به سازمان‌دهی Routeها در نمای گرافیکی کمک می‌کند.

:::nexelcode{ title="product.py"}
@Route(prefix="/product", route="") # example.com/product
async def product_home():
    pass

@Route(prefix="/product", route="/") # example.com/product/
async def product_root():
    pass

@Route(prefix="/product", route="/laptop") # example.com/product/laptop
async def laptop():
    pass

@Route(prefix="", route="/") # example.com
async def landing():
    pass

@Route(prefix="", route="/login") # example.com/login
async def login():
    pass
:::nexelcodeend
///
