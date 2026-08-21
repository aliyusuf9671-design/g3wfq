# ComVerify Railway Deployment

This package is designed to be uploaded as one archive or connected as one GitHub repository. Railway should detect `railway.toml` and start the worker with `python bot.py`. `Procfile` is included as a fallback for deployments that use Procfile discovery.

## Required variables

| Variable | Value |
|---|---|
| `DISCORD_TOKEN` | The Discord bot token, entered only in Railway Variables. |
| `COMVERIFY_API_URL` | `https://comverifydas-yjyffaj4.manus.space` unless the dashboard domain changes. |
| `DATABASE_PATH` | Required for durable login state. Set to `/data/comverify.db` with a Railway volume mounted at `/data`. |
| `CONFIG_DIRECTORY` | Required for durable per-server settings. Set to `/data/config` with the same volume. |

The project-key-only design remains unchanged. The operator enters the dashboard project key per Discord server with `/login`; no separate API secret is required.

## Upload workflow

Create a new Railway service from the attached ZIP, or extract its contents into a new repository and connect that repository to Railway. In Railway, open **Variables** and add `DISCORD_TOKEN` and `COMVERIFY_API_URL`. Do not place the real token in the ZIP, `.env` file, Git history, or chat.

After the first deployment, stop any older ComVerify bot process using the same token. The corrected startup clears stale global slash commands and publishes one guild-scoped command set. Restarting multiple copies of the same bot can cause connection conflicts even when the code is correct.

Attach a Railway volume mounted at `/data` before deploying, then set `DATABASE_PATH=/data/comverify.db` and `CONFIG_DIRECTORY=/data/config`. The dashboard is authoritative for validating project keys, but the bot uses its local mirror to let all commands recognize a successful `/login`; without the volume, a redeploy can erase that mirror and commands will correctly ask for `/login` again. This is the required persistence setup for Railway.

## Included implementation

The archive contains the corrected command synchronization in `bot.py`, the shared login context in `database.py`, repeated-login refresh handling in `server.py`, consistent command guards across backup, restore, verification, announcements, and customization, and the regression test `test_login_context.py`.
