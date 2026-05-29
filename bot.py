import discord
import requests

TOKEN = "ENTER_YOUR_TOKEN_HERE"

def get_meme():
    response = requests.get("https://meme-api.com/gimme")
    data = response.json()
    return data["url"]

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"✅ Logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content == "$hello":
        await message.channel.send("Hello World!")

    if message.content == "$meme":
        await message.channel.send(get_meme())

client.run(TOKEN)