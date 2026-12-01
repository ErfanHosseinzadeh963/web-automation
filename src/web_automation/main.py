from web_automation.browser import BrowserManager
from web_automation.automation import Automation
from web_automation.config import Config
from web_automation.logger import setup_logger


logger = setup_logger()


def main():
    browser = BrowserManager(
        headless=Config.BROWSER_HEADLESS
    )

    logger.info("Starting web automation project.")

    try:
        page = browser.start()

        automation = Automation(page)

        if automation.open_url(Config.BASE_URL):
            logger.info("Website opened successfully.")
        else:
            logger.error("Failed to open website.")
            return

        logger.info("Page Title: %s", automation.get_page_title())
        logger.info("Current URL: %s", automation.get_current_url())

        if automation.take_screenshot("homepage.png"):
            logger.info("Screenshot captured successfully.")
        else:
            logger.error("Failed to capture screenshot.")

        input("Press Enter to close the browser...")

    except Exception:
        logger.exception("An unexpected error occurred.")

    finally:
        browser.close()
        logger.info("Web automation project stopped.")


if __name__ == "__main__":
    main()