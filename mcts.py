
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
import math
import time
from copy import deepcopy

from board import (
    ROWS, COLS, EMPTY, YELLOW, RED,
    get_valid_moves, make_move,
    check_winner, is_draw
)

MCTS_SIMULATIONS = [100, 1000, 2000] 

EXPLORATION_CONSTANT = math.sqrt(2) 


class MCTSNode:
    """Node representing a game state in the search tree."""

    def __init__(
        self,
        board,
        player_to_move,
        parent=None,
        move=None,
        player_just_moved=None
    ):

        self.board = board # current game state
        self.player_to_move = player_to_move # the player whose turn is to move

        self.parent = parent # the parent node in the search tree
        self.move = move # the move that led to this node
        self.player_just_moved = player_just_moved # the player who made the last move leading to current node

        self.children = [] # list of child nodes (generated during tree expansion) representing possible future game states
        self.visits = 0 # number of times this node has been visited during simulations
        self.wins = 0.0 # accumulated reward for the player who just moved

        self.untried_moves = get_valid_moves(board) # legal moves that have not yet been explored from this node


def check_deadline(deadline):
    """Stop the search if the time limit has been reached."""

    if deadline is not None and time.perf_counter() >= deadline:
        raise TimeoutError("Game time limit exceeded.")


def is_terminal(board):
    """Check whether the game has ended."""

    return (
        check_winner(board, YELLOW)
        or check_winner(board, RED)
        or is_draw(board)
    )


def get_opponent(player):
    """Return the opponent of the current player."""

    if player == YELLOW:
        return RED

    return YELLOW


def select_child(node):
    """Select the best child using the UCT formula."""

    best_child = None
    best_value = float("-inf")

    for child in node.children: # calculate UCT value for each child node

        exploitation = child.wins / child.visits # average reward of the child node

        exploration = ( EXPLORATION_CONSTANT * math.sqrt(math.log(node.visits) / child.visits) 
                       # encourage exploration of less-visited child nodes
        )

        uct_value = exploitation + exploration 
        # combine exploitation and exploration to get the UCT value

        if uct_value > best_value: # keep track of the child with the highest UCT value
            best_value = uct_value
            best_child = child

    return best_child # return the child node with the highest UCT value


def expand_node(node):
    """Expand the search tree by adding one new child."""

    move = random.choice(node.untried_moves) # randomly select one move from the untried moves

    node.untried_moves.remove(move) # remove the selected move from the list of untried moves

    new_board = deepcopy(node.board) # create a copy of the current board state to apply the move

    make_move(new_board, move, node.player_to_move) # apply the selected move to the copied board 

    next_player = get_opponent(node.player_to_move) # switch to the opponent player for the next turn

    child = MCTSNode(  # create a new child node representing the new game state after the selected move
        board=new_board, # the new board state after applying the move
        player_to_move=next_player, # the player whose turn is next
        parent=node, # link the new child node to its parent node
        move=move, # the move that led to this game state
        player_just_moved=node.player_to_move # the player who made the last move
    )
    node.children.append(child) # add the new created child node to the list of parent's children

    return child # return the newly created child node for the next phase in MCTS


def simulate_random_game(board, current_player, deadline=None):
    """Simulate a random game until a terminal state."""

    simulation_board = deepcopy(board) # create a copy of the current board state to simulate the game without affecting the original board

    while not is_terminal(simulation_board): # continue simulating until the game reaches a terminal state (win, loss, or draw)

        check_deadline(deadline) # check if the time limit has been reached during the simulation

        valid_moves = get_valid_moves(simulation_board) #  get all legal moves available in the current board

        if not valid_moves: # if no legal moves are available the simulation stops
            break

        move = random.choice(valid_moves) # randomly select one move from the list of valid moves to simulate a random game

        make_move( # apply the selected move to the simulation board for the current player
            simulation_board,
            move,
            current_player
        ) 

        current_player = get_opponent(current_player) # switch to the opponent player for the next turn in the simulation

    check_deadline(deadline)

    if check_winner(simulation_board, YELLOW): # check whether the Yellow player won
        return YELLOW

    if check_winner(simulation_board, RED): # check whether the Red player won
        return RED

    return None # return None if the game ends in a draw


def backpropagate(node, winner):
    """Update visits and rewards from the result of simulation."""

    while node is not None: # move backwards through the tree from the simulated node to the root and update each node along the path

        node.visits += 1 # increment the visit count for the current node

        if winner is None: # if the game ended in a draw, add 0.5 reward for the current node
            node.wins += 0.5

        elif winner == node.player_just_moved: # if the player who made the last move is the winner
            node.wins += 1.0 # add 1.0 reward for the current node

        node = node.parent # move to the parent node to continue backpropagation


def mcts(board, simulations, player, deadline=None):
    """Run Monte Carlo Tree Search and return the best move."""

    check_deadline(deadline)

    if player not in (YELLOW, RED): # check if the player is valid
        raise ValueError("Invalid player.")

    if simulations < 1:
        raise ValueError("Simulations must be at least 1.") 

    valid_moves = get_valid_moves(board)

    if not valid_moves or is_terminal(board):
        return None, 0.0

    root = MCTSNode(
        board=deepcopy(board),
        player_to_move=player
    )

    for _ in range(simulations):

        check_deadline(deadline)

        node = root

       
        while ( 
            not is_terminal(node.board) # continue selecting while the current node is not terminal node
            and not node.untried_moves # continue if all legal moves is explored 
            and node.children # continue if the node has children to select from
        ):
            check_deadline(deadline) # check if the time limit has been reached 
            node = select_child(node) # select the child node with the highest UCT value

       
        if not is_terminal(node.board) and node.untried_moves:  
            check_deadline(deadline) 
            node = expand_node(node) 

       
        winner = simulate_random_game(
            node.board,
            node.player_to_move,
            deadline
        )

       
        backpropagate(node, winner)

    check_deadline(deadline)

    
    best_child = max( 
        root.children,  
        key=lambda child: child.visits  
    ) # select the child node with the highest visit count as the best move

    win_rate = best_child.wins / best_child.visits # calculate the win rate for the best child node by dividing its total wins by its total visits

    return best_child.move, win_rate


def get_best_move(board, simulations, player, deadline=None): 
    """Get the best move using MCTS."""

    return mcts(board, simulations, player, deadline) # it call the mcts function to get the best move and its win rate