import pygetwindow as gw


def get_active_window_title():
    try:
        window = gw.getActiveWindow()
        if window and window.title:
            return window.title.strip()
    except Exception:
        pass
    return ""


def detect_app_and_site_from_title(title: str):
    title_lower = title.lower()

    app = None
    site = None

    if "chrome" in title_lower:
        app = "chrome"
    elif "notepad" in title_lower:
        app = "notepad"
    elif "visual studio code" in title_lower or " - code" in title_lower:
        app = "vscode"
    elif "file explorer" in title_lower or "explorer" in title_lower:
        app = "explorer"
    elif "telegram" in title_lower:
        app = "telegram"

    if "youtube" in title_lower:
        site = "youtube"
    elif "github" in title_lower:
        site = "github"
    elif "google" in title_lower:
        site = "google"
    elif "gmail" in title_lower:
        site = "gmail"
    elif "leetcode" in title_lower:
        site = "leetcode"

    return app, site


def get_active_context():
    title = get_active_window_title()
    app, site = detect_app_and_site_from_title(title)

    return {
        "title": title,
        "app": app,
        "site": site,
    }