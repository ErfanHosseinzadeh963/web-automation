from web_automation.browser import BrowserManager
from web_automation.automation import Automation
from web_automation.config import Config


def main():
    browser = BrowserManager(
        headless=Config.BROWSER_HEADLESS
    )

    try:
        # Start browser
        page = browser.start()

        # Initialize automation
        automation = Automation(page)

        # Open website
        automation.open_url(Config.BASE_URL)

        # Get page information
        print("Page Title:", automation.get_page_title())
        print("Current URL:", automation.get_current_url())

        # Take screenshot
        automation.take_screenshot("homepage.png")

        input("Press Enter to close the browser...")

    except Exception as error:
        print(f"Automation error: {error}")


    finally:
        # Close browser
        browser.close()


if __name__ == "__main__":
    main()