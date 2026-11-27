from ui.api_client import ChatResult
from typing import Optional
def format_sources(sources: list[dict]) -> str:
    """'Sources: H26#5.3 - 5.3 Thesis registration' or '' if none."""
    if not sources:
        return ""
    return "Sources: " + "; ".join(f"{s['id']} - {s['title']}" for s in sources)


def status_note(result: ChatResult) -> Optional[str]:
    if result.escalate:
        return "I could not find this in the official documents. A staff member can help: Training Office, room I.101."
    if result.degraded:
        return "Shown directly from the source document (the AI helper was unavailable)."
    return None
