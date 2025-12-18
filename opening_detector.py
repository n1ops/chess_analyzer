from pathlib import Path
import json
import chess.pgn
import io

ECO_DB_PATH = Path("resources/eco_openings.json")

with open(ECO_DB_PATH, "r", encoding="utf-8") as f:
    ECO_DB = json.load(f)

ECO_LOOKUP = {}

for entry in ECO_DB:
    eco = entry.get("eco")
    name = entry.get("name")
    if eco and name and eco not in ECO_LOOKUP:
        ECO_LOOKUP[eco] = name


def resolve_opening_name(opening, eco):
    """
    Priority:
    1. Explicit opening name (if present)
    2. ECO code lookup
    3. Unknown
    """
    if opening:
        return opening
    if eco and eco in ECO_LOOKUP:
        return ECO_LOOKUP[eco]
    return "Unknown"

def infer_opening_from_pgn(pgn_text, max_plies=12):
    game = chess.pgn.read_game(io.StringIO(pgn_text))
    board = game.board()

    played_moves = []
    for i, move in enumerate(game.mainline_moves()):
        if i >= max_plies:
            break
        played_moves.append(move.uci())
        board.push(move)

    best_match = None
    best_len = 0

    for opening in ECO_DB:
        ref = opening["moves"]
        if played_moves[:len(ref)] == ref and len(ref) > best_len:
            best_match = opening
            best_len = len(ref)

    if best_match:
        return best_match["name"], best_match["eco"]
    return "Unknown", None
