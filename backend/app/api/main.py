import cmd
import time

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.actions.input_control import (
    type_text,
    press_enter,
    press_ctrl_s,
    press_tab,
    press_escape,
    press_ctrl_c,
    press_ctrl_v,
    new_tab,
    close_tab,
    scroll_down,
    scroll_up,
    left_click,
    right_click,
   
)

from app.actions.screen_control import (
    get_mouse_position,
    move_mouse_to,
    click_at,
    double_click_at,
    right_click_at,
    drag_mouse_to,
    scroll_amount,
)

from app.core.window_state import get_active_context
from app.actions.input_control import double_click
from app.brain.command_splitter import split_commands
from app.brain.intent_parser import parse_intent
from app.brain.response_generator import generate_response
# from app.actions.browser_control import open_youtube, youtube_search, play_first_video
from app.actions.input_control import type_text, press_enter, press_ctrl_s
from app.actions.app_control import open_app
from app.actions.web_control import open_website, search_web
from app.actions.system_control import open_folder

from app.voice.listen import listen_command
from app.voice.speak import speak

from app.core.state import set_context, get_context

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CommandRequest(BaseModel):
    text: str


@app.get("/")
def root():
    return {"message": "Jarvis backend running"}

import re

def extract_xy(cmd: str):
    numbers = re.findall(r"-?\d+", cmd)
    if len(numbers) >= 2:
        return int(numbers[0]), int(numbers[1])
    return None, None


def extract_scroll_amount(cmd: str):
    numbers = re.findall(r"-?\d+", cmd)
    if numbers:
        return int(numbers[0])
    if "down" in cmd.lower():
        return -500
    if "up" in cmd.lower():
        return 500
    return -500

def process_single_command(cmd: str):
    intent = parse_intent(cmd)
    print("CMD:", cmd, "| INTENT:", intent)

    # active = get_active_context()
    # if active.get("app") or active.get("site") or active.get("title"):
    #     set_context(
    #         app=active.get("app"),
    #         site=active.get("site"),
    #         window_title=active.get("title")
    #     )

    # context = get_context()

    try:
        if intent["type"] == "type":
            success, message = type_text(cmd)
            return success, message, "executing"

        if intent["type"] == "enter":
            success, message = press_enter()
            return success, message, "executing"

        if intent["type"] == "save":
            success, message = press_ctrl_s()
            return success, message, "executing"

        if intent["type"] == "tab":
            success, message = press_tab()
            return success, message, "executing"

        if intent["type"] == "escape":
            success, message = press_escape()
            return success, message, "executing"

        if intent["type"] == "copy":
            success, message = press_ctrl_c()
            return success, message, "executing"

        if intent["type"] == "paste":
            success, message = press_ctrl_v()
            return success, message, "executing"
        
        if intent["type"] == "mouse_position":
            success, message = get_mouse_position()
            return success, message, "executing"

        if intent["type"] == "move_mouse":
            x, y = extract_xy(cmd)
            if x is None or y is None:
                return False, "Could not find X Y coordinates", "idle"
            success, message = move_mouse_to(x, y)
            return success, message, "executing"

        if intent["type"] == "click_at":
            x, y = extract_xy(cmd)
            if x is None or y is None:
                return False, "Could not find X Y coordinates", "idle"
            success, message = click_at(x, y)
            return success, message, "executing"

        if intent["type"] == "double_click_at":
            x, y = extract_xy(cmd)
            if x is None or y is None:
                return False, "Could not find X Y coordinates", "idle"
            success, message = double_click_at(x, y)
            return success, message, "executing"

        if intent["type"] == "right_click_at":
            x, y = extract_xy(cmd)
            if x is None or y is None:
                return False, "Could not find X Y coordinates", "idle"
            success, message = right_click_at(x, y)
            return success, message, "executing"

        if intent["type"] == "drag_to":
            x, y = extract_xy(cmd)
            if x is None or y is None:
                return False, "Could not find X Y coordinates", "idle"
            success, message = drag_mouse_to(x, y)
            return success, message, "executing"

        if intent["type"] == "scroll_by":
            amount = extract_scroll_amount(cmd)
            success, message = scroll_amount(amount)
            return success, message, "executing"

        if intent["type"] == "new_tab":
            success, message = new_tab()
            return success, message, "executing"

        if intent["type"] == "close_tab":
            success, message = close_tab()
            return success, message, "executing"

        if intent["type"] == "scroll_down":
            success, message = scroll_down()
            return success, message, "executing"

        if intent["type"] == "scroll_up":
            success, message = scroll_up()
            return success, message, "executing"

        if intent["type"] == "click":
            success, message = left_click()
            return success, message, "executing"

        if intent["type"] == "right_click":
            success, message = right_click()
            return success, message, "executing"

        if intent["type"] == "double_click":
            success, message = double_click()
            return success, message, "executing"
        
        context = get_context()

        if intent["type"] == "folder":
            success, message = open_folder(cmd)
            if success:
                set_context(app="explorer", site=None)
            return success, message, "executing" if success else "idle"

        if intent["type"] == "website":
            success, message, site_name = open_website(cmd)
            if success:
                set_context(app="browser", site=site_name)
            return success, message, "executing" if success else "idle"

        if intent["type"] == "search":
            active = get_active_context()
            if active.get("app") or active.get("site") or active.get("window_title"):
                set_context(
                    app=active.get("app"),
                    site=active.get("site"),
                    window_title=active.get("window_title")
                )
            context = get_context()
            success, message = search_web(cmd, context_site=context.get("site"))
            return success, message, "executing" if success else "idle"

        if intent["type"] == "open":
            success, message, allow_web_fallback = open_app(cmd)

            if success:
                lowered = cmd.lower()

                if "chrome" in lowered:
                    set_context(app="chrome", site=None)
                elif "youtube" in lowered:
                    set_context(app="browser", site="youtube")
                elif "google" in lowered:
                    set_context(app="browser", site="google")
                elif "github" in lowered:
                    set_context(app="browser", site="github")
                elif "notepad" in lowered:
                    set_context(app="notepad", site=None)
                else:
                    set_context(app=lowered, site=None)

                return success, message, "executing"

            if allow_web_fallback:
                website_success, website_message, site_name = open_website(cmd)
                if website_success:
                    set_context(app="browser", site=site_name)
                    return True, website_message, "executing"

                search_success, search_message = search_web(cmd, context_site=context.get("site"))
                if search_success:
                    return True, search_message, "executing"

            return False, message, "idle"

        reply = generate_response(cmd)
        return True, reply, "speaking"

    except Exception as e:
        return False, f"Command failed: {cmd} | {str(e)}", "idle"

@app.post("/command")
def handle_command(data: CommandRequest):
    text = data.text.strip()

    if not text:
        return {
            "status": "error",
            "message": "Empty command",
            "state": "idle"
        }

    commands = split_commands(text)
    results = []
    final_state = "idle"

    for cmd in commands:
        success, message, state = process_single_command(cmd)
        results.append(message)
        final_state = state
        time.sleep(1)

    final_message = " | ".join(results)
    speak(final_message)
    
    # active = get_active_context()

    return {
        "status": "success",
        "message": final_message,
        "state": final_state,
        "steps": commands,
        "context": get_context(),
        # "active_window": active
    }


@app.get("/listen")
def listen_route():
    success, result = listen_command()

    if not success:
        return {
            "status": "error",
            "heard_text": "",
            "message": result,
            "state": "idle"
        }

    commands = split_commands(result)
    results = []
    final_state = "idle"

    for cmd in commands:
        step_success, step_message, step_state = process_single_command(cmd)
        results.append(step_message)
        final_state = step_state
        time.sleep(1)

    final_message = " | ".join(results)
    speak(final_message)

    return {
        "status": "success",
        "heard_text": result,
        "message": final_message,
        "state": final_state,
        "steps": commands,
        "context": get_context()
    }


@app.post("/speak")
def speak_route(data: CommandRequest):
    speak(data.text)
    return {
        "status": "success",
        "message": "Speech completed"
    }
    
