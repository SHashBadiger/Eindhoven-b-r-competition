from math import isfinite
from statistics import stdev


def calculate_m2(DT, rf, sigma_portfolio, sigma_benchmark, floor=0.2, c=3):
    """All inputs are in percentage points; original scoring formula retained."""

    # Volatility ratio
    volatility_term = sigma_benchmark / max(sigma_portfolio, floor)

    # Capped term from B&R formula
    if DT > 0:
        cap_term = -1 / c
    elif DT < 0:
        cap_term = 1 / c
    else:
        return rf

    multiplier = max(volatility_term, cap_term)

    M2 = rf + DT * multiplier

    return M2


cumulative_portfolio_return= 0.1125 #%
rf = 0.131622 #%
DT = cumulative_portfolio_return-rf
sigma_benchmark = 5.46  # Assumed weekly benchmark sigma (%)
portfolio_SIGMA = 3.14  # %



def main():

    sigma_portfolio = portfolio_SIGMA
    print("No historical returns entered: weekly sigma cannot yet be calculated.")
    print(f"Using assumed weekly sigma = {sigma_portfolio:.6f}%")

    m2 = calculate_m2(DT, rf, sigma_portfolio, sigma_benchmark)
    print(f"M² score (original formula and supplied inputs) = {m2:.3f}%")


if __name__ == "__main__":
    main()
