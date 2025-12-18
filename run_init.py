import json
import os

from config import *
from fetch_games import fetch_last_rapid_games
from parse_games import extract_pgn_metadata
from engine import analyze_game
from analysis import annotate_evaluations, find_loss_point
from aggregate import (
    average_eval_drop_by_move,
    top_blunder_motifs,
    opening_performance
)
from opening_detector import resolve_opening_name

# ---------------------------
# Setup output directories
# ---------------------------
os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

# ---------------------------
# Fetch games
# ---------------------------
print("Fetching games...")
games = fetch_last_rapid_games(CHESS_USERNAME, NUM_GAMES)

with open(RAW_DATA_PATH, "w") as f:
    json.dump(games, f, indent=2)

all_evals = []
game_summaries = []

# ---------------------------
# Process each game
# ---------------------------
for idx, game in enumerate(games):
    print(f"Analyzing game {idx + 1}/{len(games)}")

    pgn = game["pgn"]
    metadata = extract_pgn_metadata(pgn)

    is_white = metadata["white"].lower() == CHESS_USERNAME.lower()

    evals = analyze_game(
        pgn_text=pgn,
        analyze_white=is_white,
        engine_path=STOCKFISH_PATH,
        depth=STOCKFISH_DEPTH,
        threads=STOCKFISH_THREADS
    )

    evals = annotate_evaluations(evals)
    loss_move = find_loss_point(evals)

    game_id = game.get("url", "").split("/")[-1]

    # ✅ OPENING RESOLUTION (CORRECT PLACE)
    opening_name = resolve_opening_name(
        opening=metadata.get("opening"),
        eco=metadata.get("eco")
    )

    game_output = {
        "game_id": game_id,
        "opening": opening_name,
        "eco": metadata.get("eco"),
        "result": (
            "loss"
            if game["white"]["result"] == "lose"
            or game["black"]["result"] == "lose"
            else "other"
        ),
        "loss_point_move": loss_move,
        "evaluations": evals
    }

    with open(f"{PROCESSED_DATA_DIR}/game_{game_id}_eval.json", "w") as f:
        json.dump(game_output, f, indent=2)

    all_evals.append(evals)
    game_summaries.append(game_output)

# ---------------------------
# Aggregates
# ---------------------------
aggregates = {
    "average_eval_drop_by_move": average_eval_drop_by_move(all_evals),
    "top_blunder_motifs": top_blunder_motifs(all_evals),
    "opening_performance": opening_performance(game_summaries)
}

with open(f"{PROCESSED_DATA_DIR}/aggregates.json", "w") as f:
    json.dump(aggregates, f, indent=2)

print("Initialization complete.")
