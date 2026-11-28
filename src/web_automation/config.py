import os

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    # Browser settings
    BROWSER_HEADLESS = os.getenv("BROWSER_HEADLESS", "False").lower() == "true"

    # Website settings
    BASE_URL = os.getenv("BASE_URL", "https://example.com")

    # Authentication settings
    WEB_USERNAME = os.getenv("WEB_USERNAME")
    WEB_PASSWORD = os.getenv("WEB_PASSWORD")

    # Screenshot settings
    SCREENSHOT_DIR = os.getenv("SCREENSHOT_DIR", "screenshots")

    # Logging settings
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")