# File: random_game.py
# Brief: Play one game between two random agents, optionally with an HTML replay
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

import argparse
from datetime import datetime
from pathlib import Path

from kaggle_environments import make
from kaggle_environments.envs.cabt.cabt import deck

from ptcg.agents import Agent
from ptcg.agents.random_agent import random_agent
from ptcg.engines.kaggle import KaggleEngine
from ptcg.recorder import Recorder
from ptcg.runner import play_game

LOG_PATH = Path("logs/game.jsonl")
REPLAY_DIR = Path("data/replays")


def make_kaggle_agent(agent: Agent) -> Agent:
    """Wrap `agent` in the shape Kaggle's wrapper expects: the first call asks for the deck."""

    def kaggle_agent(observation: dict) -> list[int]:
        if observation["select"] is None:
            return deck
        return agent(observation)

    return kaggle_agent


def play_with_replay(agent: Agent) -> None:
    """Play one game through Kaggle's wrapper and save its HTML replay (not logged)."""

    # make is Kaggle's function for building an environment
    # cabt is the card-battle environment
    # bo = best of 1
    env = make("cabt", configuration={"bo": 1})

    # Kaggle's wrapper runs the whole battle itself and stores every step for the replay
    kaggle_agent = make_kaggle_agent(agent)
    env.run([kaggle_agent, kaggle_agent])

    # Creates a new file with the time of the run
    path = REPLAY_DIR / f"{datetime.now():%Y-%m-%d_%H-%M-%S}.html"
    path.parent.mkdir(parents=True, exist_ok=True)

    # Check whether Kaggle returned the HTML contents
    html = env.render(mode="html")
    if html is None:
        raise RuntimeError("Kaggle did not return HTML")

    # Save the HTML
    path.write_text(html, encoding="utf-8")
    print(f"Replay saved to {path}")


def main() -> None:
    # Parses the arguments given on the command line
    parser = argparse.ArgumentParser(
        description="Play one game between two random agents."
    )
    parser.add_argument(
        "--replay",
        action="store_true",
        help="save the replay as HTML to data/replays/",
    )

    arguments = parser.parse_args()

    # One place to choose the agent from
    agent = random_agent

    if arguments.replay:
        play_with_replay(agent)
    else:
        result = play_game(
            KaggleEngine(), [agent, agent], [deck, deck], Recorder(LOG_PATH)
        )
        print("Winner:", result)


if __name__ == "__main__":
    main()
