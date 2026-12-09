import importlib.util
import os
import sys

_SERVER_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ambulace_server")
if _SERVER_DIR not in sys.path:
    sys.path.insert(0, _SERVER_DIR)

_spec = importlib.util.spec_from_file_location(
    "ambulace_server_app", os.path.join(_SERVER_DIR, "app.py")
)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
app = _mod.app
