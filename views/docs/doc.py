from nexelpy import Route,View
from ..public_plugin.libs_import import libs_importers
from ..public_plugin.navbar import NavBar
from .sidebar import SideBar
import markdown
from pathlib import Path


# @Route(prefix="/docs",route="")
# async def doc():
#     x = View(__file__)
#     libs_importers(x)
#     NavBar(x)
#     with x.div(Class="container"):
#         with x.div(Class="row"):
#             with x.div(Class="col-3"):
#                 SideBar(x)

#             with x.div(Class="col"):
#                 with x.div(Class="card shadow-sm border-0 p-4 bg-white"):
#                     pass
#     return x.RESPONSE() 