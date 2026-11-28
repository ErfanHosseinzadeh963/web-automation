import os

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError


class AuthManager:
    def __init__(self, page: Page):
        self.page = page

    def login(
        self,
        login_url: str,
        username_selector: str,
        password_selector: str,
        submit_selector: str,
    ) -> bool:
        """
        ورود به سایت با استفاده از نام کاربری و رمز عبور.
        """

        username = os.getenv("WEB_USERNAME")
        password = os.getenv("WEB_PASSWORD")

        if not username or not password:
            raise ValueError(
                "WEB_USERNAME and WEB_PASSWORD must be set."
            )

        try:
            self.page.goto(login_url)

            self.page.locator(username_selector).fill(username)
            self.page.locator(password_selector).fill(password)

            self.page.locator(submit_selector).click()

            return True

        except PlaywrightTimeoutError:
            print("Login timed out.")
            return False

        except Exception as error:
            print(f"Login failed: {error}")
            return False

    def logout(self, logout_selector: str) -> bool:
        """
        خروج از حساب کاربری.
        """

        try:
            self.page.locator(logout_selector).click()
            return True

        except PlaywrightTimeoutError:
            print("Logout timed out.")
            return False

        except Exception as error:
            print(f"Logout failed: {error}")
            return False