from playwright.sync_api import sync_playwright
import pytest

from config import BASE_URL
@pytest.fixture(scope="session")
def page(request):
    p = sync_playwright().start()
    browser=p.chromium.launch(headless=False)
    context = browser.new_context(ignore_https_errors=True)
    page = context.new_page()

    page.goto(BASE_URL, wait_until="commit", timeout=60000)
    page.wait_for_load_state("domcontentloaded", timeout=60000)
    
    
    yield page

    context.close()
    browser.close()
    p.stop()