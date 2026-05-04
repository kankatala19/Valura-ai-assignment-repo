import asyncio
import json
import os
from fastapi import FastAPI, HTTPException, Request
from sse_starlette.sse import EventSourceResponse

from src.schemas import QueryRequest
from src.safety import guard
from src.classifier.intent_classifier import IntentClassifier
from src.router import router
from src.utils.llm_client import LLMClient

app = FastAPI(title="Valura AI Microservice")

classifier = IntentClassifier()
llm_client = LLMClient()

def load_user(user_id: str) -> dict:
    fixture_dir = os.path.join(os.path.dirname(__file__), '..', 'fixtures', 'users')
    for filename in os.listdir(fixture_dir):
        if filename.endswith(".json"):
            filepath = os.path.join(fixture_dir, filename)
            with open(filepath, 'r') as f:
                data = json.load(f)
                if data.get("user_id") == user_id:
                    return data
    raise ValueError(f"User {user_id} not found in fixtures")

@app.post("/query")
async def query_endpoint(request: Request, body: QueryRequest):
    """
    Streaming SSE endpoint.
    Runs safety -> classifier -> router -> agent
    """
    try:
        user = load_user(body.user_id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

    async def event_generator():
        try:
            # 1. Safety Guard
            safety_result = guard.check(body.query)
            if safety_result.blocked:
                yield {"event": "error", "data": json.dumps({"message": safety_result.message, "category": safety_result.category})}
                return

            yield {"event": "status", "data": json.dumps({"step": "safety_passed"})}

            # 2. Intent Classifier
            try:
                classification = await classifier.classify(body.query, history=[], llm=llm_client)
                agent_name = classification.agent if hasattr(classification, "agent") else classification.get("agent", "unknown")
                yield {"event": "status", "data": json.dumps({"step": "classified", "agent": agent_name})}
            except Exception as e:
                yield {"event": "error", "data": json.dumps({"message": "Classification failed", "details": str(e)})}
                return

            # 3. Router -> Agent
            try:
                agent_response = await router.route(classification, user, llm_client)
                yield {"event": "result", "data": json.dumps(agent_response)}
                yield {"event": "end", "data": ""}
            except Exception as e:
                yield {"event": "error", "data": json.dumps({"message": "Agent execution failed", "details": str(e)})}
                return

        except asyncio.CancelledError:
            pass

    return EventSourceResponse(event_generator())
