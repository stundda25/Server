import secrets

def play(bet: float, choice: int) -> dict:
    result = secrets.randbelow(6) + 1
    won = (result == choice)
    payout = round(bet * 5.88, 2) if won else 0
    return {"result" : result, "won" : won, "payout" : payout }
