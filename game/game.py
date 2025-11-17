from game.models import Player, Enemy
from game.settings import (
    MODE_HARD,
    HARD_MODE_MULTIPLIER,
    POINTS_FOR_FIGHT,
    POINTS_FOR_KILLING,
    ATTACK_PAIRS_OUTCOME,
    WIN,
    LOSE,
    DRAW,
    SCORE_FILE,
)
from game.exceptions import GameOver, EnemyDown
from game.score import ScoreHandler, PlayerRecord


class Game:
    def __init__(self, player: Player, mode: str) -> None:
        self.player = player
        self.mode = mode
        self.enemy_level = 1
        self.enemy = self.create_enemy()

    def create_enemy(self) -> Enemy:
        return Enemy(self.enemy_level, self.mode)

    def _mode_multiplier(self) -> int:
        if self.mode == MODE_HARD:
            return HARD_MODE_MULTIPLIER
        return 1

    def fight(self) -> int:
        player_attack = self.player.select_attack()
        enemy_attack = self.enemy.select_attack()

        print(f"You chose: {player_attack} <--VS--> Enemy chose: {enemy_attack}")

        result = ATTACK_PAIRS_OUTCOME[(player_attack, enemy_attack)]
        return result

    def handle_fight_result(self, result: int) -> None:
        if result == WIN:
            print("You win this round!")
            self.player.add_score(POINTS_FOR_FIGHT)
            self.enemy.decrease_lives()
        elif result == LOSE:
            print("You lose this round!")
            self.player.decrease_lives()
        elif result == DRAW:
            print("Draw. No one gets damage.")

    def save_score(self) -> None:
        handler = ScoreHandler(SCORE_FILE)
        record = PlayerRecord(self.player.name, self.mode, self.player.score)
        handler.game_record.add_record(record)
        handler.save()

    def play(self) -> None:
        print(f"\nGame started! Mode: {self.mode}")
        print(f"Player: {self.player.name}\n")

        while True:
            result = self.fight()
            try:
                self.handle_fight_result(result)
            except EnemyDown:
                self.player.add_score(POINTS_FOR_KILLING)
                self.enemy_level += 1
                self.enemy = self.create_enemy()
                print(f"You killed the enemy! New enemy appears! Level: {self.enemy_level}")
            except GameOver:
                print("\nGame over!")
                print(f"Your final score: {self.player.score}")
                self.save_score()
                break
