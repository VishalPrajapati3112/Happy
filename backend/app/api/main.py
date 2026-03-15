from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.brain.intent_parser import parse_intent
from app.brain.response_generator import generate_response
from app.actions.app_control import open_app
from app.actions.web_control import open_website, search_web
from app.actions.system_control import open_folder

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


@app.post("/command")
def handle_command(data: CommandRequest):
    text = data.text.strip()

    if not text:
        return {
            "status": "error",
            "message": "Empty command received",
            "state": "idle"
        }

    intent = parse_intent(text)

    if intent["type"] == "search":
        success, message = search_web(text)
        return {
            "status": "success" if success else "error",
            "message": message,
            "state": "executing" if success else "idle"
        }

    if intent["type"] == "folder":
        success, message = open_folder(text)
        return {
            "status": "success" if success else "error",
            "message": message,
            "state": "executing" if success else "idle"
        }

    if intent["type"] == "website":
        success, message = open_website(text)
        return {
            "status": "success" if success else "error",
            "message": message,
            "state": "executing" if success else "idle"
        }

    if intent["type"] == "open":
        success, message, allow_web_fallback = open_app(text)

        if success:
            return {
                "status": "success",
                "message": message,
                "state": "executing"
            }

        if allow_web_fallback:
            website_success, website_message = open_website(text)
            if website_success:
                return {
                    "status": "success",
                    "message": f"{message}. Fallback: {website_message}",
                    "state": "executing"
                }

            search_success, search_message = search_web(text)
            if search_success:
                return {
                    "status": "success",
                    "message": f"{message}. Fallback: {search_message}",
                    "state": "executing"
                }

        return {
            "status": "error",
            "message": message,
            "state": "idle"
        }

    reply = generate_response(text)
    return {
        "status": "success",
        "message": reply,
        "state": "speaking"
    }