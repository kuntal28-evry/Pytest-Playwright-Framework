from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.google.com")
    page.fill("//textarea[@id='APjFqb']", "Playwright")
    page.press("//textarea[@id='APjFqb']", "Enter")
    print(page.title())
    browser.close()
