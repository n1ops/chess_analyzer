import chess
import chess.pgn
import chess.engine
import io
import os

def analyze_game(
    pgn_text,
    analyze_white,
    engine_path,
    depth,
    threads
):
    if not os.path.exists(engine_path):
        raise RuntimeError(f"Stockfish not found at path: {engine_path}")

    engine = chess.engine.SimpleEngine.popen_uci(engine_path)
    engine.configure({"Threads": threads})

    game = chess.pgn.read_game(io.StringIO(pgn_text))
    board = game.board()

    evaluations = []

    for move in game.mainline_moves():
        is_player_move = board.turn == analyze_white

        # IMPORTANT: compute SAN BEFORE pushing the move
        san_move = board.san(move)

        if is_player_move:
            info_before = engine.analyse(
                board, chess.engine.Limit(depth=depth)
            )
            eval_before = info_before["score"].pov(
                analyze_white
            ).score(mate_score=10000)

        board.push(move)

        if is_player_move:
            info_after = engine.analyse(
                board, chess.engine.Limit(depth=depth)
            )
            eval_after = info_after["score"].pov(
                analyze_white
            ).score(mate_score=10000)

            evaluations.append({
                "move_number": board.fullmove_number,
                "move": san_move,
                "eval_before": eval_before / 100,
                "eval_after": eval_after / 100,
                "delta": (eval_after - eval_before) / 100
            })

    engine.quit()
    return evaluations
