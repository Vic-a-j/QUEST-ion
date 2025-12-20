"""Timer module."""
from __future__ import annotations

from datetime import datetime, timedelta
from dataclasses import dataclass

DIFFICULTY = {
    1 : timedelta(minutes=2),
    2 : timedelta(minutes=3),
    3 : timedelta(minutes=4),
    4 : timedelta(minutes=5),
    5 : timedelta(minutes=6),
    6 : timedelta(minutes=7),
}

@dataclass
class Timestamp:
    hours: int
    minutes: int
    seconds: int


class Timer:
    def __init__(self, difficulty: int):
        self.difficulty = difficulty
        self.start_time: datetime | None = None

    def start_timer(self) -> None:
        """Start of the timer."""
        self.start_time = datetime.now()

    def get_elapsed_time(self) -> Timestamp:
        """Compute total time elapsed during game time."""
        if not self.start_time:
            return Timestamp(hours=0, minutes=0, seconds=0)
        
        total_time = DIFFICULTY[self.difficulty].total_seconds()
        elapsed_time = datetime.now() - self.start_time
        remaining_time = max(0, total_time - elapsed_time.total_seconds())
        hours, remainder = divmod(remaining_time, 3600)
        minutes, seconds = divmod(remainder, 60)

        return Timestamp(hours=int(hours), minutes=int(minutes), seconds=int(seconds))
