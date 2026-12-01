import pytest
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
def test_get_page_title():
    mock_page = Mock()
    mock_page.title.return_value = "Example Domain"

    automation = Automation(mock_page)

    result = automation.get_page_title()

    assert result == "Example Domain"
    mock_page.title.assert_called_once()
def test_get_current_url():
    mock_page = Mock()
    mock_page.url = "https://example.com/"

    automation = Automation(mock_page)

    result = automation.get_current_url()

    assert result == "https://example.com/"
def test_take_screenshot_success(tmp_path):
    mock_page = Mock()
    automation = Automation(mock_page)

    result = automation.take_screenshot("test.png")

    mock_page.screenshot.assert_called_once_with(
        path="screenshots/test.png",
        full_page=True,
    )

    assert result is True
def test_click_success():
    mock_page = Mock()
    automation = Automation(mock_page)

    result = automation.click("#login-button")

    mock_page.locator.assert_called_once_with("#login-button")
    mock_page.locator.return_value.click.assert_called_once()

    assert result is True


def test_click_failure():
    mock_page = Mock()
    mock_page.locator.return_value.click.side_effect = Exception("Click failed")

    automation = Automation(mock_page)

    result = automation.click("#login-button")

    assert result is False
def test_fill_success():
    mock_page = Mock()
    automation = Automation(mock_page)

    result = automation.fill("#username", "test_user")

    mock_page.locator.assert_called_once_with("#username")
    mock_page.locator.return_value.fill.assert_called_once_with("test_user")

    assert result is True


def test_fill_failure():
    mock_page = Mock()
    mock_page.locator.return_value.fill.side_effect = Exception("Fill failed")

    automation = Automation(mock_page)

    result = automation.fill("#username", "test_user")

    assert result is False
def test_take_screenshot_failure():
    mock_page = Mock()
    mock_page.screenshot.side_effect = Exception("Screenshot failed")

    automation = Automation(mock_page)

    result = automation.take_screenshot("test.png")

    assert result is False
def test_get_page_title_failure():
    mock_page = Mock()
    mock_page.title.side_effect = Exception("Title retrieval failed")

    automation = Automation(mock_page)

    with pytest.raises(Exception, match="Title retrieval failed"):
        automation.get_page_title()
def test_get_current_url_failure():
    mock_page = Mock()

    type(mock_page).url = property(
        lambda self: (_ for _ in ()).throw(
            Exception("URL retrieval failed")
        )
    )

    automation = Automation(mock_page)

    with pytest.raises(Exception, match="URL retrieval failed"):
        automation.get_current_url()
