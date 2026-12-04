# File: runner.py
# Brief: Game Runner: plays one game between two agents on any game engine
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

from ptcg.agents import Agent
from ptcg.engines.base import GameEngine

GAME_RUNNING = -1


def play_game(engine: GameEngine, agents: list[Agent], decks: list[list[int]]) -> int:
    """Plays one game on `engine`. Uses agents[i] with decks[i] for both indices of i.

    Return the result: 0 or 1 = the winning player, anything else = draw.
    """
    player, observation = engine.start(decks[0], decks[1])

    while not engine.is_over():
        action = agents[player](observation)
        player, observation = engine.apply(action)

    result = engine.result()
    engine.finish()
    return result
