# Web Automation

A modular web automation project built with **Python, Playwright, Firefox, and Poetry**.

The project provides a foundation for browser automation, including website navigation, page information extraction, screenshots, and authentication workflows.

**Languages:** [English](README.md) | [فارسی](README.fa.md)

---

## Project Preview

![Web Automation Preview](screenshots/homepage.png)


## Features

- Launch and manage Firefox using Playwright.
- Navigate to websites.
- Retrieve page titles and current URLs.
- Interact with web elements using CSS selectors.
- Fill out input fields and click buttons.
- Capture full-page screenshots.
- Load configuration from environment variables.
- Keep browser management and automation logic in separate modules.
- Authentication module for login and logout workflows (under development).

## Tech Stack

- Python 3.11+
- Playwright
- Firefox
- Poetry
- python-dotenv

## Project Structure

```text
web-automation/
├── logs/
├── screenshots/
├── src/
│   └── web_automation/
│       ├── __init__.py
│       ├── auth.py
│       ├── automation.py
│       ├── browser.py
│       ├── config.py
│       └── main.py
├── tests/
├── .gitignore
├── poetry.lock
├── pyproject.toml
├── README.md
└── README.fa.md
```

## Requirements

Before getting started, make sure you have installed:

- Python 3.11 or newer
- Poetry
- Git

## Installation

Clone the repository:

```bash
git clone https://github.com/ErfanHosseinzadeh963/web-automation.git
cd web-automation
```

Install dependencies:

```bash
poetry install
```

Install the Firefox browser required by Playwright:

```bash
poetry run playwright install firefox
```

## Configuration

The project uses environment variables for configuration.

Create a `.env` file in the project root:

```env
BROWSER_HEADLESS=False
BASE_URL=https://example.com
WEB_USERNAME=
WEB_PASSWORD=
SCREENSHOT_DIR=screenshots
LOG_LEVEL=INFO
```

**Important:** Never commit your actual `.env` file or credentials to GitHub.

## Run the Project

Execute the application with:

```bash
poetry run python -m web_automation.main
```

The current example workflow:

1. Launches Firefox.
2. Opens the configured website.
3. Retrieves the page title.
4. Retrieves the current URL.
5. Saves a full-page screenshot.
6. Closes the browser.

## Screenshot

The application saves screenshots in the `screenshots/` directory.

The screenshot directory is intended for generated output and is excluded from Git.

## Development Status

This project is under active development.

Planned improvements include:

- More robust authentication workflows.
- Automated tests with Pytest.
- Better logging and error handling.
- Additional browser interaction methods.
- Support for more complex automation scenarios.

## Security

Use this project only on websites and accounts you are authorized to access.

Store credentials in environment variables and never expose passwords, tokens, or other secrets in source code or public repositories.

## License

No license has been selected yet.
