
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

selector = r"""body > div.bg-cbLightGrayish.dark\:bg-cbBkgDark.wb\:max-w-5xl.wb\:mx-auto.wb\:mt-2.wb\:mb-40.page-wrapper > main > div.wb\:h-\[164px\].my-2 > div.carousal-list.w-full.relative.overflow-scroll.cbNoScrollbar.wb\:overflow-hidden > div > div:nth-child(1) > div > div > div > a > div.flex.flex-col.gap-3.my-2 > div:nth-child(2) > span"""

with sync_playwright() as p:
    browser = p.chromium.launch(
    headless=False,
    channel="msedge"
)

    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/")

    try:
        page.wait_for_selector(selector, timeout=15000)

        score = page.locator(selector).first.inner_text()

        print("LIVE CRICKET SCORE")
        print("------------------")
        print(score)

        page.screenshot(path="score.png", full_page=True)
        page.screenshot(path="score_viewport.png")
        print("Full-page screenshot saved as score.png")
        print("Viewport screenshot saved as score_viewport.png")

    except PlaywrightTimeoutError:
        page.screenshot(path="headless_debug.png", full_page=True)
        print("No live score element found.")
        print("Diagnostic screenshot saved.")

    input("Press Enter to close the browser...")
    browser.close()
