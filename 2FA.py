import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command()
async def prices(ctx):
    embed = discord.Embed(
        title="💻✨ 2FA Services & Prices ✨💻",
        color=discord.Color.blue()
    )

    embed.add_field(
        name="💰 Development Services",
        value=(
            "🔹 **Discord Dev Work** — $10–$20\n"
            "🔹 **Nuke Bot Setup** — $10\n"
            "🔹 **Pinger** — $5"
        ),
        inline=False
    )

    embed.add_field(
        name="⚡ Info",
        value=(
            "✨ Fast delivery\n"
            "✨ Custom options available\n"
            "✨ Open a ticket to order"
        ),
        inline=False
    )

    embed.set_footer(text="2FA Services")
    await ctx.send(embed=embed)

bot.run("MTQ3NzQzMTk5Njc3ODI4NzE1NQ.G1cO1C.GAryOm8trqF9ITPm1VQIQvICwABcl4PtTiEpjM")