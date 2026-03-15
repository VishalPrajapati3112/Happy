def parse_intent(text: str):
    text = text.lower().strip()

    app_keywords = ["khol", "open", "start", "launch", "chala", "run"]
    search_keywords = ["search", "dhoondo", "find"]
    folder_keywords = ["folder", "directory"]
    website_keywords = ["website", "site", ".com", ".in", ".org"]

    if any(word in text for word in search_keywords):
        return {"type": "search", "target": text}

    if any(word in text for word in folder_keywords):
        return {"type": "folder", "target": text}

    if any(word in text for word in app_keywords):
        return {"type": "open", "target": text}

    if any(word in text for word in website_keywords):
        return {"type": "website", "target": text}

    common_chat = ["hello", "hi", "kaise", "kya", "samjhao", "help", "exam", "padhai"]
    if any(word in text for word in common_chat):
        return {"type": "chat", "target": text}

    return {"type": "open", "target": text}