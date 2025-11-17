import random

from game.settings import (
    PLAYER_LIVES,
    ALLOWED_ATTACKS,
    MODE_HARD,
    HARD_MODE_MULTIPLIER,
)
from game.exceptions import GameOver, EnemyDown


class Player:
    def __init__(self, name: str) -> None:
        self.name = name
        self.lives = PLAYER_LIVES
        self.score = 0
    @staticmethod
    def select_attack() -> str:
        while True:
            print("Choose your attack:")
            print("1 - Paper")
            print("2 - Stone")
            print("3 - Scissors")
            choice = input("Your choice: ")

            if choice in ALLOWED_ATTACKS:
                return ALLOWED_ATTACKS[choice]

            print("Wrong input. Please choose 1, 2 or 3.\n")

    def decrease_lives(self) -> None:
        self.lives -= 1
        if self.lives > 0:
            print(f"{self.name} lost one life. Lives left: {self.lives}")
        else:
            self.lives = 0
            print("No lives left!")
            raise GameOver()

    def add_score(self, points: int) -> None:
        self.score += points


class Enemy:
    def __init__(self, level: int, mode: str) -> None:
        self.level = level
        if mode == MODE_HARD:
            self.lives =level * HARD_MODE_MULTIPLIER
        else:
            self.lives = level

    @staticmethod
    def select_attack() -> str:
        return random.choice(list(ALLOWED_ATTACKS.values()))

    def decrease_lives(self) -> None:
        self.lives -= 1
        if self.lives > 0:
            print(f"Enemy lost one life. Enemy lives left: {self.lives}")
        else:
            self.lives = 0
            print("Enemy is dead!")
            raise EnemyDown()
