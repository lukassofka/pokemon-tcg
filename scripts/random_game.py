# File: random_game.py
# Brief: First model to try out the possibilities of the project
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

import argparse
from collections.abc import Callable
from datetime import datetime
from pathlib import Path

import log
from kaggle_environments import make
from kaggle_environments.envs.cabt.cabt import deck
from kaggle_environments.envs.cabt.cg.game import (
    battle_finish,
    battle_select,
    battle_start,
)

# Import agents
from ptcg.agents.random_agent import random_agent

REPLAY_DIR = Path("data/replays")
Agent = Callable[[dict], list[int]]


def make_kaggle_agent(agent: Agent) -> Agent:
    """Wrap the kaggle_agent to pass in the agent argument"""

    def kaggle_agent(observation: dict) -> list[int]:
        """The same agent in the shape Kaggle's wrapper expects: the first call asks for the deck."""
        if observation["select"] is None:
            return deck
        return agent(observation)

    return kaggle_agent


def play_direct(agent: Agent) -> int:
    """Play one game by driving the engine directly, logging every decision.
    Returs the result of the game: 0 or 1 = the winning player.
    """

    # Start the logging
    log.start_log()
    observation, _ = battle_start(deck, deck)

    # Take random options until the game ends
    while observation["current"]["result"] == -1:
        indices = agent(observation)
        observation = battle_select(indices)

    # Write final log about the result
    log.end_log(observation)
    battle_finish()
    return observation["current"]["result"]


def play_with_replay(agent: Agent) -> None:
    """Play one game through Kaggle's wrapper and save its HTML replay."""
    log.start_log()

    # make is Kaggle's function for building environment
    # cabt is the card-battle environment
    # bo = best of 1
    env = make("cabt", configuration={"bo": 1})

    # Run the whole battle on its own without any helper while loop
    # env also stores all the details about the game

    kaggle_agent = make_kaggle_agent(agent)
    env.run([kaggle_agent, kaggle_agent])

    # Creates a new file with the time of the run
    path = REPLAY_DIR / f"{datetime.now():%Y-%m-%d_%H-%M-%S}.html"
    path.parent.mkdir(parents=True, exist_ok=True)

    # Check whether Kaggle returned the HTML contents
    html = env.render(mode="html")
    if html is None:
        raise RuntimeError("Kaggle did not returned HTML")

    # Save the HTML
    path.write_text(html)
    print(f"Replay saved to {path}")


def main() -> None:
    # Parses the arguments provided by the caller (makefile)
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--replay",
        action="store_true",
        help="saves the replay as HTML to data/replays/",
    )

    arguments = parser.parse_args()

    # One place to choose the agent from
    agent = log.log_decision(random_agent)

    if arguments.replay:
        play_with_replay(agent)
    else:
        print("Winner:", play_direct(agent))


if __name__ == "__main__":
    main()
