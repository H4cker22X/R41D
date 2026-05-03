import discord
import asyncio
import os
from discord.ext import commands
from discord import app_commands

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Logged in as {bot.user}")

@bot.tree.command(name="raid", description="Repeat a message safely using interaction replies")
@app_commands.describe(msg="Message", times="How many times (max 20)")
async def raid(interaction: discord.Interaction, msg: str, times: int):
    await interaction.response.defer()

    times = max(1, min(times, 20))

    for _ in range(times):
        await interaction.followup.send(msg)
        await asyncio.sleep(0.5)

bot.run(TOKEN)