import discord
from discord.ext import commands
from discord import app_commands
import random
import aiohttp

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Rizzline templates
rizz_templates = [
    "Are you a {noun}? Because {compliment}",
    "Do you have a {object}? Because {compliment}",
    "Is your {body_part} made of {material}? Because {compliment}"
]

rizz_words = {
    "noun": ["magician", "star", "sunshine", "angel"],
    "object": ["map", "key", "ticket", "Wi-Fi"],
    "body_part": ["eyes", "smile", "voice", "hands"],
    "material": ["gold", "light", "magic", "diamond"],
    "compliment": [
        "you just made everything disappear",
        "I got lost in your beauty",
        "you're shining brighter than anything",
        "you just made my heart skip a beat"
    ]
}

# On bot ready
@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Logged in as {bot.user}")

# Ban command
@bot.tree.command(name="ban", description="Ban a member")
@app_commands.describe(member="The member to ban", reason="Reason for ban")
async def ban(interaction: discord.Interaction, member: discord.Member, reason: str = None):
    await member.ban(reason=reason)
    await interaction.response.send_message(f"Banned {member} ✅")

# Kick command
@bot.tree.command(name="kick", description="Kick a member")
@app_commands.describe(member="The member to kick", reason="Reason for kick")
async def kick(interaction: discord.Interaction, member: discord.Member, reason: str = None):
    await member.kick(reason=reason)
    await interaction.response.send_message(f"Kicked {member} ✅")

# Mute command
@bot.tree.command(name="mute", description="Mute a member")
@app_commands.describe(member="The member to mute")
async def mute(interaction: discord.Interaction, member: discord.Member):
    mute_role = discord.utils.get(interaction.guild.roles, name="Muted")
    if not mute_role:
        mute_role = await interaction.guild.create_role(name="Muted")
        for channel in interaction.guild.channels:
            await channel.set_permissions(mute_role, speak=False, send_messages=False)
    await member.add_roles(mute_role)
    await interaction.response.send_message(f"Muted {member} ✅")

# Meme command from Reddit
@bot.tree.command(name="meme", description="Send a random meme from r/memes")
async def meme(interaction: discord.Interaction):
    async with aiohttp.ClientSession() as session:
        async with session.get("https://www.reddit.com/r/memes/top/.json?limit=50", headers={"User-Agent": "DiscordBot"}) as resp:
            data = await resp.json()
            memes = [post["data"]["url"] for post in data["data"]["children"] if post["data"]["post_hint"] == "image"]
            await interaction.response.send_message(random.choice(memes))

# Cat meme command
@bot.tree.command(name="catpic", description="Send a funny cat meme")
async def catpic(interaction: discord.Interaction):
    async with aiohttp.ClientSession() as session:
        async with session.get("https://www.reddit.com/r/catmemes/top/.json?limit=50", headers={"User-Agent": "DiscordBot"}) as resp:
            data = await resp.json()
            cats = [post["data"]["url"] for post in data["data"]["children"] if post["data"]["post_hint"] == "image"]
            await interaction.response.send_message(random.choice(cats))

# Generate dynamic rizzline
@bot.tree.command(name="rizzline", description="Generate a rizz line")
async def rizzline(interaction: discord.Interaction):
    template = random.choice(rizz_templates)
    line = template.format(
        noun=random.choice(rizz_words["noun"]),
        object=random.choice(rizz_words["object"]),
        body_part=random.choice(rizz_words["body_part"]),
        material=random.choice(rizz_words["material"]),
        compliment=random.choice(rizz_words["compliment"])
    )
    await interaction.response.send_message(line)

# Ping command
@bot.tree.command(name="ping", description="Check bot latency")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(f"Pong! {round(bot.latency*1000)}ms")

# Run bot
bot.run("YOUR_BOT_TOKEN_HERE")
