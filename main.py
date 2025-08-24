import discord
from discord.ext import commands, tasks
import os
import asyncio

# Intents setup
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# List of banned words (including common bypass attempts)
BANNED_WORDS = [
    "nigga", "nigger", "porn", "slut", "twat", "retard",
    "niqqa", "n1gga", "n!gga", "nigg3r", "n!gg3r"
]

# Replace with your server's admin role names
ADMIN_ROLES = ["Admin", "Trial Admin", "Trial Moderator", "Moderator", "Community Manager", "Head Developer"]
MUTED_ROLE_NAME = "Muted"  # Make sure this role exists in your server

@bot.event
async def on_member_join(member):
    try:
        await member.send(
            "Welcome to Horror Engine by Bandit!\n\n"
            "What is Horror Engine?\n"
            "Horror Engine is a Roblox developer team/community that creates Roblox horror games. "
            "Our first project is underway and many more are coming!"
        )
    except:
        pass

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    msg_lower = message.content.lower().replace(" ", "")

    for word in BANNED_WORDS:
        if word in msg_lower:
            # Delete the message
            try:
                await message.delete()
            except:
                pass

            # Add muted role
            muted_role = discord.utils.get(message.guild.roles, name=MUTED_ROLE_NAME)
            if muted_role:
                await message.author.add_roles(muted_role)

            # DM the offender
            try:
                await message.author.send(
                    "You broke the server rules! You are muted for 20 minutes until moderators take action."
                )
            except:
                pass

            # Notify admins
            for member in message.guild.members:
                if any(role.name in ADMIN_ROLES for role in member.roles):
                    try:
                        await member.send(
                            f"{message.author} said a banned word and was muted."
                        )
                    except:
                        pass

            # Unmute after 20 minutes
            if muted_role:
                await asyncio.sleep(1200)  # 20 minutes
                await message.author.remove_roles(muted_role)

            return

    await bot.process_commands(message)

# Load token from environment variable
TOKEN = os.environ['DISCORD_TOKEN']
bot.run(TOKEN)
