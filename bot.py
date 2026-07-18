import discord
from discord.ext import commands

TOKEN = "MTUyNzk5OTA5MDM0MzAxODU0Ng.GXz3iJ.x7SW3Ogyj0dBj6yKYSNxgqJH3y-VCKad983ugM"

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Connecté en tant que {bot.user}")


@bot.command()
async def ping(ctx):
    await ctx.send("Pong ! 🏓")


bot.run(TOKEN)