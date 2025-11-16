import sys

from game.game import Game
from game.models import Player
from game.settings import *
from game.score import ScoreHandler


def create_player():
    name = input("Enter your name: ").strip()
    while not name:
        name = input("Name can`t be empty Enter your name: ").strip()

    print("Welcome " + name + "!")
    print("Please choose a difficulty level:")
    print("1 - Normal")
    print("1 - Hard")
    user_difficulty = input("Your choice: ").strip()
    while user_difficulty not in MODES:
        user_difficulty = input(
            "Incorrect chose. Choose your difficulty level: "
        ).strip()

    mode = MODES[user_difficulty]
    player = Player(name)
    return player, mode


def play_game():
    player, mode = create_player()
    game = Game(player, mode)
    game.play()


def show_score():
    handler = ScoreHandler(SCORE_FILE)
    handler.display_records()


def exit_game():
    print("Thank you for playing!")
    sys.exit()


def main():
    while True:
        print("Menu:")
        print("1 - Start a new game")
        print("2 - Show score")
        print("3 - Exit game")

        choice = input("Choose an action: ").strip()

        match choice:
            case "1":
                play_game()
            case "2":
                print("-" * 23)
                print("| name | mode | score |")
                show_score()
                print("-" * 23)
            case "3":
                exit_game()


if __name__ == "__main__":
    main()
