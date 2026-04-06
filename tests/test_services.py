from services import BOOKS, SERVICES, ai_companion_reply, demo_findings, get_library_page, get_service_text


def test_six_services_present():
    assert len(SERVICES) == 5  # + library paginated service handled separately
    assert "bugbounty" in SERVICES


def test_library_pages():
    text, has_next = get_library_page(0)
    assert "Библиотека" in text
    assert has_next is True
    text2, _ = get_library_page(2)
    assert "kali" in text2.lower()


def test_ai_guardrails():
    assert "defensive" in ai_companion_reply("how hack target").lower()


def test_demo_findings_shape():
    data = demo_findings()
    assert len(data) == 3
    assert all("cvss" in x for x in data)


def test_books_minimum():
    assert len(BOOKS) >= 10


def test_service_text_markdown():
    assert "*" in get_service_text("osint")
