from playwright.sync_api import sync_playwright

playwright_instance = None
browser = None
page = None


def ensure_browser():
    global playwright_instance, browser, page

    if page is not None:
        return True, "Browser already running"

    try:
        playwright_instance = sync_playwright().start()
        browser = playwright_instance.chromium.launch(headless=False)
        page = browser.new_page()
        page.set_default_timeout(5000)
        return True, "Browser started"
    except Exception as e:
        return False, f"Browser start error: {str(e)}"


def open_youtube():
    global page

    ok, msg = ensure_browser()
    if not ok:
        return False, msg

    try:
        page.goto("https://www.youtube.com", wait_until="domcontentloaded", timeout=8000)
        return True, "Opening YouTube"
    except Exception as e:
        return False, f"YouTube open failed: {str(e)}"


def youtube_search(command: str):
    global page

    ok, msg = ensure_browser()
    if not ok:
        return False, msg

    try:
        query = command.lower()
        removable = [
            "youtube pe search karo",
            "youtube par search karo",
            "youtube search karo",
            "youtube search",
            "search karo",
            "search",
        ]
        for item in removable:
            query = query.replace(item, "")
        query = query.strip()

        if not query:
            return False, "No YouTube search query found"

        page.goto("https://www.youtube.com", wait_until="domcontentloaded", timeout=8000)
        page.wait_for_selector("input#search", timeout=5000)
        page.fill("input#search", query)
        page.press("input#search", "Enter")
        return True, f"Searching YouTube for {query}"
    except Exception as e:
        return False, f"YouTube search failed: {str(e)}"


def play_first_video():
    global page

    if page is None:
        return False, "Browser not started"

    try:
        page.wait_for_selector("ytd-video-renderer a#thumbnail", timeout=5000)
        page.click("ytd-video-renderer a#thumbnail")
        return True, "Playing first video"
    except Exception as e:
        return False, f"Could not play first video: {str(e)}"