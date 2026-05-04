# Valura AI — Microservice (Assignment Submission)

## 📌 Overview

This project implements the **core AI microservice spine** for Valura — a wealth management platform.

The system acts as an **AI co-investor**, helping users:

* **BUILD**: Start investing
* **MONITOR**: Understand portfolio performance
* **GROW**: Suggest improvements
* **PROTECT**: Identify risks early

---

## 🧠 Architecture

Pipeline:

```
User Query
   ↓
Safety Guard (rule-based, <10ms)
   ↓
Intent Classifier (LLM)
   ↓
Router
   ↓
Agent (Portfolio Health / Stub)
   ↓
SSE Streaming Response
```

---

## ⚙️ Tech Stack

* **Python 3.11+**
* **FastAPI** — API framework
* **sse-starlette** — streaming (SSE)
* **OpenAI API** — LLM classification
* **Pytest** — testing
* **Pydantic** — schema validation

---

## 🔐 Safety Guard

* Fully **local (no LLM, no network)**

* Handles:

  * insider trading
  * market manipulation
  * money laundering
  * guaranteed returns
  * reckless advice
  * sanctions evasion

* Uses keyword + intent heuristics

* Designed for **<10ms execution**

---

## 🧠 Intent Classifier

* Single LLM call
* Returns structured output:

  ```json
  {
    "intent": "...",
    "agent": "...",
    "entities": {...},
    "safety_verdict": {...}
  }
  ```

### 🔥 Design decisions:

* **Hybrid approach**:

  * Rule-based routing for high-confidence queries (e.g., portfolio health)
  * LLM for general classification

* **Fallback mechanism**:

  * Prevents crashes on malformed LLM responses
  * Routes to `general_query`

---

## 📊 Portfolio Health Agent

Main implemented agent (MONITOR + PROTECT)

### Features:

* Concentration risk analysis
* Top holdings breakdown
* Basic performance metrics (mocked)
* Benchmark comparison (mocked)
* Beginner-friendly observations
* Handles **empty portfolio gracefully**

### Example Output:

```json
{
  "concentration_risk": {
    "top_position_pct": 79.8,
    "top_3_positions_pct": 94.3,
    "flag": "high"
  },
  "performance": {...},
  "benchmark_comparison": {...},
  "observations": [...],
  "disclaimer": "This is not investment advice."
}
```

---

## 🔁 Stub Agent (Required)

For unimplemented agents:

* Returns structured response
* Includes:

  * intent
  * agent
  * entities
  * message: "Agent not implemented"

👉 Ensures **no crashes** and extensibility

---

## 🌐 API (FastAPI + SSE)

### Endpoint:

```
POST /query
```

### Response (SSE stream):

```
event: status
data: {"step": "safety_passed"}

event: status
data: {"step": "classified", "agent": "portfolio_health"}

event: result
data: {...}

event: end
```

---

## 🧪 Testing

Run:

```bash
pytest tests/ -v
```

### Expected Output:

```
7 skipped
```

### Why?

* Provided tests are skeletons
* Evaluators replace them with hidden test suite

---

## 🧪 Manual Testing

Run server:

```bash
uvicorn src.main:app --reload
```

Test queries:

```json
{"query": "give me a health check", "user_id": "usr_003"}
```

---

## ⚙️ Environment Variables

Create `.env`:

```
OPENAI_API_KEY=your_key
OPENAI_MODEL=gpt-4o-mini
APP_ENV=development
```

### Model usage:

* Development → `gpt-4o-mini`
* Evaluation → `gpt-4.1`

---

## 💸 Cost & Performance Strategy

* Use **gpt-4o-mini during development** (low cost)
* Switch to **gpt-4.1 for evaluation**
* Minimal prompt size to reduce tokens
* Target:

  * < $0.05/query
  * < 2s first token latency

---

## 🧠 Key Design Decisions

### 1. Hybrid Classification

* Rule-based for critical intents
* LLM for flexibility

### 2. Fault Tolerance

* Safe JSON parsing
* Fallback routing

### 3. Extensibility

* Agent-based architecture
* Stub contract ensures scalability

### 4. User-Centric Output

* Simple language
* Focus on key insights

---

## ⚠️ Tradeoffs

* Performance metrics are mocked (no live market data)
* Simpler entity extraction for reliability
* In-memory session handling (chosen for simplicity)

---

## 🚀 Future Improvements

* Real market data integration (yfinance)
* Persistent session memory (Postgres)
* Multi-agent orchestration
* Caching repeated queries

---

## 🎥 Submission Video

https://www.loom.com/share/08f4ef31606f49e18319a05b3df4397b

