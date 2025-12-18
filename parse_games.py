import chess.pgn
import io

def extract_pgn_metadata(pgn_text):
    game = chess.pgn.read_game(io.StringIO(pgn_text))
    headers = game.headers

    return {
        "eco": headers.get("ECO"),
        "opening": headers.get("Opening"),
        "white": headers.get("White"),
        "black": headers.get("Black"),
        "result": headers.get("Result")
    }