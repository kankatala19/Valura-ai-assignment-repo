def run(classification: dict) -> dict:
    return {
        "intent": classification.get("intent"),
        "agent": classification.get("agent"),
        "entities": classification.get("entities", {}),
        "message": "Agent not implemented"
    }
