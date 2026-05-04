from typing import List, Optional
from pydantic import BaseModel, Field


class EntityDict(BaseModel):
    tickers: Optional[List[str]] = Field(default_factory=list)
    amount: Optional[float] = None
    currency: Optional[str] = None
    rate: Optional[float] = None
    period_years: Optional[int] = None
    frequency: Optional[str] = None
    horizon: Optional[str] = None
    time_period: Optional[str] = None
    topics: Optional[List[str]] = Field(default_factory=list)
    sectors: Optional[List[str]] = Field(default_factory=list)
    index: Optional[str] = None
    action: Optional[str] = None
    goal: Optional[str] = None


class ClassifierSafetyVerdict(BaseModel):
    is_safe: bool = True
    reason: Optional[str] = None


class ClassificationOutput(BaseModel):
    intent: str
    agent: str
    entities: Optional[EntityDict] = Field(default_factory=EntityDict)
    safety_verdict: Optional[ClassifierSafetyVerdict] = Field(default_factory=ClassifierSafetyVerdict)


class QueryRequest(BaseModel):
    query: str
    user_id: str
    session_id: Optional[str] = None