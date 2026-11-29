# File: log.py
# Brief: Helper module for recoding the game data
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

import functools
import json

LOG_PATH = "logs/game.jsonl"


def start_log():
    with open(LOG_PATH, "w") as f:
        f.close()


def end_log(last_record):
    with open(LOG_PATH, "a") as f:
        f.write(json.dumps(last_record) + "\n")


def log_decision(func):
    """Decorator: record every decision (what the player saw + what it chose) as one line."""

    @functools.wraps(func)
    def wrapper(observation):
        indices = func(observation)

        # Saves all important informations into the log
        record = {
            "turn": observation["current"]["turn"],
            "player": observation["current"]["yourIndex"],
            "observation": observation,
            "chosen": indices,
        }
        with open(LOG_PATH, "a") as f:
            f.write(json.dumps(record) + "\n")

        return indices

    return wrapper
