from pathlib import Path

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError


class Automation:
    def __init__(self, page: Page):
        self.page = page

    def open_url(self, url: str) -> bool:
        """Open a website."""

        try:
            self.page.goto(url, wait_until="domcontentloaded")
            print(f"Opened: {url}")
            return True

        except Exception as error:
            print(f"Failed to open URL: {error}")
            return False

    def click(self, selector: str) -> bool:
        """Click on an element."""

        try:
            self.page.locator(selector).click()
            print(f"Clicked: {selector}")
            return True

        except PlaywrightTimeoutError:
            print(f"Element not found or not clickable: {selector}")
            return False

        except Exception as error:
            print(f"Click failed: {error}")
            return False

    def fill(self, selector: str, value: str) -> bool:
        """Fill an input field."""

        try:
            self.page.locator(selector).fill(value)
            print(f"Filled: {selector}")
            return True

        except PlaywrightTimeoutError:
            print(f"Input not found: {selector}")
            return False

        except Exception as error:
            print(f"Fill failed: {error}")
            return False

    def get_page_title(self) -> str:
        """Get the current page title."""

        return self.page.title()

    def get_current_url(self) -> str:
        """Get the current page URL."""

        return self.page.url

    def take_screenshot(self, filename: str = "screenshot.png") -> bool:
        """Take a screenshot of the current page."""

        try:
            screenshot_path = Path("screenshots")
            screenshot_path.mkdir(exist_ok=True)

            self.page.screenshot(
                path=str(screenshot_path / filename),
                full_page=True
            )

            print(f"Screenshot saved: {filename}")
            return True

        except Exception as error:
            print(f"Screenshot failed: {error}")
            return False