# Official NexelPy Documentation

/// html | section
Welcome to the NexelPy documentation!<br>
Here you can learn how to build and run web applications with NexelPy and explore each class and tool in detail.

## Quick Start

If you’re new to NexelPy, start with the **Quick Reference** section.<br>
There, you’ll learn how to set up a project and build your first application. You can also quickly look up method parameters and syntax, then copy and use code examples in your projects.<br>
For a deeper understanding of how each class and tool works, visit its dedicated section for more details and examples.

## Installation

:::nexelcode{id="pip-install" title="terminal"}
pip install nexelpy
:::nexelcodeend
///

/// html | section
## Core NexelPy Components

<div class="list-group list-group-flush border rounded shadow-sm mb-4" dir="ltr">
  <a href="#" class="list-group-item list-group-item-action py-2.5"><strong>NexelPy</strong> <small class="text-muted">(main app)</small></a>
  <a href="#" class="list-group-item list-group-item-action py-2.5"><strong>Routing</strong> <small class="text-muted">(with automatic registration)</small></a>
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
## Before You Begin

A basic understanding of web concepts can make the examples and explanations easier to follow, including:

- HTTP and its methods
- Routes
- Requests and responses
- APIs
- HTML and CSS
- Headers
- Cookies and sessions

If some of these concepts are new to you, don’t worry—you don’t need to know them all in advance. Familiarity with them can simply help you better understand the examples and how NexelPy’s features work. This documentation focuses on using NexelPy and its accompanying tools.
///

/// html | section
## Creating a Route and View in the Main File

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
///

/// html | section
## Running the Project

<b>Local development:</b> Run `python main.py` in your terminal. You can also use the “Run Python File” option in VS Code or PyCharm.

Your application will be available locally at:

`http://127.0.0.1:8000`

## Auto Reload

After the project starts, the reloader watches Python files. When you save changes to a Python file, the project restarts automatically so the updates take effect.
///
