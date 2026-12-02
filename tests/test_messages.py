"""Technical messages: every language present, same placeholders."""

from __future__ import annotations

import re

import pytest

from custom_components.xiaomi_x20_max.messages import MESSAGES, text


def placeholders(message: str) -> set[str]:
    return set(re.findall(r"{(\w+)}", message)) | set(re.findall(r"%[.\d]*[sd f]", message))


@pytest.mark.parametrize("key", sorted(MESSAGES))
def test_three_languages_with_the_same_placeholders(key: str) -> None:
    english, polish, french = MESSAGES[key]
    assert english and polish and french
    assert placeholders(english) == placeholders(polish) == placeholders(french)


def test_language_choice() -> None:
    assert text("fr", "cloud_http", status=500) == "Le cloud Xiaomi a renvoyé HTTP 500"
    assert text("pl", "cloud_http", status=500) == "Xiaomi Cloud zwróciło HTTP 500"
    assert text("en", "cloud_http", status=500) == "Xiaomi Cloud returned HTTP 500"
    assert text("de", "cloud_http", status=500) == "Xiaomi Cloud returned HTTP 500"


def test_log_lines_keep_their_placeholders() -> None:
    assert text("fr", "log_oauth_not_ready") == "L'OAuth du X20 Max n'est pas prêt : %s"
