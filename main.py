
import os
import discord
from discord import app_commands

class NexaBot(discord.Client):
    def __init__(self):
        super().__init__(
            intents=discord.Intents.default()
        )
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

bot = NexaBot()

@bot.tree.command(
    name="pakpay",
    description="Show Nexa Blox payment details"
)
async def pakpay(interaction: discord.Interaction):
    await interaction.response.send_message(
        "Official number of Nexa blox\n"
        "Number: 03422546664\n"
        "Name: Muhammad Amin\n"
        "Method: Easypaisa"
    )

bot.run(os.getenv("DISCORD_TOKEN"))
