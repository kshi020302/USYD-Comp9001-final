import unittest

import mood_maze


class TestMoodMaze(unittest.TestCase):
    def test_can_reach_exit_true(self):
        maze = [
            ["#", "#", "#", "#", "#"],
            ["#", "S", ".", "E", "#"],
            ["#", "#", "#", "#", "#"],
        ]

        self.assertTrue(mood_maze.can_reach_exit(maze, 1, 1))

    def test_can_reach_exit_false(self):
        maze = [
            ["#", "#", "#", "#", "#"],
            ["#", "S", "#", "E", "#"],
            ["#", "#", "#", "#", "#"],
        ]

        self.assertFalse(mood_maze.can_reach_exit(maze, 1, 1))

    def test_get_new_position(self):
        self.assertEqual(mood_maze.get_new_position((2, 2), "w"), (1, 2))
        self.assertEqual(mood_maze.get_new_position((2, 2), "a"), (2, 1))
        self.assertEqual(mood_maze.get_new_position((2, 2), "s"), (3, 2))
        self.assertEqual(mood_maze.get_new_position((2, 2), "d"), (2, 3))

    def test_is_valid_move(self):
        maze = [
            ["#", "#", "#"],
            ["#", ".", "#"],
            ["#", "#", "#"],
        ]

        self.assertTrue(mood_maze.is_valid_move(maze, (1, 1)))
        self.assertFalse(mood_maze.is_valid_move(maze, (0, 1)))
        self.assertFalse(mood_maze.is_valid_move(maze, (-1, 1)))

    def test_apply_tile_effect_calm(self):
        maze = [
            ["#", "#", "#"],
            ["#", "C", "#"],
            ["#", "#", "#"],
        ]

        score, energy, message = mood_maze.apply_tile_effect(maze, (1, 1), 0, 10)

        self.assertEqual(score, 10)
        self.assertEqual(energy, 13)
        self.assertEqual(maze[1][1], ".")
        self.assertIn("calming", message)

    def test_apply_tile_effect_trap(self):
        maze = [
            ["#", "#", "#"],
            ["#", "T", "#"],
            ["#", "#", "#"],
        ]

        score, energy, message = mood_maze.apply_tile_effect(maze, (1, 1), 0, 10)

        self.assertEqual(score, -5)
        self.assertEqual(energy, 5)
        self.assertEqual(maze[1][1], ".")
        self.assertIn("stress", message)


if __name__ == "__main__":
    unittest.main()
