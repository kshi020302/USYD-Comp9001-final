# Mood Maze: Escape the Stress Loop

Mood Maze is a small terminal-based Python puzzle game created for COMP9001.

The player explores a randomly generated maze, collects calming items, avoids
stress traps, and tries to reach the exit before running out of energy.

## How to Run

```bash
python mood_maze.py
```

## How to Run Tests

```bash
python -m unittest test_mood_maze.py
```

## Advanced Concepts Used

- File input/output: game results are saved to `scores.csv`
- Recursion: the program checks if a generated maze has a valid path to the exit
- Multi-dimensional lists: the maze is represented as a 2D list
- Testing: `test_mood_maze.py` checks important game functions

## Controls

- `W`: move up
- `A`: move left
- `S`: move down
- `D`: move right
- `Q`: quit the current game
