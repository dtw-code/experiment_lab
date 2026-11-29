"""The Quiz page, now that the `quiz_timer` experiment has been removed.

The quiz is untimed for every learner; recording a pass is unchanged.
"""
from conftest import goto


# ---- the page --------------------------------------------------------------------------------
def test_the_quiz_is_untimed(app):
    at = goto(app().run(), "Quiz")
    assert not at.exception
    assert any("Untimed" in c.value for c in at.caption)


def test_a_correct_answer_records_the_pass(app, tracked):
    at = goto(app().run(), "Quiz")
    at.radio(key="q1").set_value("3").run()
    next(b for b in at.button if b.label == "Submit").click().run()
    assert ("quiz_passed", None) in tracked


def test_a_wrong_answer_records_nothing(app, tracked):
    at = goto(app().run(), "Quiz")
    at.radio(key="q1").set_value("4").run()
    next(b for b in at.button if b.label == "Submit").click().run()
    assert tracked == []
