import pyautogui
import time

pyautogui.PAUSE = 0.3


def type_text(text):
    cleaned = text.lower()

    for word in ["type", "likho", "write", "likh do"]:
        cleaned = cleaned.replace(word, "")

    cleaned = cleaned.strip()

    if not cleaned:
        return False, "No text to type"

    time.sleep(0.5)
    pyautogui.write(cleaned, interval=0.05)
    return True, f"Typed: {cleaned}"


def press_enter():
    pyautogui.press("enter")
    return True, "Pressed Enter"


def press_tab():
    pyautogui.press("tab")
    return True, "Pressed Tab"


def press_escape():
    pyautogui.press("esc")
    return True, "Pressed Escape"


def press_ctrl_s():
    pyautogui.hotkey("ctrl", "s")
    return True, "Pressed Ctrl + S"


def press_ctrl_c():
    pyautogui.hotkey("ctrl", "c")
    return True, "Copied"


def press_ctrl_v():
    pyautogui.hotkey("ctrl", "v")
    return True, "Pasted"


def new_tab():
    pyautogui.hotkey("ctrl", "t")
    return True, "New tab opened"


def close_tab():
    pyautogui.hotkey("ctrl", "w")
    return True, "Tab closed"


def scroll_down():
    pyautogui.scroll(-500)
    return True, "Scrolled down"


def scroll_up():
    pyautogui.scroll(500)
    return True, "Scrolled up"


def left_click():
    pyautogui.click()
    return True, "Clicked"


def right_click():
    pyautogui.rightClick()
    return True, "Right click"


def double_click():
    pyautogui.doubleClick()
    return True, "Double clicked"