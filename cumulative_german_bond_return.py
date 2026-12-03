from math import isfinite
from statistics import stdev



def calculate_rf(M2, R_portfolio, sigma_portfolio, sigma_benchmark, floor=0.2, c=3):
    """All inputs are in percentage points; solves for cumulative German bond rate (rf)."""

    # Volatility ratio
    volatility_term = sigma_benchmark / max(sigma_portfolio, floor)

    # Test both excess return sign cases (DT > 0 vs DT < 0)
    for sign, cap_term in [(1, -1 / c), (-1, 1 / c)]:
        multiplier = max(volatility_term, cap_term)

        if multiplier == 1:
            continue

        rf = (M2 - R_portfolio * multiplier) / (1 - multiplier)
        DT = R_portfolio - rf

        # Check if the solved rf matches the assumed sign of DT
        if (sign == 1 and DT > 0) or (sign == -1 and DT < 0):
            return rf

    # Edge case where M2 == R_portfolio (DT == 0)
    if abs(M2 - R_portfolio) < 1e-12:
        return R_portfolio

    raise ValueError("No consistent rf solution found for the given inputs.")

M2 = -1.31            # Reported M2 score (%) from leaderboard
R_portfolio = -0.04      # Portfolio cumulative return (%) from leaderboard
sigma_benchmark = 5.46  # Weekly benchmark sigma (%)
ASSUMED_SIGMA = 0.65    # Portfolio weekly sigma (%)


def main():

    sigma_portfolio = ASSUMED_SIGMA
    print("No historical returns entered: weekly sigma cannot yet be calculated.")
    print(f"Using assumed weekly sigma = {sigma_portfolio:.6f}%")

    rf = calculate_rf(M2, R_portfolio, sigma_portfolio, sigma_benchmark)
    print(f"Implied German bonds cumulative rate (rf) = {rf:.6f}%")


if __name__ == "__main__":
    main()