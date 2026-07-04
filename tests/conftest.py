# naver_tv_uploader/tests/conftest.py
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))

import pytest
from playwright.sync_api import sync_playwright

FIXTURES_DIR = pathlib.Path(__file__).parent / "fixtures"


@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        pg = browser.new_page()
        yield pg
        browser.close()


@pytest.fixture
def studio_page(page):
    page.goto(f"file://{FIXTURES_DIR / 'studio.html'}")
    return page


@pytest.fixture
def logged_out_studio_page(page):
    page.goto(f"file://{FIXTURES_DIR / 'studio.html'}?loggedout=1")
    return page
