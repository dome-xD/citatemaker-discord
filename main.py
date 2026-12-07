from pathlib import Path

import discord
import logging
import os

from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv
from storage import add_quote
from datetime import datetime, timezone

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

MONATE = {
    1: "Jan.",
    2: "Feb.",
    3: "März",
    4: "Apr.",
    5: "Mai",
    6: "Juni",
    7: "Juli",
    8: "Aug.",
    9: "Sept.",
    10: "Okt.",
    11: "Nov.",
    12: "Dez.",
}

current_month = MONATE[datetime.now().month]
UPLOAD_DIR = Path("uploads/images")

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix = '!', intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"We are ready to go in, {bot.user.name}")

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}!")


@bot.tree.command(name="upload_image", description="Bild für User hochladen")
@app_commands.describe(user="Bilder von welchen User?", image="Seine Worte für die Menschheit")
async def upload_image(interaction: discord.Interaction, user: discord.Member, image: discord.Attachment):

    await interaction.response.defer(ephemeral=True)

    user_dir = UPLOAD_DIR / str(user.id)
    user_dir.mkdir(parents=True, exist_ok=True)

    ext = Path(image.filename).suffix.lower() or ".png"
    filename = f"{interaction.id}{ext}"
    target_path = user_dir / filename

    await image.save(target_path)
    await interaction.followup.send(
        f"Bild für {user.mention} gespeichert unter `{target_path}`!",
        ephemeral=True,
    )


@bot.tree.command(name="quote", description="Macht ein Zitat")
@app_commands.describe(user="Der Dichter", message="Seine Worte für die Menschheit")
async def citate(interaction: discord.Interaction, user: discord.Member, message: str):

    if interaction.channel:
        guild_id = interaction.guild.id if interaction.guild else None
        channel_id = interaction.channel.id if interaction.channel else None
        add_quote(guild_id, channel_id, user.id, user.display_name, interaction.user.id, message)

        if interaction.channel:
            await interaction.channel.send(f'# "{message}"\n> -# {user.mention}, {current_month} {datetime.now().year}')

        activity = discord.CustomActivity(name=f'💬 "{message}"')
        await bot.change_presence(status=discord.Status.online, activity=activity)

    await interaction.response.send_message("Zitat gesendet!", ephemeral=True)

bot.run(token, log_handler=handler, log_level=logging.DEBUG)