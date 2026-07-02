# Task 2 — Tic-Tac-Toe with AI (Minimax)

A console-based Tic-Tac-Toe game where you play as **X** against an unbeatable AI opponent powered by the **Minimax** algorithm.

## Overview

The AI uses the Minimax algorithm to evaluate every possible game state and always chooses the optimal move. As the **O** player, the AI will never lose — it will either win or force a draw.

## Features

- Interactive 3×3 board displayed in the terminal
- Human player plays as **X**, AI plays as **O**
- Input validation for occupied and out-of-range positions
- Win, loss, and draw detection
- Unbeatable AI using recursive Minimax search

## Requirements

- Python 3.6 or higher
- No external dependencies

## How to Run

```bash
python tic-tac-toe.py
```

## How to Play

1. The board shows positions **1–9** left to right, top to bottom:

```
 | | 
-+-+-
 | | 
-+-+-
 | | 
-+-+-
```

2. Enter a number from **1** to **9** when prompted.
3. The AI responds immediately after your move.
4. The game ends when either player wins or the board is full (draw).

## Algorithm

The **Minimax** algorithm works by:

1. Simulating all possible moves recursively.
2. Scoring terminal states: **+1** (AI wins), **-1** (player wins), **0** (draw).
3. Choosing the move that maximizes the AI's score while assuming the player also plays optimally.

## Project Structure

```
Task 2 - Tic-Tac-Toe-AI/
├── tic-tac-toe.py    # Game logic and Minimax AI
└── README.md
```
