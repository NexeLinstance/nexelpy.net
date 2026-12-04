# Nexelpy Class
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
###### The `Nexelpy` class is used to create the main application.
:::nexelcode{ title="main.py"}
app = Nexelpy(__file__,mountStatics,secretKey,ignore_watch_dirs)
:::nexelcodeend

| Item | Type | Description |
| ---- | ---- | ----------- |
| `__file__` | Special variable | Provides the path to the current file for routing. |
| mountStatics | bool | Determines whether Nexelpy serves static files. |
| secretKey | str | The application's secret key for generating tokens. |
| ignore_watch_dirs | list | Directories that the reloader should not watch for changes. |
///

/// html | section
## Nexelpy Methods
---
### app.run()
###### Call `run()` inside an `if __name__ == "__main__":` block. This method is intended for local development and should not be used to run the application in production.
:::nexelcode{ title="run()"}
app.run(host,port)
:::nexelcodeend
| Item | Type | Description |
| ---- | ---- | ----------- |
| host | str | Host address; default: `127.0.0.1`. |
| port | int | Port number; default: `8000`. |

### @app.route()
###### Use this decorator to define one or more routes in the main application module.
###### It is available through the `app` instance in the main module.
:::nexelcode{ title="route()"}
@app.route(route,methods,prefix)
:::nexelcodeend
| Item | Type | Description |
| ---- | ---- | ----------- |
| route | str | Route path. |
| methods | list | Allowed methods: `GET` and `POST` only. |
| prefix | str | Route prefix. |

### app.add_manual_route()
###### Use this method to register a route manually. If you have defined an async function in another module, you can register it with this method.
###### Nexelpy-specific ways to register routes are explained in the next section.
:::nexelcode{ title="app.add_manual_route()"}
app.add_manual_route(route,methods,prefix,func)
:::nexelcodeend
| Item | Type | Description |
| ---- | ---- | ----------- |
| route | str | Route path. |
| methods | list | Allowed methods, such as `["GET", "POST"]`. |
| prefix | str | Route prefix. |
| func | function | The async function to register for the route. |
///
`
