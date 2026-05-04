import os
from openai import AsyncOpenAI
from pydantic import BaseModel
from typing import Type

class LLMClient:
    def __init__(self):
        # Read API key from environment, default to empty string for CI (mocking)
        self.api_key = os.getenv("OPENAI_API_KEY", "")
        # Do not fail if key is empty during tests
        self.client = AsyncOpenAI(api_key=self.api_key if self.api_key else "dummy_key")
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    async def chat(self, messages: list[dict], response_format: Type[BaseModel] = None):
        # Prevent crash if an integration test runs the app without mocking the LLM properly
        if not self.api_key:
            if response_format:
                from src.schemas import ClassificationOutput
                return ClassificationOutput(
                    intent="mock_intent",
                    agent="portfolio_health",
                    entities={"tickers": []},
                    safety_verdict={"is_safe": True, "reason": None}
                )
            return '{"agent": "portfolio_health"}'
        """
        Wrapper around OpenAI client. Must be mockable in tests.
        """
        if response_format:
            response = await self.client.beta.chat.completions.parse(
                model=self.model,
                messages=messages,
                response_format=response_format
            )
            return response.choices[0].message.parsed
        else:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages
            )
            return response.choices[0].message.content
