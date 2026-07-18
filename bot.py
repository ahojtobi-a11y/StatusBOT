import discord
from discord import app_commands
import os

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.members = True

client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

@client.event
async def on_ready():
    await tree.sync()
    print(f"Bot je online ako {client.user}")

@tree.command(name="hram", description="Nastaví stav hrania")
async def hram(interaction: discord.Interaction):
    user = interaction.user
    nick = user.display_name

    nick = nick.replace(" 🟢", "").replace(" 🔴", "")
    await user.edit(nick=nick + " 🟢")

    await interaction.response.send_message("🟢 Nastavené: hráš", ephemeral=True)

@tree.command(name="nehram", description="Nastaví stav nehrania")
async def nehram(interaction: discord.Interaction):
    user = interaction.user
    nick = user.display_name

    nick = nick.replace(" 🟢", "").replace(" 🔴", "")
    await user.edit(nick=nick + " 🔴")

    await interaction.response.send_message("🔴 Nastavené: nehrá", ephemeral=True)

client.run(TOKEN)
