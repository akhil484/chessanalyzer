import io
import chess
import chess.pgn
import chess.engine

import os
STOCKFISH_PATH = os.environ.get("STOCKFISH_PATH", "/usr/games/stockfish")

def classify(eval_drop):
    if eval_drop < 10:
        return "Best"
    elif eval_drop < 25:
        return "Good"
    elif eval_drop < 50:
        return "Inaccuracy"
    elif eval_drop < 100:
        return "Mistake"
    else:
        return "Blunder"

def analyze_pgn(pgn_text, depth=15):
    game = chess.pgn.read_game(io.StringIO(pgn_text))
    board = game.board()
    engine = chess.engine.SimpleEngine.popen_uci(STOCKFISH_PATH)

    analysis = []
    move_number = 1

    for move in game.mainline_moves():
        info = engine.analyse(board, chess.engine.Limit(depth=depth))
        best_move = info["pv"][0]
        best_move_san = board.san(best_move)
        eval_before = info["score"].pov(board.turn).score(mate_score=10000)

        played_san = board.san(move)
        board.push(move)

        info_after = engine.analyse(board, chess.engine.Limit(depth=depth))
        eval_after = info_after["score"].pov(not board.turn).score(mate_score=10000)

        eval_drop = max(0, eval_before - eval_after)

        analysis.append({
            "move_number": move_number,
            "player": "White" if not board.turn else "Black",
            "played": played_san,
            "best": best_move_san,
            "eval_before": eval_before,
            "eval_after": eval_after,
            "eval_drop": eval_drop,
            "classification": classify(eval_drop),
            "was_best": played_san == best_move_san,
        })

        move_number += 1 if board.turn == chess.WHITE else 0

    engine.quit()
    return analysis