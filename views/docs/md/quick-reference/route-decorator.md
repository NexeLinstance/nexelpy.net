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

###### Use this decorator to define routes in your project modules. When the application starts, NexelPy scans the project’s Python modules and automatically registers routes defined with `@Route`. The main application file is not scanned; use `@app.route()` to define routes in that file.

:::nexelcode{ title="@Route()"}
@Route(route, methods, prefix)
:::nexelcodeend

| Item | Type | Description |
| ---- | ---- | ----------- |
| `route` | `str` | The route path. |
| `methods` | `list` | Allowed methods. Only `GET` and `POST` are supported. |
| `prefix` | `str` | A prefix added to the route path. |

- Route function names do not need to be unique within a module or across the project.
- Functions defined with `@Route` must be asynchronous. Synchronous functions are not supported for route definitions.
///

/// html | section
### Prefix

Use `prefix` to group routes. For example, routes for the product section can use the `/product` prefix. NexelPy combines `prefix` and `route` to build the final path. This grouping also helps organize routes in the graphical interface.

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
