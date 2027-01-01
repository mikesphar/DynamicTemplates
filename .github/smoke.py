"""Check that the deployed GUI starts without the build tools on PATH."""
import os
from pathlib import Path
import subprocess
import sys

env = {key: value for key, value in os.environ.items() if not key.startswith("QT_")}
env["DIYP_REQUIRE_BUNDLED_FONT"] = "1"
env["PATH"] = os.path.join(os.environ["SYSTEMROOT"], "System32") if os.name == "nt" else os.defpath
if sys.platform == "darwin":
    env["QT_DEBUG_PLUGINS"] = "1"
with subprocess.Popen([Path(sys.argv[1]).resolve(), *sys.argv[2:]], env=env) as app:
    try:
        status = app.wait(timeout=5)
    except subprocess.TimeoutExpired:
        app.kill()
    else:
        sys.exit(f"Unexpected application exit (status {status})")
