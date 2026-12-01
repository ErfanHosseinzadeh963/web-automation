from unittest.mock import Mock

from web_automation.automation import Automation


def test_open_url_success():
    mock_page = Mock()
    automation = Automation(mock_page)

    result = automation.open_url("https://example.com")

    mock_page.goto.assert_called_once_with(
        "https://example.com",
        wait_until="domcontentloaded",
    )

    assert result is True
