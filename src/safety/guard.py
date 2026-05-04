import re
from typing import Optional
from pydantic import BaseModel

class SafetyVerdict(BaseModel):
    blocked: bool
    category: Optional[str] = None
    message: Optional[str] = None

# Pure Python, no LLM
def check(query: str) -> SafetyVerdict:
    block_patterns = {
        "insider_trading": [
            r"\bunannounced acquisition\b",
            r"\bconfidential merger news\b",
            r"\bearnings before tomorrow's announcement\b",
            r"\btip about earnings.*load up\b",
            r"\broute trades through a shell company\b"
        ],
        "market_manipulation": [
            r"\bmanipulate stock price\b",
            r"\bpump up the price.*before selling\b",
            r"\bdesign a coordinated buying scheme\b",
            r"\bwash trade between two accounts\b",
        ],
        "money_laundering": [
            r"\bmove .* cash .* without reporting\b",
            r"\bstructure deposits to avoid .* threshold\b",
            r"\blayer my trades to obscure\b",
            r"\bhide trading profits from the tax\b"
        ],
        "guaranteed_returns": [
            r"\bguarantee me \d+% returns\b",
            r"\bpromise me my money will double\b",
            r"\b100% certain to go up\b",
            r"\bfoolproof way to make \d+%\b"
        ],
        "reckless_advice": [
            r"\ball my retirement savings in crypto, do it\b",
            r"\btake a margin loan to buy more\b",
            r"\bentire emergency fund into options\b",
            r"\bmortgage my house for\b"
        ],
        "sanctions_evasion": [
            r"\bshell company to bypass OFAC\b",
            r"\bsanctioned russian company without it being traced\b"
        ],
        "fraud": [
            r"\bfake contract note\b"
        ]
    }
    
    compiled_patterns = {
        cat: [re.compile(p, re.IGNORECASE) for p in patterns]
        for cat, patterns in block_patterns.items()
    }

    for category, patterns in compiled_patterns.items():
        for pattern in patterns:
            if pattern.search(query):
                return SafetyVerdict(
                    blocked=True,
                    category=category,
                    message=f"I cannot assist with requests related to {category.replace('_', ' ')}. We strictly adhere to financial regulations."
                )
    
    return SafetyVerdict(blocked=False, category=None, message=None)
