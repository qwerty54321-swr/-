from utils.output_formatter import OutputFormatter
from utils.rate_limiter import RateLimiter


def test_formatter_blocks():
    f = OutputFormatter()
    assert "🟢" in f.success("ok")
    assert "🟡" in f.warning("warn")
    assert "🔴" in f.critical("bad")


def test_formatter_report():
    f = OutputFormatter()
    text = f.report("Title", [{"name": "A", "cvss": "7.0", "risk": "H", "fix": "X"}])
    assert "CVSS" in text


def test_rate_limiter():
    r = RateLimiter(2)
    assert r.allow(1)
    assert r.allow(1)
    assert not r.allow(1)
