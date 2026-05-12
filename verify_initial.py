from playwright.sync_api import sync_playwright
import os

def run_cuj(page):
    # Use the absolute path to the file
    file_path = "file://" + os.path.abspath("index.html")
    page.goto(file_path)
    page.wait_for_timeout(1000)

    # Test Simple Mode
    page.fill("#power", "10")
    page.fill("#length", "50")
    page.select_option("#voltage", "220")
    page.click("button:has-text('Calculează')")
    page.wait_for_timeout(1000)

    # Take screenshot of results
    page.screenshot(path="/home/jules/verification/screenshots/simple_mode.png")

    # Test Advanced Mode
    page.click("button:has-text('Avansat')")
    page.wait_for_timeout(500)

    # Expand a section
    page.click("text=Parametri Electrici")
    page.wait_for_timeout(500)

    page.fill("#power-factor", "0.9")
    page.click("button:has-text('Calculează')")
    page.wait_for_timeout(1000)

    page.screenshot(path="/home/jules/verification/screenshots/advanced_mode.png")

if __name__ == "__main__":
    os.makedirs("/home/jules/verification/screenshots", exist_ok=True)
    os.makedirs("/home/jules/verification/videos", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            record_video_dir="/home/jules/verification/videos"
        )
        page = context.new_page()
        try:
            run_cuj(page)
        finally:
            context.close()
            browser.close()
