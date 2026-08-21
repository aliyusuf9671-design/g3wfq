# ComVerify Authentication Redesign

The bot now treats the dashboard as the authoritative source for project-key authentication. A successful `/login` validates the key against the dashboard, links the current Discord guild, and mirrors the result locally for command readiness. Repeating `/login` for the same project and guild is now idempotent: it refreshes the guild name, operator ID, and last-seen timestamp and returns success instead of reporting a conflict. A guild already claimed by another project remains rejected, and the three-server project limit remains enforced.

Command synchronization is now guild-aware. Startup clears stale global commands and synchronizes one set to every guild currently joined. When the bot is added to a new server, `on_guild_join` immediately synchronizes the same command set to that new guild. This prevents a new server from showing missing or offline slash commands until the next deployment.

The live validation connected the redesigned bot successfully and found five joined guilds. Discord reported zero global commands and eight unique commands in every guild: `ping`, `help`, `login`, `verify`, `backup`, `restore`, `announce`, and `customize`. This included the newly present guilds.

For Railway, run only one service with the bot token. Configure `DISCORD_TOKEN` and `COMVERIFY_API_URL`. If local state should survive redeployments, mount a Railway volume at `/data` and set `DATABASE_PATH=/data/comverify.db` and `CONFIG_DIRECTORY=/data/config`; dashboard-side linking remains authoritative even when the local mirror is recreated.
