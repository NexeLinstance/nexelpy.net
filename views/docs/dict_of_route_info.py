from nexelpy import Pathing

routs = [
    {   #index
        "route": "",
        "title_en": "NexelPy Documentation",
        "title_fa": "مستندات رسمی نکسیل‌پای",
        "desc_en": "Explore the official NexelPy documentation, including routing, views, plugins, and tools for building web applications with Python.",
        "desc_fa": "مستندات رسمی نکسیل‌پای را بخوانید؛ از راه‌اندازی و مسیریابی تا Viewها، پلاگین‌ها و ابزارهای توسعه وب با پایتون.",
        "file_base": Pathing(__file__, "./md/index.html")
    },
    {
        "route": "/getting-started/quick-start",
        "title_en": "Quick Start",
        "title_fa": "شروع سریع با نکسیل‌پای",
        "desc_en": "Install NexelPy, create your first app and route, build a view, and run your project with this step-by-step quick start.",
        "desc_fa": "نکسیل‌پای را نصب کنید، اولین برنامه و Route خود را بسازید، یک View ایجاد کنید و پروژه را اجرا کنید.",
        "file_base": Pathing(__file__, "./md/quick-start.html")
    },
]
