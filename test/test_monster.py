import pytest
from unittest.mock import MagicMock, patch

import sys
sys.path.append('../SWVV_QUESTion')
from monster import Monster
from health import health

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
