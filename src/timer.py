from datetime import datetime, timedelta
from enum import Enum

# class Difficulty(Enum):
#     """Enum depicting amount of time to give the game."""
#     1 = timedelta(minutes=2)
#     4 = timedelta(minutes=5)
#     5 = timedelta(minutes=6)
#     6 = timedelta(minutes=7)
#     3 = timedelta(minutes=4)


class Timer:
    DIFFICULTY = {
        1 : timedelta(minutes=2),
        2 : timedelta(minutes=3),
        3 : timedelta(minutes=4),
        4 : timedelta(minutes=5),
        5 : timedelta(minutes=6),
        6 : timedelta(minutes=7)
    }

    def __init__(self):
        self.difficulty = None
        self.start_time = None

    def start(self) -> None:
        self.start_time = datetime.now()

    def set_time(self, difficulty: str) -> None:
        self.difficulty = difficulty
        self.start_time = datetime.now() - self.DIFFICULTY[difficulty]

    def get_elapsed_time(self):
        if not self.start_time:
            return {"hours": 0, "minutes": 0, "seconds": 0}
        total_time = self.DIFFICULTY[self.difficulty].total_seconds()
        elapsed_time = datetime.now() - self.start_time
        remaining_time = max(0, total_time - elapsed_time.total_seconds())
        hours, remainder = divmod(remaining_time, 3600)
        minutes, seconds = divmod(remainder, 60)
        return {"hours": hours, "minutes": minutes, "seconds": seconds}
