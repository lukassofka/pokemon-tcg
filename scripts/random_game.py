# File: random_game.py
# Brief: First model to try out the possibilities of the project
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

import argparse
import random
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

REPLAY_DIR = Path("data/replays")


@log.log_decision
def choose_random_moves(observation: dict) -> list[int]:
    """Picks a random number of options."""
    select = observation["select"]

    # n = number of options, k = number of chosen options
    n = len(select["option"])
    k = random.randint(select["minCount"], min(select["maxCount"], n))

    return random.sample(range(n), k)


def kaggle_agent(observation: dict) -> list[int]:
    """The same agent in the shape Kaggle's wrapper expects: the first call asks for the deck."""
    if observation["select"] is None:
        return deck
    return choose_random_moves(observation)


def play_direct() -> int:
    """Play one game by driving the engine directly, logging every decision.
    Returs the result of the game: 0 or 1 = the winning player.
    """

    # Start the logging
    log.start_log()
    observation, _ = battle_start(deck, deck)

    # Take random options until the game ends
    while observation["current"]["result"] == -1:
        indices = choose_random_moves(observation)
        observation = battle_select(indices)

    # Write final log about the result
    log.end_log(observation)
    battle_finish()
    return observation["current"]["result"]


def play_with_replay() -> None:
    """Play one game through Kaggle's wrapper and save its HTML replay."""
    log.start_log()

    # make is Kaggle's function for building environment
    # cabt is the card-battle environment
    # bo = best of 1
    env = make("cabt", configuration={"bo": 1})

    # Run the whole battle on its own without any helper while loop
    # env also stores all the details about the game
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

    if arguments.replay:
        play_with_replay()
    else:
        print("Winner:", play_direct())


if __name__ == "__main__":
    main()
