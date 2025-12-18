from unittest.mock import patch

from src.monster import Monster
from src.health import health

@patch('monster.random.randint')
def test_getMonster_health(mock_random):
    mock_random.return_value = 3
    predicted_health = health().healthEQ(3)
    test_monster = Monster()
    assert test_monster.getMonster()['healthStatus']['health'] == predicted_health

@patch('monster.random.randint')
def test_getMonster_difficult(mock_random):
    mock_random.return_value = 3
    test_monster = Monster()
    assert test_monster.getMonster()['difficulty'] == 3
