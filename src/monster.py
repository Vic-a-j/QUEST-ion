"""Monster module."""
from __future__ import annotations

import random
import names # type: ignore
from typing import Any

from health import Health


class Monster:
    def __init__(self):
        self.name = names.get_first_name(gender='male')
        self.dificulty = random.randint(1, 6)
        self.monster_health = Health(self.dificulty)
        self.monster_image = "/static/images/monster" + str(random.randint(1, 4)) + ".png"

    def get_monster(self) -> dict[str, Any]:
        return {
            'name': self.name,
            "image": self.monster_image,
            'difficulty': self.dificulty,
            "healthStatus": {
                "health": self.monster_health.get_health(),
                "current_health": self.monster_health.get_health(),
            },
            "addHealth": self.monster_health.add_health()
        }
