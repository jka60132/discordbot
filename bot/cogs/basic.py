import discord
from discord.ext import commands
from discord import app_commands

from ..utils.text import normalize

TERMINATOR_GREETING = "Hi there, how the Terminator can help you?"

class Basic(commands.Cog):
    """Basic commands and simple message responses."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="hello", description="Say hello to Terminator")
    async def hello(self, interaction: discord.Interaction) -> None:
        await interaction.response.send_message(TERMINATOR_GREETING)

    @app_commands.command(name="ping", description="Check bot latency")
    async def ping(self, interaction: discord.Interaction) -> None:
        latency_ms = round(self.bot.latency * 1000)
        await interaction.response.send_message(f"Pong! {latency_ms}ms")

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message) -> None:
        if message.author.bot:
            return

        content = normalize(message.content)

        # Example trigger: user says hello/hi/hey
        if content in {"hello", "hi", "hey", "hola"}:
            await message.channel.send(TERMINATOR_GREETING)

async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Basic(bot))
