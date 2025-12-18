import os
import random
from health import health

try:
    import names
except:
    os.system("pip install names")


class Monster:
    def __init__(self):
        self.name = names.get_first_name(gender='male')
        self.dificulty = random.randint(1, 6)
        self.mh = health()
        self.health = self.mh.healthEQ(int(self.dificulty))
        self.img = "/static/images/monster" + str(random.randint(1, 4)) + ".png"

    def getMonster(self):
        return {
            'name': self.name,
            "image": self.img,
            'difficulty': self.dificulty,
            "healthStatus": {
                "health": self.health,
                "current_health": self.health,
            },
            "addHealth": self.mh.addHealth(self.dificulty)
        }
