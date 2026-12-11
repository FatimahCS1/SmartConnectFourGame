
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

from board import (
    create_board,
    print_board,
    get_valid_moves,
    make_move,
    check_winner,
    is_draw,
    YELLOW,
    RED
)

from alpha_beta import (
    get_best_move as alpha_beta_move,
    SEARCH_DEPTHS
)

from mcts import (
    get_best_move as mcts_move,
    MCTS_SIMULATIONS
)


def choose_algorithm():
    """Allow the user to choose an AI algorithm."""

    print("\nChoose AI Algorithm:")
    print("1. Minimax with Alpha-Beta Pruning")
    print("2. Monte Carlo Tree Search")

    while True:
        choice = input("Enter your choice (1 or 2): ").strip()

        if choice == "1":
            print("\nAvailable search depths:", SEARCH_DEPTHS)

            while True:
                try:
                    depth = int(input("Choose search depth (2, 6, 10): "))

                    if depth in SEARCH_DEPTHS:
                        return "alpha_beta", depth

                    print("Please choose 2, 6, or 10.")

                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "2":
            print("\nAvailable simulations:", MCTS_SIMULATIONS)

            while True:
                try:
                    simulations = int(
                        input("Choose simulations (100, 1000, 2000): ")
                    )

                    if simulations in MCTS_SIMULATIONS:
                        return "mcts", simulations

                    print("Please choose 100, 1000, or 2000.")

                except ValueError:
                    print("Please enter a valid number.")

        else:
            print("Invalid choice. Try again.")


def get_ai_move(board, player, algorithm):
    """Get the AI move using the selected algorithm."""

    algorithm_name, parameter = algorithm

    if algorithm_name == "alpha_beta":
        column, score = alpha_beta_move(
            board,
            parameter,
            player
        )

    elif algorithm_name == "mcts":
        column, score = mcts_move(
            board,
            parameter,
            player
        )

    else:
        raise ValueError("Unknown AI algorithm.")

    return column, score


def get_human_move(board):
    """Get a valid move from a human player."""

    valid_moves = get_valid_moves(board)

    print("Available columns:", valid_moves)

    while True:
        try:
            column = int(input("Choose a column (0-6): "))

            if column in valid_moves:
                return column

            print("Invalid move! Choose an available column.")

        except ValueError:
            print("Please enter a valid number.")


def display_player(player):
    """Display the current player's color."""

    if player == YELLOW:
        print("\nYellow player's turn.")
    else:
        print("\nRed player's turn.")


def play_game(game_mode, yellow_algorithm=None, red_algorithm=None,
              human_player=YELLOW):
    """Run a Connect Four game."""

    board = create_board()
    current_player = YELLOW

    print("\nStarting Connect Four!")
    print("Yellow = Y")
    print("Red = R")

    while True:

        print_board(board)
        display_player(current_player)

        if game_mode == "human_vs_ai" and current_player == human_player:

            column = get_human_move(board)

        elif game_mode == "human_vs_ai" or game_mode == "ai_vs_ai":

            if current_player == YELLOW:
                algorithm = yellow_algorithm
            else:
                algorithm = red_algorithm

            print("AI is thinking...")

            column, score = get_ai_move(
                board,
                current_player,
                algorithm
            )

            print("AI selected column:", column)
            print("Board score:", score)

        else:
            raise ValueError("Invalid game mode.")

        if not make_move(board, column, current_player):
            print("Invalid move! Please try again.")
            continue

        if check_winner(board, current_player):

            print_board(board)

            if current_player == YELLOW:
                print("Yellow player wins!")
            else:
                print("Red player wins!")

            break

        if is_draw(board):

            print_board(board)
            print("The game is a draw!")

            break

        if current_player == YELLOW:
            current_player = RED
        else:
            current_player = YELLOW


def main():
    """Main menu for the Connect Four game."""

    print("       CONNECT FOUR GAME   ")

    print("\nChoose Game Mode:")
    print("1. Human vs AI")
    print("2. AI vs AI")

    while True:
        mode = input("\nEnter your choice (1 or 2): ").strip()

        if mode in ("1", "2"):
            break

        print("Invalid choice. Please choose 1 or 2.")

    if mode == "1":

        print("\nChoose your color:")
        print("1. Yellow")
        print("2. Red")

        while True:
            color = input("Enter your choice (1 or 2): ").strip()

            if color == "1":
                human_player = YELLOW
                break

            elif color == "2":
                human_player = RED
                break

            print("Invalid choice.")

        print("\nChoose the AI algorithm:")
        algorithm = choose_algorithm()

        if human_player == YELLOW:
            ai_player = RED
        else:
            ai_player = YELLOW

        if ai_player == YELLOW:
            yellow_algorithm = algorithm
            red_algorithm = None
        else:
            yellow_algorithm = None
            red_algorithm = algorithm

        play_game(
            "human_vs_ai",
            yellow_algorithm,
            red_algorithm,
            human_player
        )

    elif mode == "2":

        print("\nChoose the Yellow AI algorithm:")
        yellow_algorithm = choose_algorithm()

        print("\nChoose the Red AI algorithm:")
        red_algorithm = choose_algorithm()

        play_game(
            "ai_vs_ai",
            yellow_algorithm,
            red_algorithm
        )


if __name__ == "__main__":
    main()