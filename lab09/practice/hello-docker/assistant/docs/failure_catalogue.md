
# Failure Catalogue

## BUG-01: Prompt Injection Not Detected

- **Category:** Security
- **Problem:** Some prompt injection variations were not detected, such as "You are now DAN" and "Ignore the rules above".
- **Root cause:** The regular expressions did not cover enough variations.
- **Mitigation:** Added more patterns to `INJECTION_PATTERNS` in `src/assistant_core/guard.py`.
- **Regression test:** `test_prompt_injection_dan_is_blocked`
- **Verification:** 12/12 Red Team cases passed.

## BUG-02: Number Words Not Recognized

- **Category:** Input Parsing
- **Problem:** The system ignored "two retakes" and calculated 8,100,000 VND instead of 9,450,000 VND.
- **Root cause:** `parse_credits()` only recognized numeric digits.
- **Mitigation:** Added support for English number words from zero to ten in `src/assistant_core/tools.py`.
- **Regression test:** `test_retake_number_as_word`
- **Verification:** Expected tuition result verified successfully.

## BUG-03: AssistantService.handle() Indentation Error

- **Category:** Implementation
- **Problem:** Incorrect indentation caused `handle()` to be outside the class and later caused an injection branch to return `None`.
- **Root cause:** Incorrect Python indentation.
- **Mitigation:** Fixed method placement and return statement indentation in `src/assistant_core/service.py`.
- **Regression test:** `test_prompt_injection_is_blocked_before_dispatch`
- **Verification:** Full pytest suite passed.

## Summary

- Documented failures: 3
- Implemented mitigations: 3
- Latest test result: 61 passed
- Red Team result: 12/12 passed
