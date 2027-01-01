from server.fairness import fair_float

def play(bet: float, choice: int, server_seed: str, client_seed: str, nonce: int,) -> dict:
    bet = max(0, float(bet))
    result = int(fair_float(server_seed, client_seed, nonce) * 6) + 1
    won = (result == choice)
    payout = round(bet * 5.88, 2) if won else 0
    return {"result" : result, "won" : won, "payout" : payout }
