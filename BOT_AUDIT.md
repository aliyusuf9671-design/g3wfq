# ComVerify Bot Audit

The duplicate-command issue was caused by syncing the same decorated commands globally in `setup_hook` and again as guild commands in `on_ready`. The corrected `bot.py` performs one guild-scoped synchronization after the guild cache is ready, clears stale global commands, clears each guild’s local command set, and avoids repeating the sync after reconnects.

All command modules now use the persisted `get_login_context()` lookup, which joins the guild link to its project and project key. A repeated `/login` refreshes the existing guild link, including its dashboard server ID, guild name, project ID, and timestamp. This prevents an old link from masking a successful re-login.

The final bot-side files are `bot.py`, `database.py`, `server.py`, `backup.py`, `restore.py`, `verification.py`, `announce.py`, `customize.py`, `api.py`, `members.py`, `config.py`, and `test_login_context.py`. The temporary live-validation probes are not required to run the bot.

Live validation on August 21, 2026 confirmed that the bot connected successfully, Discord reported three joined guilds, the global command registry contained zero commands, and each guild contained exactly eight unique commands: `ping`, `help`, `login`, `verify`, `backup`, `restore`, `announce`, and `customize`. The `/restore` command exposes `backup_id` as Discord option type `3`, which is a string and therefore accepts long `CVB-...` public IDs.

To clear stale duplicates after installing this version, stop every older ComVerify bot process, replace the bot files with this set, and start one fresh process. No manual command deletion is required because the new startup clears the global command registry and rewrites the guild-scoped commands. Running multiple bot processes with the same token should still be avoided.

The full interactive command flow—running `/login`, then `/verify`, `/backup`, `/restore`, `/announce`, and `/customize` as a real administrator—still requires an operator to invoke those commands in Discord. Offline syntax, persistence, API-contract, backup-ID, token-authentication, and live command-registry checks passed.
