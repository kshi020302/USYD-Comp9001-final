"""
Mood Maze: Escape the Stress Loop

A small terminal-based Python game for COMP9001.

Advanced concepts demonstrated:
- File input/output: saves game results to scores.csv
- Recursion: checks that a generated maze has a valid path
- Multi-dimensional lists: stores the maze as a 2D grid
- Testing: key functions can be tested in test_mood_maze.py
"""

import csv
import os
import random
from datetime import datetime


WALL = "#"
EMPTY = "."
START = "S"
EXIT = "E"
CALM = "C"
TRAP = "T"
PLAYER = "P"

SCORES_FILE = "scores.csv"


def create_empty_maze(rows, cols):
    """Create a maze with walls around the outside and empty space inside."""
    maze = []

    for row in range(rows):
        maze_row = []
        for col in range(cols):
            if row == 0 or row == rows - 1 or col == 0 or col == cols - 1:
                maze_row.append(WALL)
            else:
                maze_row.append(EMPTY)
        maze.append(maze_row)

    return maze


def place_random_walls(maze, wall_chance):
    """Randomly place walls inside the maze."""
    for row in range(1, len(maze) - 1):
        for col in range(1, len(maze[0]) - 1):
            if random.random() < wall_chance:
                maze[row][col] = WALL


def place_items(maze, item, amount):
    """Place calm items or traps in random empty positions."""
    placed = 0

    while placed < amount:
        row = random.randint(1, len(maze) - 2)
        col = random.randint(1, len(maze[0]) - 2)

        if maze[row][col] == EMPTY:
            maze[row][col] = item
            placed += 1


def find_symbol(maze, symbol):
    """Find the row and column of a symbol in the maze."""
    for row in range(len(maze)):
        for col in range(len(maze[row])):
            if maze[row][col] == symbol:
                return row, col

    return None


def can_reach_exit(maze, row, col, visited=None):
    """
    Recursively check whether the exit can be reached from a position.

    This is a depth-first search. It explores up, down, left, and right.
    """
    if visited is None:
        visited = set()

    if row < 0 or row >= len(maze) or col < 0 or col >= len(maze[0]):
        return False

    if maze[row][col] == WALL or (row, col) in visited:
        return False

    if maze[row][col] == EXIT:
        return True

    visited.add((row, col))

    return (
        can_reach_exit(maze, row - 1, col, visited)
        or can_reach_exit(maze, row + 1, col, visited)
        or can_reach_exit(maze, row, col - 1, visited)
        or can_reach_exit(maze, row, col + 1, visited)
    )


def generate_maze(rows=8, cols=10):
    """Generate a random maze and only accept it if it is solvable."""
    while True:
        maze = create_empty_maze(rows, cols)
        place_random_walls(maze, wall_chance=0.23)

        start_position = (1, 1)
        exit_position = (rows - 2, cols - 2)

        maze[start_position[0]][start_position[1]] = START
        maze[exit_position[0]][exit_position[1]] = EXIT

        start_row, start_col = start_position
        if can_reach_exit(maze, start_row, start_col):
            place_items(maze, CALM, amount=3)
            place_items(maze, TRAP, amount=3)
            return maze


def display_maze(maze, player_position):
    """Print the maze, showing the player's current location."""
    player_row, player_col = player_position

    print()
    for row in range(len(maze)):
        display_row = ""
        for col in range(len(maze[row])):
            if row == player_row and col == player_col:
                display_row += PLAYER + " "
            else:
                display_row += maze[row][col] + " "
        print(display_row)
    print()


def get_new_position(position, command):
    """Return a new position based on the player's command."""
    row, col = position
    command = command.lower()

    if command == "w":
        return row - 1, col
    if command == "s":
        return row + 1, col
    if command == "a":
        return row, col - 1
    if command == "d":
        return row, col + 1

    return row, col


def is_valid_move(maze, position):
    """Check if a position is inside the maze and not a wall."""
    row, col = position

    if row < 0 or row >= len(maze) or col < 0 or col >= len(maze[0]):
        return False

    return maze[row][col] != WALL


def apply_tile_effect(maze, position, score, energy):
    """Apply the effect of the tile the player has moved onto."""
    row, col = position
    tile = maze[row][col]
    message = ""

    if tile == CALM:
        score += 10
        energy += 3
        maze[row][col] = EMPTY
        message = "You found a calming item! +10 score and +3 energy."
    elif tile == TRAP:
        score -= 5
        energy -= 5
        maze[row][col] = EMPTY
        message = "You stepped into a stress trap. -5 score and -5 energy."

    return score, energy, message


def save_score(player_name, result, score, moves, energy):
    """Save one game result to a CSV file."""
    file_exists = os.path.exists(SCORES_FILE)

    with open(SCORES_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["date", "player", "result", "score", "moves", "energy"])

        writer.writerow(
            [
                datetime.now().strftime("%Y-%m-%d %H:%M"),
                player_name,
                result,
                score,
                moves,
                energy,
            ]
        )


def view_scores():
    """Display previous game results from the score file."""
    if not os.path.exists(SCORES_FILE):
        print("\nNo scores saved yet.")
        return

    print("\nPrevious Results")
    print("-" * 70)

    with open(SCORES_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            print("{:<17} {:<12} {:<8} {:<7} {:<7} {:<7}".format(*row))


def show_how_to_play():
    """Print the game instructions."""
    print(
        """
Mood Maze: How to Play

Goal:
Reach E before your energy reaches 0.

Symbols:
P = you
S = start
E = exit
# = wall
. = empty path
C = calming item, gives score and energy
T = stress trap, removes score and energy

Controls:
W = move up
A = move left
S = move down
D = move right
Q = quit current game
"""
    )


def play_game():
    """Run one full game."""
    player_name = input("Enter your name: ").strip()
    if player_name == "":
        player_name = "Player"

    maze = generate_maze()
    player_position = find_symbol(maze, START)
    score = 0
    energy = 30
    moves = 0
    result = "Lost"

    print("\nWelcome to Mood Maze!")
    print("Reach E before your energy runs out.")

    while energy > 0:
        display_maze(maze, player_position)
        print(f"Score: {score} | Energy: {energy} | Moves: {moves}")
        command = input("Move (W/A/S/D) or Q to quit: ").strip().lower()

        if command == "q":
            result = "Quit"
            break

        if command not in ["w", "a", "s", "d"]:
            print("Please enter W, A, S, D, or Q.")
            continue

        new_position = get_new_position(player_position, command)

        if not is_valid_move(maze, new_position):
            print("You cannot move through a wall.")
            continue

        player_position = new_position
        moves += 1
        energy -= 1

        row, col = player_position
        if maze[row][col] == EXIT:
            result = "Won"
            score += energy
            print("\nYou escaped the stress loop!")
            break

        score, energy, message = apply_tile_effect(maze, player_position, score, energy)
        if message:
            print(message)

    if energy <= 0:
        print("\nYou ran out of energy.")

    print(f"\nResult: {result}")
    print(f"Final score: {score}")
    print(f"Moves: {moves}")
    print(f"Energy left: {energy}")
    save_score(player_name, result, score, moves, energy)
    print("Your result has been saved.")


def main():
    """Show the main menu."""
    while True:
        print(
            """
==============================
Mood Maze: Escape the Stress Loop
==============================
1. Start game
2. View previous scores
3. How to play
4. Quit
"""
        )

        choice = input("Choose an option: ").strip()

        if choice == "1":
            play_game()
        elif choice == "2":
            view_scores()
        elif choice == "3":
            show_how_to_play()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
