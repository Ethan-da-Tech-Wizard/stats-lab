# ==============================================================================
# Program: test_craps.py
# Programmer: Ethan-da-Tech-Wizard
# Last Modified: November 21, 2026
# Purpose: Unit tests and state-machine verification for craps_simulation.py.
#          Validates Natural wins, Craps losses, Point phase hits, and Seven-Outs.
# ==============================================================================

import unittest
from craps_simulation import simulate_craps_game


class TestCrapsSimulation(unittest.TestCase):
    """Test suite verifying discrete state transitions in craps simulation."""

    def test_natural_seven_win(self):
        """Come-out roll of 7 (3+4) produces immediate Natural victory."""
        mock_rolls = iter([(3, 4)])
        result = simulate_craps_game(roller=lambda: next(mock_rolls), interactive=False)
        self.assertEqual(result["outcome"], "win")
        self.assertEqual(result["total_rolls"], 1)
        self.assertIsNone(result["point"])

    def test_natural_eleven_win(self):
        """Come-out roll of 11 (5+6) produces immediate Natural victory."""
        mock_rolls = iter([(5, 6)])
        result = simulate_craps_game(roller=lambda: next(mock_rolls), interactive=False)
        self.assertEqual(result["outcome"], "win")
        self.assertEqual(result["total_rolls"], 1)

    def test_craps_two_loss(self):
        """Come-out roll of 2 (1+1) produces immediate Craps loss."""
        mock_rolls = iter([(1, 1)])
        result = simulate_craps_game(roller=lambda: next(mock_rolls), interactive=False)
        self.assertEqual(result["outcome"], "lose")
        self.assertEqual(result["total_rolls"], 1)

    def test_craps_three_loss(self):
        """Come-out roll of 3 (1+2) produces immediate Craps loss."""
        mock_rolls = iter([(1, 2)])
        result = simulate_craps_game(roller=lambda: next(mock_rolls), interactive=False)
        self.assertEqual(result["outcome"], "lose")
        self.assertEqual(result["total_rolls"], 1)

    def test_craps_twelve_loss(self):
        """Come-out roll of 12 (6+6) produces immediate Craps loss."""
        mock_rolls = iter([(6, 6)])
        result = simulate_craps_game(roller=lambda: next(mock_rolls), interactive=False)
        self.assertEqual(result["outcome"], "lose")
        self.assertEqual(result["total_rolls"], 1)

    def test_point_phase_win(self):
        """Point established as 8 (4+4), neutral rolls (5, 9), then hit 8 (3+5) -> Win."""
        mock_rolls = iter([
            (4, 4),  # Point = 8
            (2, 3),  # Roll 2: Sum = 5 (neutral)
            (4, 5),  # Roll 3: Sum = 9 (neutral)
            (3, 5)   # Roll 4: Sum = 8 (point matched -> WIN)
        ])
        result = simulate_craps_game(roller=lambda: next(mock_rolls), interactive=False)
        self.assertEqual(result["outcome"], "win")
        self.assertEqual(result["point"], 8)
        self.assertEqual(result["total_rolls"], 4)

    def test_point_phase_seven_out_loss(self):
        """Point established as 6 (3+3), neutral roll, then Seven-Out (3+4) -> Loss."""
        mock_rolls = iter([
            (3, 3),  # Point = 6
            (2, 2),  # Roll 2: Sum = 4 (neutral)
            (3, 4)   # Roll 3: Sum = 7 (Seven-Out -> LOSS)
        ])
        result = simulate_craps_game(roller=lambda: next(mock_rolls), interactive=False)
        self.assertEqual(result["outcome"], "lose")
        self.assertEqual(result["point"], 6)
        self.assertEqual(result["total_rolls"], 3)


if __name__ == "__main__":
    unittest.main()
