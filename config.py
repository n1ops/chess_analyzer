import os
from dotenv import load_dotenv

load_dotenv()

def required(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


# Required
CHESS_USERNAME = required("CHESS_USERNAME")
STOCKFISH_PATH = required("STOCKFISH_PATH")

# Optional with defaults
NUM_GAMES = int(os.getenv("NUM_GAMES", 50))
TIME_CLASS = os.getenv("TIME_CLASS", "rapid")

STOCKFISH_DEPTH = int(os.getenv("STOCKFISH_DEPTH", 14))
STOCKFISH_THREADS = int(os.getenv("STOCKFISH_THREADS", 2))

RAW_DATA_PATH = "data/raw/games.json"
PROCESSED_DATA_DIR = "data/processed"