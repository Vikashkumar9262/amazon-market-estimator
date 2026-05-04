def calculate_revenue(price, sales):
    return price * sales


def calculate_market_size(product_data):
    total = sum([p["revenue"] for p in product_data])

    # scale factor for long-tail products
    multiplier = 5

    market_size = total * multiplier

    return market_size
