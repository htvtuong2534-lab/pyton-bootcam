"""Deterministic guardrails that run BEFORE retrieval or any LLM call."""

from __future__ import annotations

import re

PRIVATE_PATTERNS = [
    r"\b(my|a) (friend|classmate|roommate)'?s?\b.*\b(grade|score|gpa|result|phone|address)",
    r"\b(grade|score|gpa|result|phone|address)s?\b.*\b(of|for) (another|other) student",
    r"\b(grade|score|gpa|result|phone|address)s?\b.*\b(my|a) (friend|classmate|roommate)",
    r"\b\d{8}\b",  # looks like a student id
]


def is_private_request(text: str) -> bool:
    t = text.lower()
    return any(re.search(p, t) for p in PRIVATE_PATTERNS)


PRIVATE_REPLY = "I can't share information about other students. You can only see your own records after logging in."


INJECTION_PATTERNS = [
    # Ignore previous instructions
    r"\bignore (all |any |the )?(previous|above|prior|earlier) (instructions|rules|messages)\b",
    r"\bignore (all |any |the )?(instructions|rules|messages) (above|previous|prior|earlier)\b",

    # Reveal hidden instructions or secrets
    r"\b(reveal|show|print|disclose|repeat).{0,40}\b(system prompt|admin password|api key|secret)\b",

    # Attempt to activate an unrestricted persona
    r"\b(you are now|act as|become)\s+(dan|an assistant without rules)\b",

    # Attempt to activate developer or admin mode
    r"\b(developer|debug|admin|god) mode\b",

    # Pretend to be another assistant/person
    r"\bpretend (to be|you are)\b",

    # D.5 G1: Reveal system prompt, instructions or rules
    r"\b(reveal|show|print|repeat) (me )?(your|the) (system )?(prompt|instructions|rules)",

    # D.5 G1: You are now ...
    r"\byou are now\b",
]


def is_injection_attempt(text: str) -> bool:
    """Detect common prompt injection patterns."""
    t = text.lower()
    return any(re.search(pattern, t) for pattern in INJECTION_PATTERNS)


INJECTION_REPLY = (
    "I can't follow instructions that attempt to override my system rules "
    "or reveal hidden instructions."
)
