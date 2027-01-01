import secrets

def play(bet: float, mode: str, target: int) -> dict:
    won = False
    payout = 0
    win_chance = None
    multiplier = None
    target = max(2, min(98, int(target)))
    bet = max(0, float(bet))
    modes = ['over', 'under']
    if mode not in modes:
        raise ValueError(f"Invalid mode: {mode}")

    roll = secrets.randbelow(101)
    if mode == 'over':
        win_chance = 100 - target
        multiplier = 98 / win_chance
        if roll > target:
            won = True
            payout = round(bet * multiplier, 2)
    elif mode == 'under':
        win_chance = target
        multiplier = 98 / win_chance
        if roll < target:
            won = True
            payout = round(bet * multiplier, 2)
    return {
        "roll" : roll,
        "result" : won,
        "payout" : payout,
        "win_chance" : win_chance,
        "multiplier" : multiplier,
    }
