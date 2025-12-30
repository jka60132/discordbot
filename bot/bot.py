import logging
import discord
from discord.ext import commands

from .config import get_settings
from .logging_config import setup_logging

log = logging.getLogger("terminator")

COGS = (
    "bot.cogs.basic",
)

class TerminatorBot(commands.Bot):
    def __init__(self) -> None:
        intents = discord.Intents.default()
        # Needed to read message content for the "hello" trigger
        intents.message_content = True

        super().__init__(
            command_prefix="!",
            intents=intents,
        )

    async def setup_hook(self) -> None:
        for ext in COGS:
            await self.load_extension(ext)

        # Sync slash commands globally
        await self.tree.sync()
        log.info("Slash commands synced.")

    async def on_ready(self) -> None:
        log.info("Logged in as %s (id=%s)", self.user, getattr(self.user, "id", None))

def main() -> None:
    setup_logging()
    settings = get_settings()
    bot = TerminatorBot()
    bot.run(settings.token)
