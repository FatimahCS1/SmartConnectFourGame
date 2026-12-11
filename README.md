🎮 Smart Connect Four Game

An intelligent implementation of the classic Connect Four game, featuring AI-powered opponents using Minimax with Alpha-Beta Pruning and Monte Carlo Tree Search (MCTS).

This project explores different Artificial Intelligence search strategies to make strategic decisions in a two-player game environment.

✨ Features

- Interactive GUI: A graphical interface built with Pygame.
- AI Opponents: Play against intelligent AI agents.
- Minimax with Alpha-Beta Pruning: Uses adversarial search to evaluate possible moves while reducing unnecessary computations.
- Monte Carlo Tree Search (MCTS): Uses simulations to evaluate possible moves and select promising actions.
- Multiple Game Modes: Supports different ways to play and test AI strategies.
- Resizable Window: Adjust the game window to fit your screen.

🧠 AI Algorithms

1. Minimax with Alpha-Beta Pruning

An adversarial search algorithm that evaluates possible game states and selects strategic moves. Alpha-Beta Pruning improves efficiency by skipping branches that cannot affect the final decision.

2. Monte Carlo Tree Search (MCTS)

A simulation-based search algorithm that explores possible game outcomes through repeated simulations to identify promising moves.

🛠️ Technologies Used

- Python – Core programming language.
- Pygame – Graphical User Interface (GUI) and game rendering.
- Minimax with Alpha-Beta Pruning – Adversarial search algorithm.
- Monte Carlo Tree Search (MCTS) – Simulation-based search algorithm.

 
📁 Project Structure

SmartConnectFourGame/
│ 
├── alpha_beta.py 
├── board.py 
├── experiments.py 
├── gameLogic.py 
├── gui.py 
├── main.py 
├── match_runner.py 
├── mcts.py 
├── .gitignore 
└── README.md 


🚀 Getting Started

Prerequisites

- Python 3.x
- Pygame

Installation

1. Clone the repository:
   
   git clone https://github.com/FatimahCS1/SmartConnectFourGame.git

2. Navigate to the project directory:
   
   cd SmartConnectFourGame

3. Install Pygame:
   
   pip install pygame

4. Run the game:
   
   python main.py

🎯 Project Goals

- Explore Artificial Intelligence techniques in game-playing environments.
- Understand adversarial search and simulation-based decision-making.
- Implement and experiment with different AI search strategies.
- Compare Minimax with Alpha-Beta Pruning and MCTS.

👩‍💻 Author

Fatimah Abdullah Alhabshi (Team Leader)  

Sedra Amro Alyaseen  

Majd Idris 


"GitHub Profile" (https://github.com/FatimahCS1)

---

A university project developed at Al-Imam Muhammad Ibn Saud Islamic University as part of exploring Artificial Intelligence and game search algorithms.


Game Interfaces

Game Modes
![Game Modes](z-Modes.png)

AI Selection
![AI Selection](z-AI.png)

Game Board
![Game Board](z-Board.png)
