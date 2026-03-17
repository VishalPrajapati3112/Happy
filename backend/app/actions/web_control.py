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


# -------------------------------
# CLEAN TARGET NAME
# -------------------------------
def extract_target_name(text: str):
    cleaned = text.lower().strip()

    words_to_remove = [
        "open", "khol", "khol do", "start", "launch", "run",
        "website", "site", "app", "please", "jarvis"
    ]

    for word in words_to_remove:
        cleaned = cleaned.replace(word, "")

    return cleaned.strip()


# -------------------------------
# OPEN WEBSITE
# -------------------------------
def open_website(site_text: str):
    site_name = extract_target_name(site_text)

    for key, url in KNOWN_SITES.items():
        if key in site_name:
            webbrowser.open(url)
            return True, f"Opening {key} website", key

    # fallback → google search
    webbrowser.open(f"https://www.google.com/search?q={site_name}")
    return True, f"Searching Google for {site_name}", "google"


# -------------------------------
# CLEAN SEARCH QUERY
# -------------------------------
def extract_search_query(query_text: str):
    cleaned = query_text.lower().strip()

    removable_phrases = [
        "search karo",
        "search",
        "dhoondo",
        "find",
        "google par",
        "google pe",
        "youtube par",
        "youtube pe",
        "github par",
        "github pe",
        "open",
        "khol do",
        "khol",
        "kholo",
        "khojo"
        "start",
        "launch",
        "website",
        "site",
        "app",
        "jarvis",
        "please",
        "google",
        "youtube",
        "github",
    ]

    for phrase in removable_phrases:
        cleaned = cleaned.replace(phrase, " ")

    cleaned = " ".join(cleaned.split())
    return cleaned.strip()


# -------------------------------
# SMART SEARCH ENGINE
# -------------------------------
def search_web(query_text: str, context_site: str | None = None):
    cleaned = extract_search_query(query_text)

    if not cleaned:
        return False, "No search query found"

    encoded = urllib.parse.quote(cleaned)

    if context_site == "youtube":
        webbrowser.open(f"https://www.youtube.com/results?search_query={encoded}")
        return True, f"Searching YouTube for {cleaned}"

    if context_site == "github":
        webbrowser.open(f"https://github.com/search?q={encoded}&type=repositories")
        return True, f"Searching GitHub for {cleaned}"

    if context_site == "google":
        webbrowser.open(f"https://www.google.com/search?q={encoded}")
        return True, f"Searching Google for {cleaned}"

    if "youtube" in query_text.lower():
        webbrowser.open(f"https://www.youtube.com/results?search_query={encoded}")
        return True, f"Searching YouTube for {cleaned}"

    if "github" in query_text.lower():
        webbrowser.open(f"https://github.com/search?q={encoded}&type=repositories")
        return True, f"Searching GitHub for {cleaned}"

    webbrowser.open(f"https://www.google.com/search?q={encoded}")
    return True, f"Searching Google for {cleaned}"