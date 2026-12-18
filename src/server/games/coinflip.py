import secrets

def play(bet: float, choice: str) -> dict:
    result = secrets.choice(["heads", "tails"])
    won = (result == choice)
    payout = round(bet * 1.95, 2) if won else 0
    return {"result": result, "won": won, "payout": payout}