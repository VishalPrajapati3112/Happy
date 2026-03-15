import os
import subprocess
import shutil
import time

COMMON_APPS = {
    "chrome": {
        "type": "app_or_web",
        "paths": [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        ],
    },
    "notepad": {
        "type": "local_only",
        "paths": ["notepad.exe"],
    },
    "calculator": {
        "type": "local_only",
        "paths": ["calc.exe"],
    },
    "camera": {
        "type": "local_only",
        "paths": ["microsoft.windows.camera:"],
    },
    "paint": {
        "type": "local_only",
        "paths": ["mspaint.exe"],
    },
    "cmd": {
        "type": "local_only",
        "paths": ["cmd.exe"],
    },
    "vscode": {
        "type": "app_or_web",
        "paths": [
            r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe",
            r"C:\Program Files\Microsoft VS Code\Code.exe",
        ],
    },
    "spotify": {
        "type": "app_or_web",
        "paths": [
            r"C:\Users\%USERNAME%\AppData\Roaming\Spotify\Spotify.exe",
        ],
    },
    "telegram": {
        "type": "app_or_web",
        "paths": [
            r"C:\Users\%USERNAME%\AppData\Roaming\Telegram Desktop\Telegram.exe",
            r"C:\Users\%USERNAME%\AppData\Local\Telegram Desktop\Telegram.exe",
            r"C:\Program Files\Telegram Desktop\Telegram.exe",
        ],
    },
    "notion": {
        "type": "app_or_web",
        "paths": [
            r"C:\Users\%USERNAME%\AppData\Local\Programs\Notion\Notion.exe",
        ],
    },
    "explorer": {
        "type": "local_only",
        "paths": ["explorer.exe"],
    },
}

BUILTIN_EXE_COMMANDS = {
    "notepad.exe",
    "calc.exe",
    "mspaint.exe",
    "cmd.exe",
    "explorer.exe",
}


def normalize_app_name(text: str):
    text = text.lower().strip()

    mappings = {
        "google chrome": "chrome",
        "chrome": "chrome",
        "notepad": "notepad",
        "calculator": "calculator",
        "calc": "calculator",
        "camera": "camera",
        "paint": "paint",
        "cmd": "cmd",
        "command prompt": "cmd",
        "vs code": "vscode",
        "vscode": "vscode",
        "visual studio code": "vscode",
        "spotify": "spotify",
        "telegram": "telegram",
        "notion": "notion",
        "file explorer": "explorer",
        "explorer": "explorer",
    }

    for key, value in mappings.items():
        if key in text:
            return value

    words_to_remove = [
        "open",
        "khol",
        "khol do",
        "start",
        "launch",
        "run",
        "please",
        "jarvis",
        "app",
    ]

    cleaned = text
    for word in words_to_remove:
        cleaned = cleaned.replace(word, "")

    return cleaned.strip()


def _launch_target(target: str):
    expanded = os.path.expandvars(target)

    try:
        if expanded.endswith(":"):
            os.startfile(expanded)
            time.sleep(1.5)
            return True

        if expanded.lower() in BUILTIN_EXE_COMMANDS:
            subprocess.Popen([expanded])
            time.sleep(1.5)
            return True

        if expanded.endswith(".exe"):
            if os.path.exists(expanded):
                subprocess.Popen([expanded])
                time.sleep(1.5)
                return True
            return False

        command_path = shutil.which(expanded)
        if command_path:
            subprocess.Popen([command_path])
            time.sleep(1.5)
            return True

        return False

    except Exception:
        return False


def open_app(app_text: str):
    app_name = normalize_app_name(app_text)

    if not app_name:
        return False, "No app name found", False

    if app_name in COMMON_APPS:
        app_info = COMMON_APPS[app_name]
        app_type = app_info["type"]

        for candidate in app_info["paths"]:
            launched = _launch_target(candidate)
            if launched:
                return True, f"Opening {app_name}", app_type == "app_or_web"

        path_command = shutil.which(app_name)
        if path_command:
            try:
                subprocess.Popen([path_command])
                time.sleep(1.5)
                return True, f"Opening {app_name}", app_type == "app_or_web"
            except Exception:
                pass

        return False, f"{app_name} app not found", app_type == "app_or_web"

    path_command = shutil.which(app_name)
    if path_command:
        try:
            subprocess.Popen([path_command])
            time.sleep(1.5)
            return True, f"Opening {app_name}", True
        except Exception:
            pass

    return False, f"{app_name} app not found", True