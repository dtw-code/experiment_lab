"""E1 `pricing_layout` - the winning variation is now the only behaviour.

The experiment flag has been removed; the pricing page always shows the annual plan first.
The conversion event `subscription_started` outlives the flag: it is a product metric, and
`cleanup.yaml` protects every `track_event(` line from being touched.
"""
from conftest import goto

# ---- the page --------------------------------------------------------------------------------
def test_the_pricing_page_leads_with_the_annual_plan(app):
    at = goto(app().run(), "Pricing")
    assert not at.exception
    assert any("Annual (save 27%): $79" in b.label for b in at.button)


def test_subscribing_records_one_conversion(app, tracked):
    at = goto(app().run(), "Pricing")
    button = next(b for b in at.button if "Annual (save 27%)" in b.label)
    button.click().run()
    assert ("subscription_started", None) in tracked


def test_a_second_click_does_not_inflate_the_metric(app, tracked):
    at = goto(app().run(), "Pricing")
    button = next(b for b in at.button if "Annual (save 27%)" in b.label)
    button.click().run()
    button.click().run()
    assert [e for e, _ in tracked].count("subscription_started") == 1
