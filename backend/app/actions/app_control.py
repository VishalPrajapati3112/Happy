import os
import subprocess
import shutil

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
            r"C:\Users\%USERNAME%\AppData\Roaming\Spotify\Spotify.exe"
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
            r"C:\Users\%USERNAME%\AppData\Local\Programs\Notion\Notion.exe"
        ],
    },
}

def normalize_app_name(text: str):
    text = text.lower()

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
    }

    for key, value in mappings.items():
        if key in text:
            return value

    words_to_remove = [
        "open", "khol", "khol do", "start", "launch", "run",
        "please", "jarvis", "app"
    ]
    cleaned = text
    for word in words_to_remove:
        cleaned = cleaned.replace(word, "")
    return cleaned.strip()

def open_app(app_text: str):
    app_name = normalize_app_name(app_text)

    if not app_name:
        return False, "No app name found", False

    if app_name in COMMON_APPS:
        app_info = COMMON_APPS[app_name]
        app_type = app_info["type"]

        for candidate in app_info["paths"]:
            expanded = os.path.expandvars(candidate)

            try:
                if expanded.endswith(".exe"):
                    if os.path.exists(expanded) or expanded.lower() in ["notepad.exe", "calc.exe", "mspaint.exe", "cmd.exe"]:
                        subprocess.Popen([expanded])
                        return True, f"Opening {app_name}", app_type == "app_or_web"
                elif expanded.endswith(":"):
                    os.startfile(expanded)
                    return True, f"Opening {app_name}", app_type == "app_or_web"
                else:
                    if shutil.which(expanded):
                        subprocess.Popen([expanded])
                        return True, f"Opening {app_name}", app_type == "app_or_web"
            except Exception:
                continue

        path_command = shutil.which(app_name)
        if path_command:
            try:
                subprocess.Popen([path_command])
                return True, f"Opening {app_name}", app_type == "app_or_web"
            except Exception:
                pass

        return False, f"{app_name} app not found", app_type == "app_or_web"

    path_command = shutil.which(app_name)
    if path_command:
        try:
            subprocess.Popen([path_command])
            return True, f"Opening {app_name}", True
        except Exception:
            pass

    return False, f"{app_name} app not found", True