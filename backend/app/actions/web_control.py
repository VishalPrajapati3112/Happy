import webbrowser
import urllib.parse

KNOWN_SITES = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "gmail": "https://mail.google.com",
    "github": "https://github.com",
    "leetcode": "https://leetcode.com",
    "linkedin": "https://www.linkedin.com",
    "chatgpt": "https://chatgpt.com",
    "geeksforgeeks": "https://www.geeksforgeeks.org",
    "telegram": "https://web.telegram.org",
    "spotify": "https://open.spotify.com",
    "notion": "https://www.notion.so",
    "whatsapp": "https://web.whatsapp.com",
    "instagram": "https://www.instagram.com",
    "facebook": "https://www.facebook.com",
    "twitter": "https://x.com",
}

def extract_target_name(text: str):
    cleaned = text.lower().strip()

    words_to_remove = [
        "open", "khol", "khol do", "start", "launch", "run",
        "website", "site", "app", "please", "jarvis"
    ]

    for word in words_to_remove:
        cleaned = cleaned.replace(word, "")

    return cleaned.strip()

def open_website(site_text: str):
    site_name = extract_target_name(site_text)

    for key, url in KNOWN_SITES.items():
        if key in site_name:
            webbrowser.open(url)
            return True, f"Opening {key} website"

    guessed = site_name.replace(" ", "")
    if guessed:
        webbrowser.open(f"https://www.{guessed}.com")
        return True, f"Opening {guessed} website"

    return False, "Could not identify website"

def search_web(query_text: str):
    cleaned = query_text.lower()

    for word in ["search", "dhoondo", "find", "google par", "search karo"]:
        cleaned = cleaned.replace(word, "")

    cleaned = cleaned.strip()

    if not cleaned:
        return False, "No search query found"

    encoded = urllib.parse.quote(cleaned)
    webbrowser.open(f"https://www.google.com/search?q={encoded}")
    return True, f"Searching for {cleaned}"