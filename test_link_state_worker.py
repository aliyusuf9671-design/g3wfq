import sys

from database import initialize_database, is_server_linked
from server import link_dashboard_server

if sys.argv[1] == "write":
    initialize_database()
    link_dashboard_server(project_id=42, project_name="Contract Test Project", owner_id="987654321", guild_id="123456789", guild_name="Contract Test Guild", dashboard_server_id=7, project_key="cv-test-key")
    raise SystemExit(0 if is_server_linked("123456789") else 1)

if sys.argv[1] == "read":
    initialize_database()
    raise SystemExit(0 if is_server_linked("123456789") else 1)

raise SystemExit(2)
