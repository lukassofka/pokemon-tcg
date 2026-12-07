# File: cli.py
# Brief: Entry point: read the command line, choose agents and decks, run the evaluation
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

import argparse
from datetime import datetime
from pathlib import Path

from kaggle_environments.envs.cabt.cabt import deck

from ptcg.agents.registry import AGENTS, get_agent
from ptcg.engines.kaggle import KaggleEngine
from ptcg.evaluator import evaluate


def main() -> None:
    parser = argparse.ArgumentParser()

    # Parse all the arguments (agent a, agent b, n games, log directory)
    parser.add_argument("--agent-a", default="random", choices=AGENTS, help="agent A")
    parser.add_argument("--agent-b", default="random", choices=AGENTS, help="agent B")
    parser.add_argument("--games", type=int, default=10, help="set the number of games")
    parser.add_argument(
        "--log-dir",
        type=Path,
        default=Path("logs/runs") / f"{datetime.now():%Y-%m-%d_%H-%M-%S}" / "games",
        help="folder for the game logs",
    )
    arguments = parser.parse_args()

    num_games = arguments.games
    if num_games < 1:
        parser.error("--games must be at least 1")

    agent_a = get_agent(arguments.agent_a)
    agent_b = get_agent(arguments.agent_b)

    result = evaluate(
        engine=KaggleEngine(),
        agent_a=agent_a,
        agent_b=agent_b,
        deck_a=deck,
        deck_b=deck,
        n_games=num_games,
        log_dir=arguments.log_dir,
    )

    print(result)
    print(f"Win rate of A: {result.wins_agent_a / num_games:.0%}")
    print(f"Game logs saved to {arguments.log_dir}")
