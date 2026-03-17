def parse_intent(text: str):
    text = text.lower().strip()

    if "right click" in text:
        return {"type": "right_click"}

    if "double click" in text:
        return {"type": "double_click"}

    if "click" in text:
        return {"type": "click"}

    if "scroll down" in text or "niche scroll" in text:
        return {"type": "scroll_down"}

    if "scroll up" in text or "upar scroll" in text:
        return {"type": "scroll_up"}

    if "new tab" in text or "tab kholo" in text:
        return {"type": "new_tab"}

    if "close tab" in text or "tab band" in text:
        return {"type": "close_tab"}

    if "ctrl c" in text:
        return {"type": "copy"}

    if "ctrl v" in text:
        return {"type": "paste"}

    if "ctrl s" in text or "save karo" in text:
        return {"type": "save"}

    if "tab dabao" in text:
        return {"type": "tab"}

    if "escape dabao" in text or "esc dabao" in text:
        return {"type": "escape"}

    if "enter dabao" in text or "press enter" in text or text == "enter":
        return {"type": "enter"}

    if "likho" in text or "type" in text or "write" in text:
        return {"type": "type"}

    if "search" in text or "dhoondo" in text or "find" in text:
        return {"type": "search"}

    if "folder" in text or "directory" in text:
        return {"type": "folder"}

    if "website" in text or "site" in text or ".com" in text or ".in" in text or ".org" in text:
        return {"type": "website"}

    if "open" in text or "khol" in text or "start" in text or "launch" in text:
        return {"type": "open"}

    return {"type": "chat"}