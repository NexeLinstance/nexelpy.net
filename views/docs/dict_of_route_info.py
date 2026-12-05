from nexelpy import Pathing

routs = [
    {#------------index--------------
        "route": "",
        "title_en": "NexelPy Documentation",
        "title_fa": "مستندات رسمی نکسیل‌پای",
        "desc_en": "Browse NexelPy guides and quick references for its application class, routing, views, plugins, and web development tools.",
        "desc_fa": "راهنماها و مراجع سریع NexelPy را برای کلاس اصلی برنامه، مسیریابی، Viewها، پلاگین‌ها و ابزارهای توسعه وب ببینید.",
        "file_base": Pathing(__file__, "./md/index/index.html")
    },
#------------------------------------------------------quick-reference-------------------------------------------------------
    {#------------main-app--------------
        "route": "/quick-reference/main-app",
        "title_en": "NexelPy Main App Class | Quick Reference",
        "title_fa": "کلاس اصلی NexelPy | مرجع سریع",
        "desc_en": "Quick reference for the NexelPy main application class, including initialization, app.run(), route registration, and their parameters.",
        "desc_fa": "مرجع سریع کلاس اصلی NexelPy؛ شامل ساخت برنامه، متدهای run و ثبت Route و پارامترهای آن‌ها.",
        "file_base": Pathing(__file__, "./md/quick-reference/mainapp.html")
    },
    {#------------route-decorator--------------
    "route": "/quick-reference/route-decorator",
    "title_en": "Route Decorator | NexelPy Quick Reference",
    "title_fa": "دکوریتور Route | مرجع سریع NexelPy",
    "desc_en": "Learn how NexelPy's @Route decorator registers routes automatically, and review its route, methods, and prefix parameters.",
    "desc_fa": "با ثبت خودکار Routeها در NexelPy آشنا شوید و پارامترهای مسیر، متدهای مجاز و پیشوند را در مرجع سریع بررسی کنید.",
    "file_base": Pathing(__file__, "./md/quick-reference/route-decorator.html")
    },

    {#------------view--------------
    "route": "/quick-reference/view",
    "title_en": "View Class | NexelPy Quick Reference",
    "title_fa": "کلاس View | مرجع سریع NexelPy",
    "desc_en": "Learn how to create views, build HTML elements, set attributes and parents, add CSS and JavaScript, and insert raw HTML with NexelPy.",
    "desc_fa": "ساخت View، ایجاد المنت‌های HTML، تنظیم ویژگی و والد، افزودن CSS و JavaScript و درج HTML خام در NexelPy را ببینید.",
    "file_base": Pathing(__file__, "./md/quick-reference/view.html")
},


]


