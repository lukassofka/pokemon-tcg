# File: recorder.py
# Brief: Recorder: write every decision and the result into a JSON log
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

import json
from pathlib import Path


class Recorder:
    """Write one game's decisions and result to a JSON Lines file (one JSON object per line)."""

    def __init__(self, path: Path) -> None:
        """Prepare an empty log file at `path`, creating missing folders."""
        self.path = path

        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text("", encoding="utf-8")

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
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")
