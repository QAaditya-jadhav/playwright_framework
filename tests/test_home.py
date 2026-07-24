from playwright.sync_api import sync_playwright,expect
import pytest

# def test_validatingTheUIOfHomescreen():                #Traditional Method
#     with sync_playwright() as p:
#         browser= p.chromium.launch(headless=False)
#         context= browser.new_context()
#         page=context.new_page()
#         page.goto("https://www.amazon.in/")
#         page.wait_for_selector("#twotabsearchtextbox",state='visible')
#         expect(page.get_by_placeholder("Search Amazon.in")).to_be_visible()
#         expect(page.get_by_text("Account & Lists")).to_be_visible()


# Now using default fixture for first three lines which is Page which would be like:

# def Page():
#     with sync_playwright() as p:
#         browser=p.chromium.launch(headless=False)
#         context=browser.new_context()
#         page=context.new_page()
    
#Using above Page fixture:

@pytest.mark.test1
def test_homeUI(page):
    page.goto("https://www.amazon.in/")
    page.wait_for_selector("#twotabsearchtextbox",state='visible')
    expect(page.get_by_placeholder("Search Amazon.in")).to_be_visible()
    expect(page.get_by_text("Account & Lists")).to_be_visible()

def validatinCart(page):
    page.goto("https://www.amazon.in/")
    page.wait_for_selector("#twotabsearchtextbox",state='visible')
    expect(page.locator("#nav-cart-text-container")).to_be_visible





   























