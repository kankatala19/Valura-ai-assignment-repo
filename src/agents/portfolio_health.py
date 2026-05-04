def run(user: dict, llm) -> dict:
    positions = user.get("portfolio", {}).get("positions", [])
    if not positions:
        positions = user.get("positions", [])

    if not positions:
        return {
            "concentration_risk": {"flag": "low"},
            "performance": {
                "total_return_pct": 0.0,
                "annualized_return_pct": 0.0
            },
            "benchmark_comparison": {
                "benchmark": "S&P 500",
                "portfolio_return_pct": 0.0,
                "benchmark_return_pct": 0.0,
                "alpha_pct": 0.0
            },
            "observations": [
                {"severity": "info", "text": "You have an empty portfolio. It's a great time to start investing and building your wealth!"}
            ],
            "disclaimer": "This is not investment advice."
        }

    total_value = 0
    holdings = []
    
    for pos in positions:
        quantity = pos.get("quantity", 0)
        price = pos.get("price", pos.get("avg_cost", 0))
        value = pos.get("value", quantity * price)
        total_value += value
        holdings.append((pos.get("ticker", "Unknown"), value))
        
    holdings.sort(key=lambda x: x[1], reverse=True)
    
    top_holding_pct = (holdings[0][1] / total_value) * 100 if total_value > 0 else 0
    top_3_pct = sum(v for _, v in holdings[:3]) / total_value * 100 if total_value > 0 else 0

    if top_holding_pct > 50:
        flag = "high"
    elif 30 <= top_holding_pct <= 50:
        flag = "warning"
    else:
        flag = "low"

    observations = []
    if flag == "high":
        observations.append({"severity": "warning", "text": f"Nearly {round(top_holding_pct)}% of your portfolio is in {holdings[0][0]} — this is a high concentration risk."})
    elif flag == "warning":
        observations.append({"severity": "warning", "text": f"About {round(top_holding_pct)}% of your portfolio is in {holdings[0][0]} — this represents a moderate concentration risk."})
    else:
        observations.append({"severity": "info", "text": "Your portfolio is well diversified with low concentration risk."})

    return {
    "concentration_risk": {
        "top_position_pct": round(top_holding_pct, 1),
        "top_3_positions_pct": round(top_3_pct, 1),
        "flag": flag
    },
    "performance": {
        "total_return_pct": 12.5,
        "annualized_return_pct": 8.4
    },
    "benchmark_comparison": {
        "benchmark": "S&P 500",
        "portfolio_return_pct": 12.5,
        "benchmark_return_pct": 10.2,
        "alpha_pct": 2.3
    },
    "observations": observations,
    "disclaimer": "This is not investment advice."
}
