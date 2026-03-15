from app.brain.intent_parser import parse_intent

def build_action_plan(commands: list[str]):
    plan = []

    for cmd in commands:
        intent = parse_intent(cmd)
        plan.append({
            "text": cmd,
            "intent": intent["type"]
        })

    return plan