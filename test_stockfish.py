import chess
import chess.engine

engine = chess.engine.SimpleEngine.popen_uci(
    r"C:\Tools\stockfish\stockfish.exe"
)

board = chess.Board()
info = engine.analyse(board, chess.engine.Limit(depth=10))
score = info["score"].white().score(mate_score=10000)

print("Eval:", score)

engine.quit()
