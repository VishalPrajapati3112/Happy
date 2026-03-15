import os
import subprocess

COMMON_FOLDERS = {
    "downloads": os.path.join(os.path.expanduser("~"), "Downloads"),
    "documents": os.path.join(os.path.expanduser("~"), "Documents"),
    "desktop": os.path.join(os.path.expanduser("~"), "Desktop"),
    "pictures": os.path.join(os.path.expanduser("~"), "Pictures"),
    "music": os.path.join(os.path.expanduser("~"), "Music"),
    "videos": os.path.join(os.path.expanduser("~"), "Videos"),
}

def open_folder(text: str):
    text = text.lower()

    for name, path in COMMON_FOLDERS.items():
        if name in text:
            if os.path.exists(path):
                os.startfile(path)
                return True, f"Opening {name} folder"

    return False, "Folder not recognized"