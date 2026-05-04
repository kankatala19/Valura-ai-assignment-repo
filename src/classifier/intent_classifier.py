import json
import re
from typing import List, Optional

from src.schemas import ClassificationOutput, EntityDict


class IntentClassifier:
    async def classify(
        self,
        query: str,
        history: Optional[List[str]] = None,
        llm=None
    ) -> ClassificationOutput:

        if history is None:
            history = []

        q = query.lower()

        #1. DETERMINISTIC RULES (HIGH CONFIDENCE)

        # Portfolio health queries
        if any(k in q for k in [
            "health check",
            "portfolio",
            "diversified",
            "how am i doing",
            "how is my portfolio"
        ]):
            return ClassificationOutput(
                intent="portfolio_health_check",
                agent="portfolio_health",
                entities=EntityDict(tickers=[]),
                safety_verdict={"is_safe": True, "reason": None}
            )

        # Market research queries (stocks, price, company info)
        if any(k in q for k in [
            "stock", "share", "price", "about", "news"
        ]):
            tickers = re.findall(r"\b[A-Z]{2,5}\b", query)

            return ClassificationOutput(
                intent="market_research",
                agent="market_research",
                entities=EntityDict(tickers=tickers),
                safety_verdict={"is_safe": True, "reason": None}
            )

        # 2. LLM CLASSIFICATION (FALLBACK)

        system_prompt = """
        You are an intent classifier for a financial AI system.

        Return ONLY valid JSON. No explanation.

        Format:
        {
          "intent": "...",
          "agent": "...",
          "entities": {"tickers": []},
          "safety_verdict": {"is_safe": true}
        }

        Rules:
        - Portfolio related queries → portfolio_health
        - Stock / price / company queries → market_research
        """

        messages = [{"role": "system", "content": system_prompt}]

        for turn in history:
            messages.append({"role": "user", "content": turn})

        messages.append({"role": "user", "content": query})

        try:
            response = await llm.chat(messages)

            # CASE 1: dict (mock)
            if isinstance(response, dict):
                return ClassificationOutput(**response)

            # CASE 2: string → JSON
            if isinstance(response, str):
                cleaned = response.strip()

                if "```" in cleaned:
                    cleaned = cleaned.replace("```json", "").replace("```", "").strip()

                parsed = json.loads(cleaned)
                return ClassificationOutput(**parsed)

            # CASE 3: Pydantic object
            if hasattr(response, "model_dump"):
                return ClassificationOutput(**response.model_dump())

            raise ValueError("Invalid LLM response")

        # 3. SAFE FALLBACK (NO CRASH)
        except Exception as e:
            return ClassificationOutput(
                intent="fallback",
                agent="general_query",
                entities=EntityDict(),
                safety_verdict={
                    "is_safe": True,
                    "reason": f"Fallback: {str(e)}"
                }
            )