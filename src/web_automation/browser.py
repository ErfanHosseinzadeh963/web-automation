from playwright.sync_api import sync_playwright, Browser, Page

from web_automation.logger import setup_logger


logger = setup_logger()


class BrowserManager:
    def __init__(self, headless: bool = False):
        self.headless = headless
        self.playwright = None
        self.browser: Browser | None = None
        self.page: Page | None = None

    def start(self) -> Page:
        """Start Firefox and create a new page."""

        logger.info("Starting Firefox browser...")

        try:
            self.playwright = sync_playwright().start()

            self.browser = self.playwright.firefox.launch(
                headless=self.headless
            )

            self.page = self.browser.new_page(
                viewport={
                    "width": 1366,
                    "height": 768
                }
            )

            logger.info("Firefox browser started successfully.")

            return self.page

        except Exception:
            logger.exception("Failed to start Firefox browser.")
            raise

    def get_page(self) -> Page:
        """Return the current browser page."""

        if self.page is None:
            logger.error("Browser is not started.")
            raise RuntimeError(
                "Browser is not started. Call start() first."
            )

        return self.page

    def close(self):
        """Close browser and stop Playwright."""

        logger.info("Closing browser...")

        if self.browser:
            self.browser.close()
            self.browser = None

        if self.playwright:
            self.playwright.stop()
            self.playwright = None

        self.page = None

        logger.info("Browser closed successfully.")