"""Monster health module."""
from __future__ import annotations

class Health:
    def __init__(self, difficulty: int):
        self.difficulty = difficulty

    def get_health(self,) -> int:
        return self.difficulty*1000+self.difficulty*100+self.difficulty*10+self.difficulty
    
    def add_health(self) -> int:
        return self.difficulty*10