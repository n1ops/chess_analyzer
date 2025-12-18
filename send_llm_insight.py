import json
import os
from dotenv import load_dotenv
load_dotenv()
from config import CHESS_USERNAME, PROCESSED_DATA_DIR
from llm.build_prompt import build_llm_prompt
from llm.client import get_llm_insight
from discord.send_discord import send_to_discord


WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")
if not WEBHOOK_URL:
    raise RuntimeError("DISCORD_WEBHOOK_URL not set")

with open(f"{PROCESSED_DATA_DIR}/aggregates.json") as f:
    aggregates = json.load(f)

prompt = build_llm_prompt(aggregates, CHESS_USERNAME)
insight = get_llm_insight(prompt)

message = f"🧠 **Chess Coach Insight — {CHESS_USERNAME}**\n\n{insight}"

send_to_discord(WEBHOOK_URL, message)

print("LLM insight sent to Discord.")
