def estimate_profit(price, sales):
    """
    Assume:
    - Cost price = 60% of selling price
    - Profit margin = 40%
    """

    cost_price = price * 0.6
    profit_per_unit = price - cost_price

    total_profit = profit_per_unit * sales

    return {
        "cost_price": round(cost_price, 2),
        "profit_per_unit": round(profit_per_unit, 2),
        "total_profit": round(total_profit, 2)
    }