import os
import random

import discord
from discord.ext import commands
from core.classes import Cog_Extension
from core.settings import ROOT, load_settings

DEFAULT_PICS = ["pic/bad1.png", "pic/bad2.png"]

class react(Cog_Extension):
    #我就爛
    @commands.command()
    async def pic(self, ctx):
        random_pic = random.choice(load_settings().get('picbad') or DEFAULT_PICS)
        # 相對路徑以專案資料夾為準，從哪裡啟動都找得到
        pic = discord.File(os.path.join(ROOT, random_pic))
        await ctx.send(file=pic)

async def setup(bot):
    await bot.add_cog(react(bot))
