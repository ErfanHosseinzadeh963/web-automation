from playwright.sync_api import sync_playwright


def main():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)

        page = browser.new_page()
        page.goto("https://www.google.com")

        print("Page title:", page.title())

        input("برای بستن مرورگر Enter بزنید...")

        browser.close()


if __name__ == "__main__":
    main()
