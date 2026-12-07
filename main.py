import discord
import logging
import os

from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv
from storage import add_quote

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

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

@bot.tree.command(name="citate", description="Macht ein Zitat")
@app_commands.describe(user="Der Dichter", message="Seine Worte für die Menschheit")

async def citate(interaction: discord.Interaction, user: discord.Member, message: str):
    if interaction.channel:

        guild_id = interaction.guild.id if interaction.guild else None
        channel_id = interaction.channel.id if interaction.channel else None

        add_quote(guild_id, channel_id, user.id, user.display_name, interaction.user.id, message)

        if interaction.channel:
            await interaction.channel.send(f'> "{message}"\n- {user.mention}')

    await interaction.response.send_message("Zitat gesendet!", ephemeral=True)

bot.run(token, log_handler=handler, log_level=logging.DEBUG)