import os

import pytest
from selenium import webdriver


@pytest.fixture
def base_url():
    return os.getenv("SAUCEDEMO_URL", "https://www.saucedemo.com/").rstrip("/") + "/"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS", "true").lower() not in ("false", "0", "no"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")
    options.add_argument("--disable-gpu")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(0)
    yield browser
    browser.quit()
