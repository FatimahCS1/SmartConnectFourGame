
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

ROWS = 6
COLS = 7

EMPTY = 0
YELLOW = 1
RED = 2


def create_board():
    """Create an empty Connect Four board."""
    board = []

    for row in range(ROWS):
        board.append([EMPTY] * COLS)

    return board


def print_board(board):
    """Display the board in the terminal."""
    print()

    for row in board:
        for cell in row:
            if cell == EMPTY:
                print("0", end="  ")
            elif cell == YELLOW:
                print("Y", end="  ")
            elif cell == RED:
                print("R", end="  ")

        print()

    print("0  1  2  3  4  5  6")
    print()


def get_valid_moves(board): 
    # This function checks which columns are not full,
    # so we can know which moves are available
    # It also helps to check if the board is full and the game ends in a draw
    """Return all columns that are not full."""
    valid_moves = []

    for col in range(COLS):
        if board[0][col] == EMPTY:
            valid_moves.append(col)

    return valid_moves


def make_move(board, col, player):# this function is used to drop a player's token into the selected column
    """Drop a player's token into the selected column"""
    if col not in range(COLS):#check if the column is valid (between 0 and 6) if not return False
        return False

    if player not in (YELLOW, RED):#if the player is not (YELLOW or RED)then return False
        return False

    for row in range(ROWS - 1, -1, -1): 
     # here we are trying to find the first empty row in the selected column, starting from the bottom of the board and moving up.
     
     if board[row][col] == EMPTY:#to check whether the current cell is empty or not 
            board[row][col] = player #if it is empty then we can place the player's token in that cell
            return True

    return False


def check_winner(board, player):
    """Check if a player has four connected tokens."""

    # Check horizontal win
    for row in range(ROWS):
        for col in range(COLS - 3): 
            if all(board[row][col + i] == player for i in range(4)): 
                # Check if the 4 positions contain tokens of the same player
                return True

    # Check vertical win
    for row in range(ROWS - 3):
        for col in range(COLS):
            if all(board[row + i][col] == player for i in range(4)):
                # Check if the 4 positions contain tokens of the same player
                return True

    # Check diagonal win (top-left to bottom-right)
    for row in range(ROWS - 3): # Start from row 0 to row 2
        # We cannot start from rows 3, 4, or 5 because we need 3 more rows below the starting row
        for col in range(COLS - 3):
            if all(board[row + i][col + i] == player for i in range(4)):
                # Check if the 4 positions contain tokens of the same player
                # We can start from rows 0, 1, and 2 and from each row, we check the next 3 columns to the right and the next 3 rows below
                return True

    # Check diagonal win (bottom-left to top-right)
    for row in range(3, ROWS): # Start from row 3 to row 5
        # We cannot start from rows 0, 1, or 2 because we need 3 more rows above the starting row
        for col in range(COLS - 3):
            if all(board[row - i][col + i] == player for i in range(4)):
                # We can start from rows 3, 4, and 5 and from each row, we check the next 3 columns to the right and the next 3 rows above
                return True

    return False

def is_draw(board):
    """Check if the board is full and there is no winner."""

    if len(get_valid_moves(board)) > 0:
        # invoke the get_valid_moves function to check if there are any available moves. If there are, the game is not a draw, so return False.
        return False

    if check_winner(board, YELLOW):# check if the yellow player has won the game, if yes then return False
        return False

    if check_winner(board, RED):# check if the red player has won the game, if yes then return False
        return False

    return True