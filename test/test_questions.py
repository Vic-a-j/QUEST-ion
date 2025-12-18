from unittest.mock import MagicMock, patch

import sys
sys.path.append('../SWVV_QUESTion')
from questions import Questions

def test_generateQuestions():
    test_questions = Questions("DS")
    assert type(test_questions.genarateQuestion()) == str

def test_getAnswer():
    test_object = Questions("DS")
    test_object.idx = 1
    test_object.questions = {1:"How are you"}
    test_object.answers = {1: "Amazing"}
    ret_value = test_object.getAnswer()
    assert ret_value == "Amazing"

def test_validateAnswer():
    test_object = Questions("")
    test_object.idx = 1
    test_object.answers = {1: "Amazing"}
    assert not test_object.validateAnswer("Good")
    assert test_object.validateAnswer("Amazing")