import pyautogui
import time

pyautogui.PAUSE = 0.3

def extract_text_to_type(text: str):
    cleaned = text

    removable_phrases = [
        "type", "likho", "write",
        "type karo", "likh do", "write down"
    ]

    for phrase in removable_phrases:
        cleaned = cleaned.lower().replace(phrase, "")

    return cleaned.strip()

def type_text(text):
    content = extract_text_to_type(text)

    if not content:
        return False, "No text to type"

    time.sleep(1.0)
    pyautogui.write(content, interval=0.05)
    return True, f"Typed: {content}"

def press_enter():
    time.sleep(0.5)
    pyautogui.press("enter")
    return True, "Pressed Enter"

def press_ctrl_s():
    time.sleep(0.5)
    pyautogui.hotkey("ctrl", "s")
    return True, "Pressed Ctrl + S"

def press_shortcut(keys: list[str]):
    if not keys:
        return False, "No shortcut keys provided"

    time.sleep(0.5)
    pyautogui.hotkey(*keys)
    return True, f"Pressed {' + '.join(keys)}"