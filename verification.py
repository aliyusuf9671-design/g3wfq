import os

import discord

from api import ComVerifyAPI
from database import get_login_context


class VerifyView(discord.ui.View):
    def __init__(self, authorization_url: str, settings: dict | None = None):
        super().__init__(timeout=None)
        settings = settings or {}
        label = settings.get("buttonText") or "Authorize Discord"
        emoji = settings.get("buttonEmoji") or "✅"
        self.add_item(discord.ui.Button(label=label[:80], style=discord.ButtonStyle.link, emoji=emoji, url=authorization_url))


async def send_verification_embed(interaction: discord.Interaction):
    guild = interaction.guild
    if guild is None:
        await interaction.response.send_message("❌ This command can only be used inside a server.", ephemeral=True)
        return
    linked = get_login_context(str(guild.id))
    if not linked or not linked["project_key"]:
        await interaction.response.send_message("🔒 **ComVerify isn't set up yet.**\n\nUse `/login` with your dashboard project key first.", ephemeral=True)
        return
    dashboard_server_id = linked["dashboard_server_id"]
    if not dashboard_server_id:
        await interaction.response.send_message("⚠️ This server was linked with an older bot version. Run `/login` again with the project key to enable member authorization.", ephemeral=True)
        return

    settings = {}
    status, result = await ComVerifyAPI().get_settings(linked["project_key"], str(guild.id))
    if status == 200 and result.get("success"):
        settings = result.get("settings") or {}
    base_url = os.getenv("COMVERIFY_API_URL", "https://comverifydas-yjyffaj4.manus.space").rstrip("/")
    authorization_url = f"{base_url}/api/oauth/discord/verify/start?server_id={dashboard_server_id}"
    raw_colour = str(settings.get("embedColour") or "#3fe28b").lstrip("#")
    try:
        colour = discord.Color(int(raw_colour, 16))
    except ValueError:
        colour = discord.Color.green()
    embed = discord.Embed(
        title=settings.get("embedTitle") or "Authorize with Discord",
        description=settings.get("embedDescription") or "Click the button below to authorize ComVerify. Your Discord account will be added to this connected server and recorded for member synchronization and backups.",
        color=colour,
    )
    embed.set_footer(text="ComVerify • Member authorization")
    await interaction.response.send_message(embed=embed, view=VerifyView(authorization_url, settings))
