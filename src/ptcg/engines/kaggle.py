# File: kaggle.py
# Brief: Kaggle's Backend: uses the Kaggle Engine cabt through the Game Engine Interface
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

from kaggle_environments.envs.cabt.cg.game import (
    battle_finish,
    battle_select,
    battle_start,
)

from ptcg.engines.base import GameEngine

GAME_RUNNING = -1


class KaggleEngine(GameEngine):
    def __init__(self) -> None:
        self.last: dict = {}

    def start(self, deck0: list[int], deck1: list[int]) -> tuple[int, dict]:
        """Start the game. Return the first player to decide and their observation."""
        observation, _ = battle_start(deck0, deck1)

        return self._read(observation)

    def apply(self, action: list[int]) -> tuple[int, dict]:
        """Apply the player's action. Return the next deciding player and their observation."""
        return self._read(battle_select(action))

    def finish(self) -> None:
        """End of the game."""
        battle_finish()

    def is_over(self) -> bool:
        """Return True once the game has ended."""
        return self.last["current"]["result"] != GAME_RUNNING

    def result(self) -> int:
        """Return the result. Winning player's id, anything else = draw"""
        return self.last["current"]["result"]

    def _read(self, observation: dict) -> tuple[int, dict]:
        """Saves the last player and his observation."""
        self.last = observation
        return observation["current"]["yourIndex"], observation
