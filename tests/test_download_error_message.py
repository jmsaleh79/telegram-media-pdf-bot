import pytest

from bot import localized_media_error
from locales import get_text


@pytest.mark.parametrize("language", ["ar", "ru", "en"])
def test_media_download_failures_use_generic_localized_message(language):
    assert localized_media_error(language) == get_text(language, "download_failed")


def test_generic_failure_message_does_not_include_error_details():
    message = localized_media_error("en")

    assert "YouTube" not in message
    assert "format" not in message
    assert "bot" not in message
