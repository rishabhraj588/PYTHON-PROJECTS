
import sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException


def take_screenshot(url):
    options = Options()

    # Run Chrome in headless mode
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1920,1080")

    driver = None

    try:
        # Start Chrome browser
        driver = webdriver.Chrome(options=options)

        # Open the website
        driver.get(url)

        # Get full webpage dimensions
        page_width = driver.execute_script(
            "return document.documentElement.scrollWidth"
        )

        page_height = driver.execute_script(
            "return document.documentElement.scrollHeight"
        )

        # Set browser window size to webpage dimensions
        driver.set_window_size(page_width, page_height)

        # Take screenshot
        screenshot_file = "screenshot.png"
        driver.save_screenshot(screenshot_file)

        print("SUCCESS")
        print(f"Screenshot saved as: {screenshot_file}")

    except WebDriverException as error:
        print(f"Browser error: {error}")

    finally:
        # Always close the browser
        if driver:
            driver.quit()


if __name__ == "__main__":

    # Check command-line arguments
    if len(sys.argv) != 2:
        print(f"Usage: python {sys.argv[0]} URL")
        sys.exit(1)

    url = sys.argv[1]

    # Validate URL
    if not url.startswith(("http://", "https://")):
        print("Please enter a valid URL starting with http:// or https://")
        sys.exit(1)

    take_screenshot(url)
