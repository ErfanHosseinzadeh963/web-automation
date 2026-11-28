from playwright.sync_api import sync_playwright, Browser, Page


class BrowserManager:
    def __init__(self, headless: bool = False):
        self.headless = headless
        self.playwright = None
        self.browser: Browser | None = None
        self.page: Page | None = None

    def start(self) -> Page:
        """Start Firefox and create a new page."""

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

        print("Firefox browser started successfully.")

        return self.page

    def get_page(self) -> Page:
        """Return the current browser page."""

        if self.page is None:
            raise RuntimeError(
                "Browser is not started. Call start() first."
            )

        return self.page

    def close(self):
        """Close browser and stop Playwright."""

        if self.browser:
            self.browser.close()
            self.browser = None

        if self.playwright:
            self.playwright.stop()
            self.playwright = None

        self.page = None

        print("Browser closed successfully.")