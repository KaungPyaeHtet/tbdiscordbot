import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import imageCat 
import music

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

client = commands.Bot(command_prefix="!", help_command=commands.MinimalHelpCommand(), intents=intents)


@client.event
async def on_ready():
    print(f"Logged on as {client.user}")

@client.command(help="Return pong")
async def ping(message):
    await message.send("Pong!")


@client.command(help="Return cat image")
async def meow(message):
    await imageCat.cat(message)

@client.command(help="Play the song")
async def play(message, *, search):
    await music.play(message, search)

@client.command(help="Disconnect from voice channel")
async def stop(message):
    await music.stop(message)

client.run(TOKEN)
