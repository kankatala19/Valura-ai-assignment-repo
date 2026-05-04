from src.agents import portfolio_health, stub

async def route(classification, user: dict, llm) -> dict:
    if hasattr(classification, "agent"):
        agent_name = classification.agent
        cls_dict = classification.model_dump()
    else:
        agent_name = classification.get("agent")
        cls_dict = classification
    if agent_name == "portfolio_health":
        return portfolio_health.run(user, llm)
    else:
        return stub.run(cls_dict)
