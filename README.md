<div align="center">

# 🎮 Smart Connect Four

### An Intelligent Game Agent Using Minimax with Alpha-Beta Pruning and Monte Carlo Tree Search

An AI-powered implementation of the classic Connect Four game, featuring intelligent opponents and multiple search strategies.

</div>

---

## 📌 Overview

This project explores different Artificial Intelligence search strategies in a two-player game environment. It implements two AI algorithms to make strategic decisions:

- **Minimax with Alpha-Beta Pruning**
- **Monte Carlo Tree Search (MCTS)**

The project combines algorithm implementation, experimentation, and an interactive graphical interface to demonstrate how different AI strategies approach game-playing decisions.

---

## ✨ Features

| Feature | Description |
|---|---|
| **Interactive GUI** | A graphical interface built with Pygame. |
| **AI Opponents** | Play against intelligent AI agents. |
| **Minimax with Alpha-Beta Pruning** | Evaluates possible moves while reducing unnecessary computations. |
| **Monte Carlo Tree Search** | Uses simulations to evaluate possible moves and select promising actions. |
| **Multiple Game Modes** | Supports different ways to play and test AI strategies. |
| **Resizable Window** | Adjust the game window to fit your screen. |

---

## 🧠 AI Algorithms

### 1. Minimax with Alpha-Beta Pruning

An adversarial search algorithm that evaluates possible game states and selects strategic moves. Alpha-Beta Pruning improves efficiency by skipping branches that cannot affect the final decision.

### 2. Monte Carlo Tree Search (MCTS)

A simulation-based search algorithm that explores possible game outcomes through repeated simulations to identify promising moves.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| **Python** | Core programming language. |
| **Pygame** | Graphical User Interface (GUI) and game rendering. |
| **Minimax with Alpha-Beta Pruning** | Adversarial search algorithm. |
| **Monte Carlo Tree Search (MCTS)** | Simulation-based search algorithm. |

---

## 📁 Project Structure

```text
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
```

---

## 🚀 Getting Started

### Prerequisites

Make sure you have the following installed:

- Python 3.x
- Pygame

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/FatimahCS1/SmartConnectFourGame.git
```

**2. Navigate to the project directory**

```bash
cd SmartConnectFourGame
```

**3. Install Pygame**

```bash
pip install pygame
```

**4. Run the game**

```bash
py gui.py
```

---

## 🎯 Project Goals

- Explore Artificial Intelligence techniques in game-playing environments.
- Understand adversarial search and simulation-based decision-making.
- Implement and experiment with different AI search strategies.
- Compare Minimax with Alpha-Beta Pruning and MCTS.

---

## 👩‍💻 Authors

- **Fatimah Abdullah Alhabshi** — Team Leader
- **Sedra Amro Alyaseen**
- **Majd Idris**

---

<div align="center">

**GitHub Profile**

[Fatimah Abdullah Alhabshi](https://github.com/FatimahCS1)

---

*A university project developed at Al-Imam Muhammad Ibn Saud Islamic University as part of exploring Artificial Intelligence and game search algorithms.*

</div>

Game Interfaces

Game Modes
![Game Modes](z-Modes.png)

AI Selection
![AI Selection](z-AI.png)

Game Board
![Game Board](z-Board.png)
