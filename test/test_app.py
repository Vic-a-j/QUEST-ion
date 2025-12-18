import pytest
from unittest.mock import MagicMock, patch
from flask_socketio import SocketIO
import sys
sys.path.append('../SWVV_QUESTion')
from app import *

def test_unique_code_different():
    size = 4
    assert generate_unique_code(size) != generate_unique_code(size)

@patch.dict('app.rooms', {'ABCD':{}})
@patch('app.random.choice')
def test_unique_code_in_room(mock_random):
    #Will iterate when random.choice is called
    mock_random.side_effect = ['A','B','C','D',   'E','F','G','H']
    assert generate_unique_code(4) == 'EFGH'