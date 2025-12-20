from src.questions import Questions, QuestionTypes

def test_generate_questions():
    test_questions = Questions(QuestionTypes("DS"))

    assert isinstance(test_questions.generate_question(), str)

def test_get_answer():
    test_object = Questions(QuestionTypes("DS"))
    test_object.index = 1
    test_object.questions = {1: "How are you"}
    test_object.answers = {1: "Amazing"}

    actual_answer = test_object.get_answer()
    assert actual_answer == "Amazing"
