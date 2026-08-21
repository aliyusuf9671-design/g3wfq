import os
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as directory:
    database_path = Path(directory) / "comverify.db"
    environment = {**os.environ, "DATABASE_PATH": str(database_path)}
    writer = subprocess.run([sys.executable, str(ROOT / "test_link_state_worker.py"), "write"], cwd=ROOT, env=environment, check=False)
    assert writer.returncode == 0
    reader = subprocess.run([sys.executable, str(ROOT / "test_link_state_worker.py"), "read"], cwd=Path("/tmp"), env=environment, check=False)
    assert reader.returncode == 0
    print("ComVerify local login state survives restart and working-directory changes")
