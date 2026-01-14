from playwright.sync_api import sync_playwright

def verify_poster_generator():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        print("Loading page...")
        # Load the local HTML file
        page.goto("file:///app/index.html")

        print("Clicking preview button...")
        # Wait for preview button and click it
        page.wait_for_selector("#previewBtn")
        page.click("#previewBtn")

        print("Waiting for download button...")
        # Wait for download button to appear (it is initially hidden)
        page.wait_for_selector("#downloadBtn", state="visible")

        # Check text content of download button
        download_btn_text = page.inner_text("#downloadBtn")
        print(f"Download button text: '{download_btn_text}'")

        if download_btn_text.strip() == "Скачать PNG (1166×823)":
            print("Verification passed: Button text is correct.")
        else:
            print(f"Verification failed: Button text is '{download_btn_text}'")

        # Take screenshot
        page.screenshot(path="verification/verification.png")
        print("Screenshot saved to verification/verification.png")

        browser.close()

if __name__ == "__main__":
    verify_poster_generator()
