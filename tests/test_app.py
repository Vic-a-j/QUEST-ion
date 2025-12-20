from unittest.mock import patch

from src.app import generate_unique_code

def test_unique_code_different():
    size = 4
    assert generate_unique_code(size) != generate_unique_code(size)

@patch.dict('src.app.ROOMS', {'ABCD':{}})
@patch('src.app.random.choice')
def test_unique_code_in_room(mock_random):
    #Will iterate when random.choice is called
    mock_random.side_effect = ['A','B','C','D',   'E','F','G','H']
    assert generate_unique_code(4) == 'EFGH'