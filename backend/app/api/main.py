import time

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.brain.command_splitter import split_commands
from app.brain.intent_parser import parse_intent
from app.brain.response_generator import generate_response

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


def process_single_command(cmd: str):
    intent = parse_intent(cmd)
    context = get_context()

    if intent["type"] == "type":
        success, message = type_text(cmd)
        return success, message, "executing"

    if intent["type"] == "enter":
        success, message = press_enter()
        return success, message, "executing"

    if intent["type"] == "save":
        success, message = press_ctrl_s()
        return success, message, "executing"

    if intent["type"] == "search":
        success, message = search_web(cmd, context_site=context.get("site"))
        return success, message, "executing" if success else "idle"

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
            else:
                set_context(app=lowered, site=None)

            return success, message, "executing"

        if allow_web_fallback:
            website_success, website_message, site_name = open_website(cmd)
            if website_success:
                set_context(app="browser", site=site_name)
                return True, f"{message}. Fallback: {website_message}", "executing"

            search_success, search_message = search_web(cmd, context_site=context.get("site"))
            if search_success:
                return True, f"{message}. Fallback: {search_message}", "executing"

        return False, message, "idle"

    reply = generate_response(cmd)
    return True, reply, "speaking"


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

    return {
        "status": "success",
        "message": final_message,
        "state": final_state,
        "steps": commands,
        "context": get_context()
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