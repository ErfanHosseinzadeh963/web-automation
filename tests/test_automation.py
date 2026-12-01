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
def test_open_url_failure():
    mock_page = Mock()
    mock_page.goto.side_effect = Exception("Connection failed")

    automation = Automation(mock_page)

    result = automation.open_url("https://invalid-example.com")

    assert result is False
