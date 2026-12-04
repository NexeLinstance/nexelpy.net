# Quick Start

/// html | section
## Installation

:::nexelcode{id="pip-install" title="terminal"}
pip install nexelpy
:::nexelcodeend
///

/// html | section
## Creating the Main File

:::nexelcode{id="create-main-file" title="main.py"}
from nexelpy import Nexelpy

app = Nexelpy(__file__)

if __name__ == "__main__":
    app.run()
:::nexelcodeend

- `__file__` is a special Python variable that provides NexelPy with the path to the current file. NexelPy uses this path for accurate path resolution and relative addressing. It is required when initializing NexelPy classes.
- Name your main project file `main.py` and your application instance `app`. This is the recommended NexelPy convention and keeps projects consistent. It also lets Uvicorn load your application using the `main:app` import path.
///

/// html | section
## Creating Routes and Views in the Main Module

:::nexelcode{id="root-view" title="main.py"}
from nexelpy import Nexelpy, View

app = Nexelpy(__file__)

@app.route("/")
async def home():
    x = View(__file__)
    x.h1("Hello from NexelPy")
    return x.RESPONSE()

if __name__ == "__main__":
    app.run()
:::nexelcodeend

- Functions that NexelPy executes as part of your application—including route handlers and plugin functions—must be asynchronous. Define them with `async def`.
- Create an instance of the `View` class. The `x` object gives you access to HTML elements and other tools for building your view.
- At the end, return the view response by calling `x.RESPONSE()`. This method takes no arguments.

### Common Mistakes

- Forgetting to `return x.RESPONSE()` at the end of the function
- Returning `x` instead of calling `x.RESPONSE()`
- Omitting `__file__` when creating a `View` instance
///

/// html | section
## Running the Project

- **Local development:** Run `python main.py` in your terminal. You can also use the “Run Python File” option in VS Code or PyCharm.
- **Technical note:** The `run()` method is intended for development and provides features such as Auto Reload and Debug Mode. Do not use this method in production. Run the application directly with Uvicorn instead, for example: `uvicorn main:app --host 0.0.0.0 --port 8000`.

Your application will be available locally at:

`http://127.0.0.1:8000`
///

/// html | section
## Auto Reload

After the project starts, the reloader watches Python files. When you save changes to a Python file, the project restarts automatically so the updates take effect.
///
