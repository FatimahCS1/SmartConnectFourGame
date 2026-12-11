"""
Copyright (CC) 2026 Fatimah Abdullah Alhabshi, Sedra Amro Alyaseen, Majd Idris 
This software was developed as part of a project for CS1360 course at Imam 
Mohammad ibn Saud Islamic University. 
Permission is granted to use, copy, and modify this software for educational and non
commercial research purposes only, provided that proper attribution is given to the 
authors and the university. 
Commercial use, sublicensing, or redistribution for profit is prohibited without prior 
written approval from Imam Mohammad ibn Saud Islamic University. 
This program is distributed in the hope that it will be useful, but WITHOUT ANY 
WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS 
FOR A PARTICULAR PURPOSE.   
The above copyright notice and this permission notice shall be included in all copies or 
substantial portions of the Software. 

"""

import random
import time

from board import (
    YELLOW,
    RED,
    create_board,
    get_valid_moves,
    make_move,
    check_winner,
    is_draw,
)

from alpha_beta import get_best_move as alpha_beta_move
from mcts import get_best_move as mcts_move


TIME_LIMIT = 30 * 60


def choose_move(ai_type, setting, board, player, deadline):
    """Get a move from the selected AI algorithm."""

    if ai_type == "AB":
        answer = alpha_beta_move(
            board, setting, player, deadline=deadline
        )

    elif ai_type == "MCTS":
        answer = mcts_move(
            board, setting, player, deadline=deadline
        )

    else:
        raise ValueError("AI type must be 'AB' or 'MCTS'.")

    if isinstance(answer, tuple):
        column = answer[0]
    else:
        column = answer

    return column


def play_game(yellow_ai, red_ai, show=False,
              random_state=None, time_limit=TIME_LIMIT):
    """
    Play one AI-vs-AI game.

    yellow_ai and red_ai are tuples:
        ("AB", depth) or ("MCTS", number_of_simulations)

    Returns game results and timing statistics.
    """

    random.seed(random_state)

    board = create_board()

    move_times = {
        YELLOW: [],
        RED: [],
    }

    moves_played = 0

    start_time = time.perf_counter()
    deadline = start_time + time_limit

    result = None

    if show:
        print("Starting game:")
        print_board_simple(board)

    while True:

        if time.perf_counter() >= deadline:
            result = "Timeout"
            break

        valid_moves = get_valid_moves(board)

        if not valid_moves:
            result = "Draw"
            break

        if moves_played % 2 == 0:
            player = YELLOW
        else:
            player = RED

        if player == YELLOW:
            current_ai = yellow_ai
        else:
            current_ai = red_ai

        ai_type = current_ai[0]
        setting = current_ai[1]

        move_start = time.perf_counter()

        try:
            column = choose_move(
                ai_type,
                setting,
                board,
                player,
                deadline
            )

        except TimeoutError:
            result = "Timeout"
            break

        move_time = time.perf_counter() - move_start

        if time.perf_counter() >= deadline:
            result = "Timeout"
            break

        move_times[player].append(move_time)

        if column not in valid_moves:
            raise ValueError("AI returned an invalid move")

        make_move(board, column, player)

        moves_played += 1

        if show:

            if player == YELLOW:
                player_name = "Yellow"
            else:
                player_name = "Red"

            print(
                f"{player_name} ({ai_type}, setting={setting}) "
                f"chose column {column} in {move_time:.4f} seconds."
            )

            print_board_simple(board)

        if check_winner(board, player):

            if player == YELLOW:
                result = "Yellow"
            else:
                result = "Red"

            break

        if is_draw(board):
            result = "Draw"
            break

    total_time = time.perf_counter() - start_time

    if len(move_times[YELLOW]) > 0:
        avg_time_yellow = (
            sum(move_times[YELLOW]) / len(move_times[YELLOW])
        )
        max_time_yellow = max(move_times[YELLOW])
    else:
        avg_time_yellow = 0.0
        max_time_yellow = 0.0

    if len(move_times[RED]) > 0:
        avg_time_red = (
            sum(move_times[RED]) / len(move_times[RED])
        )
        max_time_red = max(move_times[RED])
    else:
        avg_time_red = 0.0
        max_time_red = 0.0

    return {
        "yellow": f"{yellow_ai[0]}-{yellow_ai[1]}",
        "red": f"{red_ai[0]}-{red_ai[1]}",
        "result": result,
        "moves": moves_played,
        "total_time": total_time,
        "avg_time_yellow": avg_time_yellow,
        "avg_time_red": avg_time_red,
        "max_time_yellow": max_time_yellow,
        "max_time_red": max_time_red,
    }


def print_board_simple(board):
    """Print the board in the terminal."""

    for row in board:

        symbols = []

        for cell in row:

            if cell == YELLOW:
                symbols.append("Y")

            elif cell == RED:
                symbols.append("R")

            else:
                symbols.append("0")

        print(" ".join(symbols))

    print("0 1 2 3 4 5 6")
    print()