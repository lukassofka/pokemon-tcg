# File: recorder.py
# Brief: Recorder: write every decision and the result into a JSON log
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

import json
from pathlib import Path
from typing import Self


class Recorder:
    """Write one games's decisions nad result to a JSON file.

    Use it as a context manager, so the file is alwaus closed:

        with Recorder(path) as recorder:
            ...
    """

    def __init__(self, path: Path) -> None:
        """Save the log path and create missing folder."""
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def __enter__(self) -> Self:
        """Open a new, empty log file."""
        self.file = open(self.path, "w", encoding="utf-8")
        return self

    def __exit__(self, *exc_info: object) -> None:
        """Close the log file."""
        self.file.close()

    def record_decision(self, observation: dict, action: list[int]) -> None:
        """Append one decision: what the deciding player saw and what it chose."""

        record = {
            "turn": observation["current"]["turn"],
            "player": observation["current"]["yourIndex"],
            "observation": observation,
            "action": action,
        }

        self._write_log_line(record)

    def record_result(self, result: int, observation: dict) -> None:
        """Append the final record: the result and the last observation."""

        last_record = {
            "event": "end",
            "result": result,
            "observation": observation,
        }

        self._write_log_line(last_record)

    def _write_log_line(self, record: dict) -> None:
        """Append `record` as one JSON line to the log file."""
        self.file.write(json.dumps(record) + "\n")
