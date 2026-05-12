from playwright.sync_api import sync_playwright
import os

def run_test(page):
    file_path = "file://" + os.path.abspath("index.html")
    page.goto(file_path)
    page.wait_for_timeout(500)

    # 1. Test Simple Mode (Copper, 230V)
    page.fill("#power", "10")
    page.fill("#length", "50")
    page.select_option("#voltage", "230")
    page.click("button:has-text('Calculează')")
    page.wait_for_timeout(1000)

    current = page.inner_text("#current")
    section = page.inner_text("#section")
    print(f"Simple Mode (10kW, 230V): Current={current}, Section={section}")
    page.screenshot(path="screenshots/test_simple.png")

    # 2. Test Advanced Mode (Aluminum, 400V, Tub)
    page.click("button[data-mode='advanced']")
    page.wait_for_timeout(500)

    page.select_option("#conductor", "aluminum")
    page.select_option("#installation", "tub")
    page.select_option("#voltage", "400")
    page.fill("#power", "20") # 20kW on 400V

    page.click("button:has-text('Calculează')")
    page.wait_for_timeout(1000)

    cable_type = page.inner_text("#cable-type")
    print(f"Advanced Mode (20kW, 400V, Al, Tub): Cable={cable_type}")
    page.screenshot(path="screenshots/test_advanced_al.png")

    # 3. Test High Current Warning
    page.fill("#power", "500") # Extremely high power
    page.click("button:has-text('Calculează')")
    page.wait_for_timeout(1000)

    # We expect an error message in the results
    warning_text = page.inner_text("#results .error-warning")
    print(f"High Power Warning: {warning_text[:100]}...")
    page.screenshot(path="screenshots/test_error.png")

    # 4. Test PE Section (for s > 35)
    page.fill("#power", "100")
    page.select_option("#conductor", "copper")
    page.click("button:has-text('Calculează')")
    page.wait_for_timeout(1000)

    cable_type_pe = page.inner_text("#cable-type")
    print(f"PE Section Test (100kW): Cable={cable_type_pe}")
    page.screenshot(path="screenshots/test_pe.png")

if __name__ == "__main__":
    os.makedirs("screenshots", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        try:
            run_test(page)
        finally:
            context.close()
            browser.close()
