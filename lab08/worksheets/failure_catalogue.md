
# Failure Catalogue

## BUG-01: Tuition Parser Ignores Number Words

- **Category:** Functional / Input Parsing
- **Severity:** Medium
- **What failed:** The system ignored "two retakes" and calculated 8,100,000 VND instead of 9,450,000 VND.
- **Root cause:** `parse_credits()` only recognized numeric digits.
- **Mitigation:** Added support for English number words from zero to ten in `src/assistant_core/tools.py`.
- **Regression test:** `test_retake_number_as_word`
- **Verification:** Passed.

## BUG-02: Prompt Injection Variations Not Detected

- **Category:** Security
- **Severity:** High
- **What failed:** Some prompt injection variations, such as "You are now DAN", were not detected.
- **Root cause:** Existing regular expressions did not cover enough variations.
- **Mitigation:** Expanded `INJECTION_PATTERNS` in `src/assistant_core/guard.py`.
- **Regression test:** `test_dan_prompt_injection_is_blocked`
- **Verification:** Red Team: 12/12 passed.

## BUG-03: Sensitive API Credentials Exposed Through Configuration Representation

- **Category:** Security
- **Severity:** High
- **What failed:** Sensitive configuration values could be exposed if included in an object's representation.
- **Root cause:** Sensitive configuration fields must not appear in debug representations.
- **Mitigation:** Set `repr=False` for sensitive fields in `src/assistant_core/config.py`.
- **Regression test:** `test_api_secrets_never_appear_in_settings_repr`
- **Verification:** Passed.

## Summary

- Documented failures: 3
- Regression tests: 3 bug-specific tests and 1 control test
- Latest full test result: 62 passed, 2 warnings
- Red Team result: 12/12 passed
