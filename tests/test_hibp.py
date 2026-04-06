import pytest

from handlers.hibp import _render_breaches


def test_render_no_breaches():
    text = _render_breaches("a@b.com", [])
    assert "не найдены" in text


def test_render_with_breaches():
    text = _render_breaches("a@b.com", [{"Name": "Adobe", "BreachDate": "2013-01-01", "PwnCount": 1}])
    assert "Adobe" in text
    assert "найдено" in text
