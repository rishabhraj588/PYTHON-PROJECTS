
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait

import requests as rq
import os
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import mimetypes


# Output folder
output = "output"


# Open website using Selenium
def get_url(path, url):

    options = Options()
    options.add_argument("--start-maximized")

    service = Service(path)
    driver = webdriver.Chrome(service=service, options=options)

    try:
        driver.get(url)

        print("Loading website...")

        # Wait until page is loaded
        WebDriverWait(driver, 30).until(
            lambda d: d.execute_script(
                "return document.readyState"
            ) == "complete"
        )

        # Get page HTML
        res = driver.execute_script(
            "return document.documentElement.outerHTML"
        )

        return res

    finally:
        driver.quit()


# Extract image links
def get_img_links(res, url):

    soup = BeautifulSoup(res, "html.parser")

    imglinks = []

    for img in soup.find_all("img"):

        # Support normal and lazy-loaded images
        img_link = (
            img.get("src")
            or img.get("data-src")
            or img.get("data-lazy-src")
        )

        if img_link and not img_link.startswith("data:"):

            # Convert relative URL to absolute URL
            img_link = urljoin(url, img_link)

            imglinks.append(img_link)

    # Remove duplicate URLs
    return list(dict.fromkeys(imglinks))


# Download images
def download_img(img_link, index):

    try:

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = rq.get(
            img_link,
            headers=headers,
            timeout=20,
            stream=True
        )

        response.raise_for_status()

        # Determine image extension
        content_type = response.headers.get(
            "Content-Type", ""
        ).split(";")[0]

        extension = mimetypes.guess_extension(content_type)

        if extension not in [
            ".jpg", ".jpeg", ".png", ".gif", ".webp"
        ]:
            extension = os.path.splitext(
                urlparse(img_link).path
            )[1].lower()

        if extension not in [
            ".jpg", ".jpeg", ".png", ".gif", ".webp"
        ]:
            extension = ".jpg"

        # Save image
        file_path = os.path.join(
            output,
            str(index + 1) + extension
        )

        with open(file_path, "wb") as f:
            for chunk in response.iter_content(8192):
                if chunk:
                    f.write(chunk)

        print(f"Downloaded: {file_path}")

    except rq.RequestException as error:

        print(f"Failed to download {img_link}: {error}")


# Main program
if __name__ == "__main__":

    path = input("Enter ChromeDriver Path: ").strip()
    url = input("Enter Website URL: ").strip()

    # Validate URL
    if not url.startswith(("http://", "https://")):
        print("Please enter a valid website URL.")
        exit(1)

    # Create output folder
    os.makedirs(output, exist_ok=True)

    # Get website HTML
    result = get_url(path, url)

    # Extract image links
    img_links = get_img_links(result, url)

    print(f"\nTotal images found: {len(img_links)}")

    # Download images
    for index, img_link in enumerate(img_links):

        print(f"Downloading image {index + 1}...")

        download_img(img_link, index)

    print("\nDownload Complete!")
