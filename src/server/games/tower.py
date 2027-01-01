from server.fairness import fair_float

def play(bet: float, difficulty: str, server_seed: str, client_seed: str, nonce: int,) -> dict:
    bet = max(0, float(bet))
    difficulties: dict[str, dict[str, int]] = {
        "easy": {"cols": 4, "fill": 1, "target": 0, "safe": 3},
        "medium": {"cols": 3, "fill": 1, "target": 0, "safe": 2},
        "hard": {"cols": 2, "fill": 1, "target": 0, "safe": 1},
        "expert": {"cols": 3, "fill": 0, "target": 1, "safe": 1},
        "master": {"cols": 4, "fill": 0, "target": 1, "safe": 1},
    }

    if difficulty not in difficulties:
        raise ValueError(f"Invalid difficulty: {difficulty}")

    config = difficulties[difficulty]
    cols = config["cols"]
    fill = config["fill"]
    target = config["target"]
    safe = config["safe"]

    rtp = 0.98
    rows = 9
    tower: dict = {}
    multipliers: list[float] = []

    for row in range(rows):
        tower[row] = {}
        for col in range(cols):
            tower[row][col] = fill
        pick = int(fair_float(server_seed, f"{client_seed}:{row}", nonce) * cols)
        tower[row][pick] = target

        mult = round(rtp * ((cols / safe) ** (row + 1)), 2)
        multipliers.append(mult)

    return {
        "tower": tower,
        "multipliers": multipliers,
    }