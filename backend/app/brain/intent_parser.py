def parse_intent(text: str):
    text = text.lower().strip()

    if "ctrl s" in text or "save karo" in text:
        return {"type": "save"}

    if "enter dabao" in text or "press enter" in text or text == "enter":
        return {"type": "enter"}

    if "type" in text or "likho" in text or "write" in text:
        return {"type": "type"}

    search_keywords = ["search", "dhoondo", "find"]
    if any(word in text for word in search_keywords):
        return {"type": "search"}

    if "folder" in text or "directory" in text:
        return {"type": "folder"}

    if "website" in text or "site" in text or ".com" in text or ".in" in text or ".org" in text:
        return {"type": "website"}

    open_keywords = ["khol", "open", "start", "launch"]
    if any(word in text for word in open_keywords):
        return {"type": "open"}

    return {"type": "chat"}