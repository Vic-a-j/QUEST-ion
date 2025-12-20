from unittest.mock import patch

from src.monster import Monster
from src.health import Health

@patch('src.monster.random.randint')
def test_getMonster_health(mock_random):
    mock_random.return_value = 3
    predicted_health = Health().healthEQ(3)
    test_monster = Monster()

    assert test_monster.get_monster()['healthStatus']['health'] == predicted_health

@patch('src.monster.random.randint')
def test_getMonster_difficulty(mock_random):
    mock_random.return_value = 3
    test_monster = Monster()

    assert test_monster.get_monster()['difficulty'] == 3
