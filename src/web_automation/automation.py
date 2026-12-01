from pathlib import Path

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError

from web_automation.logger import setup_logger


logger = setup_logger()


class Automation:
    def __init__(self, page: Page):
        self.page = page

    def open_url(self, url: str) -> bool:
        """Open a website."""

        try:
            self.page.goto(url, wait_until="domcontentloaded")
            logger.info("Opened: %s", url)
            return True

        except Exception:
            logger.exception("Failed to open URL: %s", url)
            return False

    def click(self, selector: str) -> bool:
        """Click on an element."""

        try:
            self.page.locator(selector).click()
            logger.info("Clicked: %s", selector)
            return True

        except PlaywrightTimeoutError:
            logger.warning("Element not found or not clickable: %s", selector)
            return False

        except Exception:
            logger.exception("Click failed: %s", selector)
            return False

    def fill(self, selector: str, value: str) -> bool:
        """Fill an input field."""

        try:
            self.page.locator(selector).fill(value)
            logger.info("Filled input: %s", selector)
            return True

        except PlaywrightTimeoutError:
            logger.warning("Input not found: %s", selector)
            return False

        except Exception:
            logger.exception("Fill failed: %s", selector)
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
            screenshot_path.mkdir(parents=True, exist_ok=True)

            self.page.screenshot(
                path=str(screenshot_path / filename),
                full_page=True
            )

            logger.info("Screenshot saved: %s", filename)
            return True

        except Exception:
            logger.exception("Screenshot failed: %s", filename)
            return False