import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

SCREENSHOTS_DIR = os.path.join(os.path.dirname(__file__), "screenshots")
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)


@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )

    # Selenium 4.6+ descarga chromedriver automáticamente sin webdriver-manager
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    driver.maximize_window()

    yield driver
    driver.quit()


def take_screenshot(driver, name: str) -> str:
    filename = os.path.join(SCREENSHOTS_DIR, f"{name}.png")
    driver.save_screenshot(filename)
    print(f"\n📸 Screenshot guardado: {filename}")
    return filename