import discord
import logging
import os

from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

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

@bot.event
async def on_member_join(member):
    await member.send(f"Welcome to the server {member.name}!")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if "shit" in message.content.lower():
        await message.delete()
        await message.channel.send(f"{message.author.mention}, this message was not nice :( ...")

    await bot.process_commands(message)

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}!")

@bot.tree.command(name="citate", description="Macht ein Zitat")
@app_commands.describe(message="Die zu sendende Nachricht")
async def write(interaction: discord.Interaction, message: str):
    # Nachricht öffentlich in den aktuellen Kanal senden
    if interaction.channel:
        await interaction.channel.send(message)

    # Bestätigung nur für dich (verhindert "Die Anwendung hat nicht reagiert")
    await interaction.response.send_message(
        "Nachricht gesendet!", ephemeral=True
    )

bot.run(token, log_handler=handler, log_level=logging.DEBUG)