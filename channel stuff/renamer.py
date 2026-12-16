import asyncio
import os

import discord
import emoji
import regex as re
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('backup_token')
intents = discord.Intents.all()
client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message: discord.Message):
    if message.author == client.user:
        return
    await message.delete()
    cats = [1472925133244072102, 926090651840442409, 1482000287508987934, 1475927265555648566, 925805443887022123, 1511799272390267012, 926083960944087100, 1475937863202898001]
    if message.author.id == 398769543482179585 and message.content.startswith("!rename"):
        for cat_id in cats:
            cat = message.guild.get_channel(cat_id) #type:ignore
            assert isinstance(cat, discord.CategoryChannel)
            for chan in cat.channels:
                chan_name = discord.utils.escape_markdown(chan.name)
                
                found = emoji.emoji_list(chan_name)
                icon = found[0]["emoji"] if found else ""
                match = re.search(r"[A-Za-z].*", chan_name)
                name = match.group().strip("-") if match else ""
                new_name = "〈" + icon + "〉" + name
                await chan.edit(name=new_name)
                
        
        
if TOKEN:
    client.run(TOKEN)
else:
    raise ReferenceError("TOKEN doesnt exist")
