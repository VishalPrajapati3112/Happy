import pyautogui
import time

pyautogui.PAUSE = 0.25
pyautogui.FAILSAFE = True


def get_mouse_position():
    x, y = pyautogui.position()
    return True, f"Mouse position is {x}, {y}"


def move_mouse_to(x: int, y: int):
    pyautogui.moveTo(x, y, duration=0.25)
    return True, f"Moved mouse to {x}, {y}"


def click_at(x: int, y: int):
    pyautogui.click(x=x, y=y)
    return True, f"Clicked at {x}, {y}"


def double_click_at(x: int, y: int):
    pyautogui.doubleClick(x=x, y=y)
    return True, f"Double clicked at {x}, {y}"


def right_click_at(x: int, y: int):
    pyautogui.rightClick(x=x, y=y)
    return True, f"Right clicked at {x}, {y}"


def drag_mouse_to(x: int, y: int):
    pyautogui.dragTo(x, y, duration=0.4, button="left")
    return True, f"Dragged mouse to {x}, {y}"


def scroll_amount(amount: int):
    pyautogui.scroll(amount)
    direction = "up" if amount > 0 else "down"
    return True, f"Scrolled {direction} by {abs(amount)}"