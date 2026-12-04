# File: base.py
# Brief: Game Engine Interface: the methods every game engine must provide
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

from abc import ABC, abstractmethod


class GameEngine(ABC):
    """Base class of every game engine.

    The Game Runner only talks to engines through these methods.
    """

    @abstractmethod
    def start(self, deck0: list[int], deck1: list[int]) -> tuple[int, dict]:
        """Start a game. Return the first deciding player and their observation."""

    @abstractmethod
    def apply(self, action: list[int]) -> tuple[int, dict]:
        """Apply the deciding player's action. Return the next deciding player and their observation."""

    @abstractmethod
    def is_over(self) -> bool:
        """Return True once the game has ended."""

    @abstractmethod
    def result(self) -> int:
        """Return the result: 0 or 1 = the winning player, anything else = draw."""

    @abstractmethod
    def finish(self) -> None:
        """Free the engine's resources for this game."""
