import discord
from discord.ext import commands
from config import TOKEN
from model import get_class

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)
@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')
@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')
@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)
    

@bot.command()
async def check (ctx):
    if ctx.message.attachment:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./attachments/{file_name}")
            await attachment.save(f"Saved image to ./attachments/{attachment.file_name}")
        else:
            await ctx.send("No attachments found in the message.")
bot.run(TOKEN)
