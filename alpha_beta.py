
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

import time # need it to ensure that the maximum time allowed per game is 30 minutes. 
from copy import deepcopy# Import deepcopy to create independent copies of the game board.

from board import  (# Import board settings, player values, and game functions
    ROWS, COLS, EMPTY, YELLOW, RED,
    get_valid_moves, make_move,
    check_winner, is_draw
)


# Search depth 
SEARCH_DEPTHS = [2, 6, 10]# Test the alpha-beta algorithm using different search depths: k = 2, 6, and 10.  


# Heuristic evaluation weights
YELLOW_SCORE_4 = 100 # assign a score of 100 for Yellow when it has four tpokens
YELLOW_SCORE_3 = 10# assign a score of 10 for Yellow when it has three tokens and one empty cell
YELLOW_SCORE_2 = 4# assign a score of 4 for Yellow when it has two tokens and two empty cells

RED_SCORE_4 = 100 # assign a score of 100 for Red when it has four tokens
RED_SCORE_3 = 10# assign a score of 10 for Red when it has three tokens and one empty cell
RED_SCORE_2 = 4# assign a score of 4 for Red when it has two tokens and two empty cells


# Winning scores
WIN_SCORE = 100000 #need it because we will add this value to the score when Yellow wins and subtract it when Red wins. 
# This ensures that winning moves are prioritized over other moves.

# evaluate_window() purpose:
# 1)helper function that we will use it later in evaluate_board() function 
# 2) takes four consecutive cells and calculates their score.
def evaluate_window(window):
    """Evaluate a group of four cells."""
    score = 0
    # Count the number of Yellow, Red, and empty cells.
    yellow_count = 0
    red_count = 0
    empty_count = 0

    for cell in window:
        if cell == YELLOW:
            yellow_count += 1
        elif cell == RED:
            red_count += 1
        elif cell == EMPTY:
            empty_count += 1

 # Increase the score for Yellow when Yellow builds connections.
    if yellow_count == 4:
        score += YELLOW_SCORE_4
    elif yellow_count == 3 and empty_count == 1:
        score += YELLOW_SCORE_3
    elif yellow_count == 2 and empty_count == 2:
        score += YELLOW_SCORE_2

    # Decrease the score for Red when Red builds connections.
    if red_count == 4:
        score -= RED_SCORE_4
    elif red_count == 3 and empty_count == 1:
        score -= RED_SCORE_3
    elif red_count == 2 and empty_count == 2:
        score -= RED_SCORE_2

    return score


# evaluate_board() purpose:
#1) helper function that we will use it later in minimax() function
# 2)checks the entire board by dividing it into groups of four cells:
#    horizontal, vertical, and diagonal groups. It sends each group to evaluate_window().
# 3)then adds all the scores and returns the final board evaluation.

def evaluate_board(board):
    """Evaluate the entire board from Yellow's perspective."""#this function helps the agent to evaluate the current state of the board

    score = 0

    # 1)the agent prefer the center column because it provides more opportunities for connections.
    center_column = []
    for row in range(ROWS):
        center_column.append(board[row][COLS // 2])

    score += center_column.count(YELLOW) * 3# each yellow token in the center column add 3 points to the score
    
    score -= center_column.count(RED) * 3# each red token in the center column subtract 3 points from the score

    # Horizontal windows 
    #2) the agent evaluates all possible horizontal connections of four cells on the board.
    for row in range(ROWS):
        for col in range(COLS - 3):
            window = board[row][col:col + 4]
            score += evaluate_window(window) # will determine whether the window is favorable for Yellow or Red and adjust the score accordingly.

    
    # Vertical windows
    # 3) the agent evaluates all possible vertical connections of four cells on the board.
    for row in range(ROWS - 3):
        for col in range(COLS):
            window = []
            for i in range(4):
                window.append(board[row + i][col])

            score += evaluate_window(window)

    # Diagonal windows (top-left to bottom-right)
    # 4) the agent evaluates all possible diagonal top-left to bottom-right connections of four cells on the board.
    for row in range(ROWS - 3):
        for col in range(COLS - 3):
            window = []
            for i in range(4):
                window.append(board[row + i][col + i])

            score += evaluate_window(window)

    # Diagonal windows (bottom-left to top-right)
    # 5) the agent evaluates all possible bottom-left to top-right diagonal connections of four cells on the board.
    for row in range(3, ROWS):
        for col in range(COLS - 3):
            window = []
            for i in range(4):
                window.append(board[row - i][col + i])

            score += evaluate_window(window)

    return score


# how the minimax algorithm works:
# 1) When the search reaches depth 0, the algorithm stops searching this branch
#    and calls evaluate_board() to calculate a score for the current board.

# 2) The score is then returned to the previous level in the search tree.
#    The algorithm continues returning scores from the deeper levels
#    to the higher levels until it reaches the root.

# 3) If it is Red's turn (MIN player):
#    MIN compares the scores returned from all its child nodes.
#    It chooses the lowest score because Red tries to get the lowest
#    possible score for Yellow.
#    The condition (new_score < best_score) checks if the new score
#    is lower than the best score found so far.
#    If it is lower, best_score and best_column are updated.

# 4) If it is Yellow's turn (MAX player):
#    MAX compares the scores returned from all its child nodes.
#    It chooses the highest score because Yellow tries to get
#    the highest possible score.
#    The condition (new_score > best_score) checks if the new score
#    is higher than the best score found so far.
#    If it is higher, best_score and best_column are updated.

# 5) This process continues until the algorithm reaches the root node.
#    The root returns the best score and the column that gives Yellow
#    the best possible move, assuming Red also plays optimally.

# 6) This process is performed on the current state and is repeated
#    for every new state created after each move.

def minimax(board, depth, alpha, beta, maximizing_player,
            deadline=None):
    """Minimax algorithm with Alpha-Beta pruning."""

    #Stop searching if the game time limit is reached.
    if deadline is not None and time.perf_counter() >= deadline:
        raise TimeoutError("Game time limit exceeded.")

    #Check terminal states
    if check_winner(board, YELLOW): #check winner()function it is function from (board.py) file
        return None, WIN_SCORE + depth # if Yellow wins, return a high score plus the depth to prioritize faster wins.

    if check_winner(board, RED):
        return None, -WIN_SCORE - depth# if Red wins, return a low score minus the depth to prioritize slower losses.

    if is_draw(board):#is_draw() function it is function from (board.py) file
        return None, 0 # if the game is a draw, return a score of 0.

    #Stop searching when the depth limit is reached and evaluate the board
    if depth == 0:
        return None, evaluate_board(board)

    
    valid_moves = get_valid_moves(board)

    # Try moves near the center first
    valid_moves = sorted(
        valid_moves,
        key=lambda col: abs(col - COLS // 2)
    )

    if maximizing_player:# If it is Yellow's turn (MAX player), the algorithm tries to maximize the score.

        best_score = float("-inf") #alpha get -infinity because we want to find the maximum score for Yellow
        
        best_column = valid_moves[0]

        for col in valid_moves:

            board_copy = deepcopy(board)# take a copy of the current board state to simulate the move without affecting the original board.

            make_move(board_copy, col, YELLOW)# make_move() function it is function from (board.py) file
        

            new_score = minimax(# call minimax() to evaluate the new board state after Yellow's move, and move to the next depth level, switching to Red's turn (MIN player).
                board_copy,
                depth - 1,
                alpha,
                beta,
                False,
                deadline
            )[1]

            if new_score > best_score:# If the new score is greater than the best score found so far, update best_score and best_column.
                best_score = new_score
                best_column = col

            alpha = max(alpha, best_score)#update alpha if the best_score is greater than the current alpha value. This ensures that alpha always holds the maximum score found so far for Yellow.

            # Alpha-Beta pruning
            if alpha >= beta:
                break

        return best_column, best_score# return the column that gives Yellow the best possible move and the corresponding score.

    else: # apply this part if it is Red's turn (MIN player)
         # start from the highest possible value, which is positive infinity. The goal is to find the minimum score for Yellow.
        best_score = float("inf")#beta get +infinity because we want to find the minimum score for Red.
        
        best_column = valid_moves[0]

        for col in valid_moves:

            board_copy = deepcopy(board)

            make_move(board_copy, col, RED)# apply the move for Red on the copied board.

            new_score = minimax(# call minimax() to evaluate the new board state after Red's move, and move to the next depth level, switching to Yellow's turn (MAX player).
                board_copy,
                depth - 1,
                alpha,
                beta,
                True,
                deadline
            )[1]

           
            if new_score < best_score: # If the new score is less than the best score found so far, update best_score and best_column.
                best_score = new_score
                best_column = col

            beta = min(beta, best_score)#update beta if the best_score is less than the current beta value. This ensures that beta always holds the minimum score found so far for Red.

            # Alpha-Beta pruning
            if alpha >= beta:
                break

        return best_column, best_score# return the column that gives Red the best possible move and the corresponding score.
    

# The actual search through the game tree is performed by minimax().
# but the get_best_move() function prepares and starts the search process.
def get_best_move(board, depth, player, deadline=None):
    """Get the best move for the selected player."""
    # 1. Validation: Checks that the player is either Yellow or Red
    #    and that the search depth is at least 1.
    if player not in (YELLOW, RED):
        raise ValueError("Invalid player.")
    
    if depth < 1:
        raise ValueError("Search depth must be at least 1.")
    
# 2. Initialization: Determines whether the current player is MAX or MIN.
    if player == YELLOW:
        maximizing_player = True
    else:
        maximizing_player = False


# 3. Start the search: Calls minimax() and passes the current board,
#    search depth, initial Alpha and Beta values, player type, and deadline.
# The initial Alpha value is negative infinity (-inf), and the initial
# Beta value is positive infinity (+inf).
# These values are used to start the comparison process:
# MAX starts with the lowest possible value to find a higher score,
# while MIN starts with the highest possible value to find a lower score.
    column, score = minimax(
        board,
        depth,
        float("-inf"),
        float("inf"),
        maximizing_player,
        deadline
    )
# 4. Return the result: Receives the best column and its score from
#    minimax() and returns them.
    return column, score