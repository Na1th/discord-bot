import discord
import os
from discord.ext import commands

intents = discord.Intents.all()
bot = commands.Bot(command_prefix='!', intents=intents)

user_balances = {}

@bot.event
async def on_ready():
    print(f'Бот {bot.user} запущен!')

@bot.command()
async def bal(ctx):
    user_id = str(ctx.author.id)
    balance = user_balances.get(user_id, 0)
    await ctx.send(f'💰 Баланс: {balance} монет')

@bot.command()
async def daily(ctx):
    user_id = str(ctx.author.id)
    current = user_balances.get(user_id, 0)
    reward = 100
    user_balances[user_id] = current + reward
    await ctx.send(f'🎁 +{reward} монет! Всего: {current + reward}')

bot.run(os.environ['TOKEN'])
