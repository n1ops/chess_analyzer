import json
import os
from dotenv import load_dotenv

from discord.format_summary import format_discord_summary
from discord.send_discord import send_to_discord
from config import CHESS_USERNAME, PROCESSED_DATA_DIR

load_dotenv()

WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")
if not WEBHOOK_URL:
    raise RuntimeError("DISCORD_WEBHOOK_URL not set")

with open(f"{PROCESSED_DATA_DIR}/aggregates.json") as f:
    aggregates = json.load(f)

message = format_discord_summary(aggregates, CHESS_USERNAME)
send_to_discord(WEBHOOK_URL, message)

print("Discord summary sent.")