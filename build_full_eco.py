import csv
import json
import chess
from pathlib import Path

TSV_FILES = [
    Path("resources/a.tsv"),
    Path("resources/b.tsv"),
    Path("resources/c.tsv"),
    Path("resources/d.tsv"),
    Path("resources/e.tsv")
]

OUTPUT = Path("resources/eco_openings.json")

openings = []

for tsv in TSV_FILES:
    with open(tsv, encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            eco = row.get("eco")
            name = row.get("name")
            san_moves = row.get("pgn", "").split()

            board = chess.Board()
            uci_moves = []

            try:
                for san in san_moves:
                    move = board.parse_san(san)
                    uci_moves.append(move.uci())
                    board.push(move)
            except Exception:
                continue  # skip invalid SAN lines

            openings.append({
                "eco": eco,
                "name": name,
                "moves": uci_moves
            })

with open(OUTPUT, "w", encoding="utf-8") as f:
    json.dump(openings, f, indent=2)

print(f"Converted {len(openings)} openings to JSON")
