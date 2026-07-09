"""Mini games for DP Bot."""

from __future__ import annotations

import random
from typing import Tuple


class Games:
    """Provide lightweight text-based games."""

    def start_guess_number(self) -> Tuple[int, str]:
        """Start a guess-the-number game and return the secret number and prompt."""
        secret = random.randint(1, 20)
        return secret, "Guess the number! I am thinking of a number between 1 and 20."

    def evaluate_guess(self, secret: int, user_input: str) -> str:
        """Evaluate a guess for the number game."""
        try:
            guess = int(user_input)
        except ValueError:
            return "Please enter a valid integer."

        if guess < secret:
            return "Too low! Try again."
        if guess > secret:
            return "Too high! Try again."
        return "Correct! You guessed the number."

    def coin_toss(self) -> str:
        """Return a coin toss result."""
        return random.choice(["Heads", "Tails"])

    def roll_dice(self) -> str:
        """Return a dice roll result."""
        return str(random.randint(1, 6))

    def play_rock_paper_scissors(self, user_input: str) -> str:
        """Play a simple rock-paper-scissors round."""
        choices = ["rock", "paper", "scissors"]
        bot_choice = random.choice(choices)
        player_choice = user_input.strip().lower()
        if player_choice not in choices:
            return "Please choose rock, paper, or scissors."

        if player_choice == bot_choice:
            return f"It is a tie! I chose {bot_choice}."
        if (
            (player_choice == "rock" and bot_choice == "scissors")
            or (player_choice == "paper" and bot_choice == "rock")
            or (player_choice == "scissors" and bot_choice == "paper")
        ):
            return f"You win! I chose {bot_choice}."
        return f"You lose! I chose {bot_choice}."
