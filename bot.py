import os
import sys
import discord
from discord import app_commands
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Ruxsat etilgan rollar
ALLOWED_ROLES = [
    "Lider",
    "Katta Admin",
    "Admin",
    "Zam (9-daraja)",
]


def has_permission_check(role_names):
  async def predicate(interaction: discord.Interaction) -> bool:
    # Server egasi har doim ruxsatga ega
    if interaction.user == interaction.guild.owner:
      return True

    user_roles = [role.name for role in interaction.user.roles]
    if any(role in user_roles for role in role_names):
      return True

    await interaction.response.send_message(
        "Kechirasiz, bu buyruqni bajarish uchun ruxsatingiz yo‘q.",
        ephemeral=True,
    )
    return False

  return app_commands.check(predicate)


@bot.tree.command(name="ovoz", description="Ovoz yozishni boshlash")
@has_permission_check(ALLOWED_ROLES)
async def voice_start(interaction: discord.Interaction):
  await interaction.response.send_message(
      "Ovoz yozish jarayoni boshlandi.", ephemeral=False
  )


@bot.tree.command(name="toxta", description="Ovoz yozishni to'xtatish")
@has_permission_check(ALLOWED_ROLES)
async def voice_stop(interaction: discord.Interaction):
  await interaction.response.send_message(
      "Ovoz yozish to‘xtatildi.", ephemeral=False
  )


@bot.tree.command(name="help", description="Yordam menyusini ko'rish")
@has_permission_check(ALLOWED_ROLES)
async def help_cmd(interaction: discord.Interaction):
  await interaction.response.send_message(
      (
          "Yordam menyusi:\n"
          "/ovoz — Yozishni boshlash\n"
          "/toxta — Yozishni to‘xtatish"
      ),
      ephemeral=True,
  )


@bot.event
async def on_ready():
  await bot.tree.sync()
  print(f"Bot muvaffaqiyatli ishga tushdi: {bot.user}")


TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
  print("XATOLIK: DISCORD_TOKEN topilmadi!")
  sys.exit(1)

try:
  bot.run(TOKEN)
except Exception as e:
  print(f"ISHGA TUSHIRISHDA XATOLIK: {e}")