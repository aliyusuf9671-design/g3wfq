import os
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def test_login_context_and_relogin_refresh():
    with tempfile.TemporaryDirectory() as directory:
        database_path = str(Path(directory) / "bot-state.db")
        env = os.environ.copy()
        env["DATABASE_PATH"] = database_path
        script = """
from database import initialize_database, get_login_context, is_login_ready
from server import link_dashboard_server
initialize_database()
link_dashboard_server(42, 'Project', 'owner', 'guild-1', 'Old name', 7, 'key-old')
link_dashboard_server(42, 'Project', 'owner', 'guild-1', 'New name', 99, 'key-new')
context = get_login_context('guild-1')
assert context['guild_name'] == 'New name'
assert context['dashboard_server_id'] == 99
assert context['project_key'] == 'key-new'
assert is_login_ready('guild-1')
"""
        subprocess.run([sys.executable, "-c", script], cwd=ROOT, env=env, check=True)


if __name__ == "__main__":
    test_login_context_and_relogin_refresh()
    print("ComVerify unified login context and relogin refresh contract OK")
