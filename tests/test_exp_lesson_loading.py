"""E4 `lesson_loading` - the experiment built to reach SEVERE_HARM, and the lab's only MEAN metric.

`lesson_load_ms` is not a rate: the event carries a numeric millisecond value and Flagsmith averages
it, so the guardian judges it through its mean family (`guardian/aggregates.py`) instead of a Wilson
interval. Lower is better, and the variant is much higher.
"""
import random

from conftest import goto

from learnloop import experiments


# ---- the arm logic, pure ----------------------------------------------------------------------
def test_the_control_reports_its_average_without_jitter():
    assert experiments.lesson_loading_ms() == 1500


def test_jittered_times_stay_positive_and_centre_on_the_average():
    rng = random.Random(1)
    draws = [experiments.lesson_loading_ms(rng) for _ in range(400)]
    assert min(draws) >= 100
    assert abs(sum(draws) / len(draws) - 1500) < 150


# ---- the spread that keeps the interval tight -------------------------------------------------
def test_the_spread_is_tight_enough_for_the_interval_to_exclude_zero():
    assert experiments.LOAD_TIME_SPREAD <= 0.35


# ---- the page --------------------------------------------------------------------------------
def test_the_lesson_page_shows_the_control_loading_state(app):
    at = goto(app().run(), "Lesson")
    assert not at.exception
    assert "Content loading: eager" in [c.value for c in at.caption]


def test_starting_a_lesson_records_the_load_time_as_the_event_value(app, tracked):
    at = goto(app().run(), "Lesson")
    next(b for b in at.button if b.label == "Start lesson").click().run()
    assert ("lesson_load_ms", 1500) in tracked


def test_the_load_time_is_recorded_once_per_session(app, tracked):
    at = goto(app().run(), "Lesson")
    button = next(b for b in at.button if b.label == "Start lesson")
    button.click().run()
    button.click().run()
    assert [e for e, _ in tracked].count("lesson_load_ms") == 1
