# File: evaluator.py
# Brief: Evaluator: play many games between two agents and count the wins
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

from contextlib import nullcontext
from dataclasses import dataclass
from pathlib import Path

from ptcg.agents import Agent
from ptcg.engines.base import GameEngine
from ptcg.recorder import Recorder
from ptcg.runner import play_game

# Note: @dataclass turns the class into a simple record: Python writes __init__ and a readable print


@dataclass
class MatchResult:
    """The stats of the series of games between both agents."""

    wins_agent_a: int = 0
    wins_agent_b: int = 0
    draws: int = 0


def evaluate(
    engine: GameEngine,
    agent_a: Agent,
    agent_b: Agent,
    deck_a: list[int],
    deck_b: list[int],
    n_games: int,
    log_dir: Path | None = None,
) -> MatchResult:
    """Play `n_games` between agent A and agent B on `engine`, swapping seats every game.

    If `log_dir` is given, every game is logged to its own file there (game_0001.jsonl, ...).
    Return the wins of each agent and the number of draws.
    """
    results = MatchResult()
    for game in range(n_games):
        log = (
            Recorder(log_dir / f"game_{game + 1:04d}.jsonl")
            if log_dir
            else nullcontext()
        )

        # Open the logging file
        with log as recorder:
            seat_a = game % 2
            if seat_a == 0:
                result = play_game(
                    engine, [agent_a, agent_b], [deck_a, deck_b], recorder
                )
            else:
                result = play_game(
                    engine, [agent_b, agent_a], [deck_b, deck_a], recorder
                )

            if result == seat_a:
                results.wins_agent_a += 1
            elif result == 1 - seat_a:
                results.wins_agent_b += 1
            else:
                results.draws += 1

    return results
