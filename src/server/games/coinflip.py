from server.fairness import fair_float

def play(bet: float, choice: str, server_seed: str, client_seed: str, nonce: int,) -> dict:
    bet = max(0, float(bet))
    result = "heads" if fair_float(server_seed, client_seed, nonce) < 0.5 else "tails"
    won = (result == choice)
    payout = round(bet * 1.96, 2) if won else 0
    return {"result": result, "won": won, "payout": payout}