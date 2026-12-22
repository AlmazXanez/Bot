import os
import re
import json
import asyncio
from datetime import datetime, timezone, timedelta
import discord
from discord.ext import tasks

# Kutubxona: pip install py-cord[voice]
TOKEN = os.getenv("DISCORD_TOKEN", "SIZNING_BOT_TOKENINGIZ")
DATA_FILE = "activity.json"

# Ruxsat etilgan ishonchli rollar (yuqoridan pastga)
TRUSTED_ROLES = {
    "Server Egasi",
    "Zam",
    "Asosiy Admin",
    "Admin",
    "Lider",
}

#—