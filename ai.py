"""Computer opponent using minimax.

The AI tries its own moves and the opponent's answers a few moves ahead.
It assumes the opponent always plays its best move, and picks the move
that gives the best result for itself. "Depth" = how many moves it looks ahead.
"""

import random

from board import legal_moves, make_move, treasure_of

DEPTH = {"easy": 2, "normal": 4, "hard": 6}


def evaluate(board, ai_player):
    """Score of a board for the AI: its treasure minus the opponent's treasure."""
    return board[treasure_of(ai_player)] - board[treasure_of(1 - ai_player)]


def minimax(board, player, depth, ai_player):
    """Best score the AI can reach from this board. `player` moves now."""
    moves = legal_moves(board, player)
    if depth == 0 or not moves:
        return evaluate(board, ai_player)

    scores = []
    for pit in moves:
        result = make_move(board, player, pit)
        if result.game_over:
            scores.append(evaluate(result.board, ai_player))
        else:
            # After an extra turn next_player is the same player again.
            scores.append(minimax(result.board, result.next_player, depth - 1, ai_player))

    # The AI takes the highest score, the opponent the lowest.
    return max(scores) if player == ai_player else min(scores)


def score_moves(board, player, depth):
    """Score of every possible move for `player`. Also used for move hints.

    Returns a dict {pit: score}.
    """
    scores = {}
    for pit in legal_moves(board, player):
        result = make_move(board, player, pit)
        if result.game_over:
            scores[pit] = evaluate(result.board, player)
        else:
            scores[pit] = minimax(result.board, result.next_player, depth - 1, player)
    return scores


def best_move(board, player, difficulty):
    """The pit the AI plays. Equally good moves are chosen at random,
    so the game does not feel the same every time."""
    scores = score_moves(board, player, DEPTH[difficulty])
    best_score = max(scores.values())
    best_pits = [pit for pit, score in scores.items() if score == best_score]
    return random.choice(best_pits)
