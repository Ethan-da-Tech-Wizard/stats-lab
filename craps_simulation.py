# ==============================================================================
# Program: craps_simulation.py
# Programmer: Ethan-da-Tech-Wizard
# Last Modified: November 21, 2026
# Purpose: Simulates a casino-standard Craps dice game engine in Python CLI.
#          Models discrete state transitions between the initial Come-Out
#          phase and subsequent Point rounds according to formal casino rules.
#          Evaluates instantaneous settlement on Naturals (7, 11) or Craps
#          (2, 3, 12), and tracks the Markovian state transitions until
#          hitting the established point or a terminal Seven-Out condition.
#
# Architecture:
#   Provides both a programmatic engine `simulate_craps_game()` for deterministic
#   unit testing and Monte Carlo analysis, and an interactive CLI loop when invoked
#   directly as the main entry point (`python3 craps_simulation.py`).
# ==============================================================================

import random
import sys


def default_dice_roller():
    """Rolls two independent 6-sided dice uniformly distributed U[1, 6].

    Returns:
        tuple[int, int]: (die1, die2)
    """
    return random.randint(1, 6), random.randint(1, 6)


def simulate_craps_game(roller=None, interactive=False):
    """Simulates one complete casino craps round according to Pass Line rules.

    State Progression:
      1. Come-Out Roll:
         - Natural (7 or 11): Immediate Pass Line Win.
         - Craps (2, 3, or 12): Immediate Pass Line Loss.
         - Point Established (4, 5, 6, 8, 9, 10): Transitions to Point Phase.
      2. Point Phase:
         - Repeatedly rolls until die_sum == point (Win) or die_sum == 7 (Seven-Out Loss).

    Args:
        roller: Optional callable yielding (die1, die2). Defaults to uniform random.
        interactive: If True and stdin is a TTY, prompts operator to press Enter before rolls.

    Returns:
        dict: Summary containing 'outcome' ('win' or 'lose'), 'total_rolls',
              'point', and detailed 'roll_history'.
    """
    if roller is None:
        roller = default_dice_roller

    roll_history = []

    # Helper function to prompt user if interactive
    def prompt_user():
        if interactive and sys.stdin and sys.stdin.isatty():
            try:
                input("Press enter to roll the two dice.")
            except (EOFError, KeyboardInterrupt):
                pass

    # --------------------------------------------------------------------------
    # Phase 1: Come-Out Roll
    # --------------------------------------------------------------------------
    prompt_user()
    die1, die2 = roller()
    die_sum = die1 + die2
    total_rolls = 1
    roll_history.append((die1, die2, die_sum))

    print(f"You rolled a {die1} and a {die2} for a total of {die_sum}")

    if die_sum == 7 or die_sum == 11:
        # Immediate Natural victory
        print("You are a winner in one roll of the dice!")
        return {
            "outcome": "win",
            "total_rolls": total_rolls,
            "point": None,
            "roll_history": roll_history
        }

    if die_sum == 2 or die_sum == 3 or die_sum == 12:
        # Immediate Craps loss
        print("You are a loser in one roll of the dice!")
        return {
            "outcome": "lose",
            "total_rolls": total_rolls,
            "point": None,
            "roll_history": roll_history
        }

    # --------------------------------------------------------------------------
    # Phase 2: Point Phase
    # --------------------------------------------------------------------------
    point = die_sum
    print(f"Your point is {point}")

    while True:
        prompt_user()
        die1, die2 = roller()
        die_sum = die1 + die2
        total_rolls += 1
        roll_history.append((die1, die2, die_sum))
        print(f"You rolled a {die1} and a {die2} for a total of {die_sum}")

        if die_sum == point:
            print(f"You rolled your point! You win on roll number {total_rolls}.")
            return {
                "outcome": "win",
                "total_rolls": total_rolls,
                "point": point,
                "roll_history": roll_history
            }

        if die_sum == 7:
            print(f"You rolled a 7! You lose on roll number {total_rolls}.")
            return {
                "outcome": "lose",
                "total_rolls": total_rolls,
                "point": point,
                "roll_history": roll_history
            }


if __name__ == "__main__":
    # If run in terminal, check if stdin is interactive
    is_interactive = sys.stdin.isatty() if hasattr(sys.stdin, "isatty") else False
    simulate_craps_game(interactive=is_interactive)
