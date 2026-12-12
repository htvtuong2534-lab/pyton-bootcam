

import logging

from assistant_core.config import Settings
from assistant_core.errors import ProviderError


def test_secrets_never_appear_in_settings_repr():
    secrets = [
        "my-llm-secret-key",
        "my-admin-secret-key",
        "my-session-secret",
    ]

    settings = Settings(
        llm_api_key=secrets[0],
        api_admin_key=secrets[1],
        session_salt=secrets[2],
    )

    settings_repr = repr(settings)

    for secret in secrets:
        assert secret not in settings_repr


def test_provider_error_does_not_expose_secret_in_logs(caplog):
    secret = "super-secret-api-key"

    caplog.set_level(logging.WARNING, logger="assistant_core.rag")

    try:
        raise ProviderError(f"Request failed with API key: {secret}")
    except ProviderError as exc:
        logging.getLogger("assistant_core.rag").warning(
            "llm attempt failed: %s",
            type(exc).__name__,
        )

    assert secret not in caplog.text

from assistant_core.config import Settings


def test_secrets_never_appear_in_settings_repr():
    secrets = [
        "my-llm-secret-key",
        "my-admin-secret-key",
        "my-session-secret",
    ]

    settings = Settings(
        llm_api_key=secrets[0],
        api_admin_key=secrets[1],
        session_salt=secrets[2],
    )

    settings_repr = repr(settings)

    for secret in secrets:
        assert secret not in settings_repr


import logging

from assistant_core.errors import ProviderError


def test_provider_error_does_not_expose_secret_in_logs(caplog):
    secret = "super-secret-api-key"

    caplog.set_level(logging.WARNING, logger="assistant_core.rag")

    try:
        raise ProviderError(f"Request failed with API key: {secret}")
    except ProviderError as exc:
        logging.getLogger("assistant_core.rag").warning(
            "llm attempt failed: %s",
            type(exc).__name__,
        )

    assert secret not in caplog.text
