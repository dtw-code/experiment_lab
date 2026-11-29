"""E4 `lesson_loading` - control (eager) won; the load time is fixed at 1500 ms."""
from conftest import goto


def test_the_lesson_page_records_the_load_time(app, tracked):
    at = goto(app().run(), "Lesson")
    next(b for b in at.button if b.label == "Start lesson").click().run()
    assert ("lesson_load_ms", 1500) in tracked
