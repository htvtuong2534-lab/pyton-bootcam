
from ui.logic import format_sources, status_note
from ui.api_client import ChatResult


def test_format_sources():
    sources = [
        {"id": "H26#5.3", "title": "5.3 Thesis registration"},
        {"id": "H26#5.4", "title": "5.4 Graduation"},
    ]

    result = format_sources(sources)

    assert result == (
        "Sources: H26#5.3 - 5.3 Thesis registration; "
        "H26#5.4 - 5.4 Graduation"
    )


def test_format_sources_empty():
    assert format_sources([]) == ""


def test_status_note_escalate():
    result = ChatResult(ok=True, escalate=True)

    assert status_note(result) == (
        "I could not find this in the official documents. "
        "A staff member can help: Training Office, room I.101."
    )


def test_status_note_degraded():
    result = ChatResult(ok=True, degraded=True)

    assert status_note(result) == (
        "Shown directly from the source document "
        "(the AI helper was unavailable)."
    )


def test_status_note_normal():
    result = ChatResult(ok=True)

    assert status_note(result) is None
