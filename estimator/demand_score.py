import math

def calculate_demand_score(bsr, price):
    """
    Lower BSR + lower price = higher demand
    Score range: 0–100
    """

    if not bsr or bsr <= 0:
        return 0

    score = (1 / math.log(bsr + 10)) * (10000 / (price + 100))

    return round(min(score, 100), 2)