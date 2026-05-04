import math


def estimate_sales_from_bsr(bsr):
    """
    Power-law approximation:
    Sales ≈ k * (BSR ^ -alpha)
    """

    if bsr is None or bsr <= 0:
        return 0

    # Tunable parameters
    k = 100000
    alpha = 0.75

    sales = k * (bsr**-alpha)

    return max(int(sales), 1)
