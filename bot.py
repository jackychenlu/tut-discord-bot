"""Tut Discord bot (archived learning project, 2020).

Token is read from the DISCORD_TOKEN environment variable only.
Never put a real token in code or in setting.json.
"""
import asyncio
import json
import os

import discord
from discord.ext import commands

SETTING_PATH = os.path.join(os.path.dirname(__file__), "setting.json")
jdata = {}
if os.path.exists(SETTING_PATH):
    with open(SETTING_PATH, mode="r", encoding="utf8") as jfile:
        jdata = json.load(jfile)

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
bot = commands.Bot(command_prefix="f!", intents=intents)


@bot.event
async def on_ready():
    print(">>Bot is online<<")


def _channel(channel_id):
    try:
        return bot.get_channel(int(channel_id))
    except (TypeError, ValueError):
        return None


@bot.event
async def on_member_join(member):
    channel = _channel(os.environ.get("WELCOME_CHANNEL_ID") or jdata.get("welcomechannel"))
    if channel is not None:
        await channel.send(f"{member}-沒朋友怪進來了喔!")


@bot.event
async def on_member_remove(member):
    channel = _channel(os.environ.get("LEAVE_CHANNEL_ID") or jdata.get("leavechannel"))
    if channel is not None:
        await channel.send(f"{member}-有朋友快滾!")


async def main():
    cmds_dir = os.path.join(os.path.dirname(__file__), "cmds")
    for filename in os.listdir(cmds_dir):
        if filename.endswith(".py"):
            await bot.load_extension(f"cmds.{filename[:-3]}")
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise SystemExit("DISCORD_TOKEN environment variable is not set")
    await bot.start(token)


if __name__ == "__main__":
    asyncio.run(main())
