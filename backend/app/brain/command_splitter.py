def split_commands(text: str):
    text = text.strip()

    separators = [" aur ", " and then ", " then ", " and ", " phir ", ","]

    commands = [text]

    for sep in separators:
        temp = []
        for cmd in commands:
            parts = cmd.split(sep)
            for part in parts:
                cleaned = part.strip()
                if cleaned:
                    temp.append(cleaned)
        commands = temp

    return commands