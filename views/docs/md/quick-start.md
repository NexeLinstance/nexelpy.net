# Quick Start

<div class="copy-to-clipboard" >
<img src="/static/icon/copy-white.png" data-src-copy="/static/icon/copy-white.png" data-src-copied="/static/icon/check-white.png" 
click='[ ["copyClipboard", "#pip-install"],["getAttr", "this", "data-src-copied", "check"],["setAttr", "this", "src", "{check}"],
["wait", 700],["getAttr", "this", "data-src-copy", "copy"],["setAttr", "this", "src", "{copy}"]]'>
terminal </div>
</div>
<pre dir="ltr">
<code id="pip-install" class="language-nexelpy">pip install nexelpy
</code>
</pre>
<br>

### Creating the Main File
<div class="copy-to-clipboard" >
<img src="/static/icon/copy-white.png" data-src-copy="/static/icon/copy-white.png" data-src-copied="/static/icon/check-white.png" 
click='[ ["copyClipboard", "#create-main-file"],["getAttr", "this", "data-src-copied", "check"],["setAttr", "this", "src", "{check}"],
["wait", 700],["getAttr", "this", "data-src-copy", "copy"],["setAttr", "this", "src", "{copy}"]]'>
main.py </div>
<pre dir="ltr">
<code id="create-main-file" class="language-nexelpy">
from nexelpy import Nexelpy

app = Nexelpy(__file__)

if __name__ == "__main__":
    app.run()
</code>
</pre>

<li>
 The magic method <code>__file__</code> is a mandatory argument in almost all NexelPy classes. It is used for precise path routing and relative addressing.
</li>
<li>
Name your main project file <code>main</code> and the created instance <code>app</code>; the Uvicorn server relies on these exact names to run the project.
</li>
<br>

### Creating Routes and Views in the Main Module
<div class="copy-to-clipboard" >
<img src="/static/icon/copy-white.png" data-src-copy="/static/icon/copy-white.png" data-src-copied="/static/icon/check-white.png" 
click='[ ["copyClipboard", "#root-view"],["getAttr", "this", "data-src-copied", "check"],["setAttr", "this", "src", "{check}"],
["wait", 700],["getAttr", "this", "data-src-copy", "copy"],["setAttr", "this", "src", "{copy}"]]'>
main.py </div>
<pre dir="ltr">
<code id="root-view" class="language-nexelpy">
from nexelpy import Nexelpy, View

app = Nexelpy(__file__)

@app.route("/")
async def home():
    x = View(__file__)
    x.h1("hello world from nexelpy")
    return x.Response()

if __name__ == "__main__":
    app.run()
</code >
</pre>
<li> NexelPy exclusively supports <code>async</code> mode; do not use standard (synchronous) functions for defining routes, otherwise, it will raise an error and halt the application.</li>
<li>Create an instance of the <code>View</code> class. Through the <code>x</code> object, you will have access to all HTML tags and other utilities for building your view.</li>
<li>Finally, return the <code dir="ltr">Response()</code> method. This method takes no arguments. 
    <ul> 
<h5>Common Mistakes:</h5>
    <li>Forgetting to <code dir="ltr">return x.Response()</code> at the end of the view</li>
    <li>Returning <code dir="ltr">return x</code> instead of the <code dir="ltr">Response()</code> method</li>
    <li>Omitting <code dir="ltr">__file__</code> in the <code>View</code> class input</li>
    </ul>
</li>

### Running the Project

+ **Local Environment:** Run the following command in your terminal: `python main.py`. You can also use the "Run Python File" button in VS Code or PyCharm.

+ **Technical Note:** The <code dir="ltr">run()</code> method is designed for development environments, providing features such as Auto-reload and Debug Mode. For Production environments (servers), use standard alternative deployment methods.

Your view will be locally accessible at:
`http://127.0.0.1:8000`

### Auto Reload

The reloader continuously watches **Python** files after the project starts. Saving any changes to **Python** code will automatically restart the project so that new updates apply instantly.
