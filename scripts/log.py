# File: log.py
# Brief: Helper module for recording the game data
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

import functools
import json
from collections.abc import Callable
from pathlib import Path

LOG_PATH = Path("logs/game.jsonl")


def start_log() -> None:
    """Create an empty log file."""
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    LOG_PATH.write_text("")


def end_log(observation: dict) -> None:
    """Append the final record."""

    last_record = {
        "event": "end",
        "result": observation["current"]["result"],
        "observation": observation,
    }

    with open(LOG_PATH, "a") as f:
        f.write(json.dumps(last_record) + "\n")


def log_decision(func: Callable[[dict], list[int]]) -> Callable[[dict], list[int]]:
    """Decorator: record every decision (what the player saw + what it chose) as one line."""

    @functools.wraps(func)
    def wrapper(observation: dict) -> list[int]:
        indices = func(observation)

        # Creates a record about all the important information
        record = {
            "turn": observation["current"]["turn"],
            "player": observation["current"]["yourIndex"],
            "observation": observation,
            "chosen": indices,
        }

        # Saves the record into the log
        with open(LOG_PATH, "a") as f:
            f.write(json.dumps(record) + "\n")

        return indices

    return wrapper
