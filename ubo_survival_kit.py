"""
ubo_survival_kit.py — the math behind "12 rules the men who lost everything ignored".

Pure Python 3 (no installs needed). Run:  python ubo_survival_kit.py
Every function is small on purpose: read it, change the inputs, test your own numbers.
Educational only. Not investment advice.
"""
from math import lgamma, log, sqrt, exp
import random


# ---------- Rule 1: edge, not accuracy ----------
def expectancy(win_rate, avg_win, avg_loss):
    """Average result per trade. avg_loss is a positive number."""
    return win_rate * avg_win - (1 - win_rate) * avg_loss


def prob_ahead(win_rate, n_trades):
    """Chance you are net positive after n equal-size win/lose trades (exact binomial)."""
    need = n_trades // 2 + 1  # strictly more wins than losses
    lp, lq = log(win_rate), log(1 - win_rate)
    return sum(exp(lgamma(n_trades + 1) - lgamma(k + 1) - lgamma(n_trades - k + 1)
                   + k * lp + (n_trades - k) * lq)
               for k in range(need, n_trades + 1))


def prob_ahead_normal(win_rate, n_trades):
    """Same question for huge n (normal approximation)."""
    from math import erf
    mu = n_trades * (2 * win_rate - 1)
    sd = 2 * sqrt(n_trades * win_rate * (1 - win_rate))
    return 0.5 * (1 + erf(mu / (sd * sqrt(2))))


# ---------- Rule 5: size ----------
def position_size(account, risk_pct, entry, stop):
    """Units to buy so that hitting the stop loses exactly risk_pct of the account."""
    risk_money = account * risk_pct
    per_unit = abs(entry - stop)
    return risk_money / per_unit


def kelly_fraction(win_rate, payoff_ratio):
    """Kelly (1956): f* = p - q/b, where b = avg_win / avg_loss."""
    return win_rate - (1 - win_rate) / payoff_ratio


def kelly_growth(f, win_rate, payoff_ratio):
    """Expected log-growth per bet when you stake fraction f."""
    p, q, b = win_rate, 1 - win_rate, payoff_ratio
    return p * log(1 + b * f) + q * log(1 - f)


# ---------- Rules 2, 6, 7: volatility drag, leverage, asymmetry ----------
def wipeout_move(leverage):
    """Adverse price move that erases 100% of equity."""
    return 1 / leverage


def recovery_needed(loss):
    """Gain needed to get back to even after a loss (both as fractions)."""
    return loss / (1 - loss)


def geometric_return(arith_mean, vol):
    """Approximate compound growth: mu - sigma^2 / 2."""
    return arith_mean - vol**2 / 2


# ---------- Rule 8: averaging down / martingale ----------
def simulate(strategy, win_rate=0.5075, n_trades=2000, start=10_000, base_risk=0.01, seed=None):
    """'fixed' risks base_risk of equity each trade; 'martingale' doubles the stake after every loss."""
    rng = random.Random(seed)
    equity, stake = start, start * base_risk
    for _ in range(n_trades):
        if strategy == "fixed":
            stake = equity * base_risk
        stake = min(stake, equity)
        if rng.random() < win_rate:
            equity += stake
            stake = start * base_risk
        else:
            equity -= stake
            if strategy == "martingale":
                stake *= 2
        if equity <= start * 0.01:  # 99% gone = ruined
            return 0.0
    return equity


def ruin_rate(strategy, runs=2000, **kw):
    return sum(simulate(strategy, seed=i, **kw) == 0.0 for i in range(runs)) / runs


# ---------- Rule 10: is this track record too smooth? ----------
def smoothness_report(monthly_returns):
    """Red-flag check for a monthly return series (fractions, e.g. 0.012 = +1.2%)."""
    r = list(monthly_returns)
    n = len(r)
    mean = sum(r) / n
    sd = sqrt(sum((x - mean) ** 2 for x in r) / (n - 1))
    pos = sum(x > 0 for x in r) / n
    lag1 = sum((r[i] - mean) * (r[i - 1] - mean) for i in range(1, n)) / ((n - 1) * sd**2)
    peak, eq, mdd = 1.0, 1.0, 0.0
    for x in r:
        eq *= 1 + x
        peak = max(peak, eq)
        mdd = max(mdd, 1 - eq / peak)
    sharpe = (mean / sd) * sqrt(12) if sd > 0 else float("inf")
    flags = []
    if pos > 0.90:
        flags.append(f"{pos:.0%} of months positive (a broad stock index rises in roughly 6 months out of 10)")
    if sharpe > 2.5:
        flags.append(f"annualised Sharpe {sharpe:.1f} with no losing streaks")
    if mdd < 0.03:
        flags.append(f"max drawdown only {mdd:.1%}")
    if lag1 > 0.3:
        flags.append(f"lag-1 autocorrelation {lag1:.2f} (returns may be smoothed or invented)")
    return {"months": n, "positive_share": pos, "worst_month": min(r), "max_drawdown": mdd,
            "sharpe": sharpe, "lag1_autocorr": lag1, "red_flags": flags}


if __name__ == "__main__":
    p = 0.5075
    print("RULE 1 — edge per trade at 50.75% wins, 1:1 payoff:", round(expectancy(p, 1, 1), 4), "R")
    for n in (100, 1_000, 10_000):
        print(f"   chance to be ahead after {n:>6,} trades: {prob_ahead(p, n):.1%}")
    print(f"   chance to be ahead after 1,000,000 trades: {prob_ahead_normal(p, 1_000_000):.10f} (effectively 1)")

    print("\nRULE 5 — $20,000 account, risk 1%, entry 100, stop 95 ->",
          round(position_size(20_000, 0.01, 100, 95), 1), "units")
    k = kelly_fraction(0.55, 1)
    print(f"   Kelly at 55% / 1:1 = {k:.0%} of capital; half-Kelly keeps "
          f"{kelly_growth(k/2, 0.55, 1)/kelly_growth(k, 0.55, 1):.0%} of the growth")
    print(f"   2x Kelly growth per bet: {kelly_growth(2*k, 0.55, 1):+.5f} (zero = going nowhere)")

    print("\nRULE 6 — move that wipes you out:")
    for L in (2, 5, 10, 25, 100):
        print(f"   {L:>3}x leverage -> {wipeout_move(L):.0%} against you")

    print("\nRULE 7 — gain needed to recover:")
    for loss in (0.1, 0.25, 0.5, 0.75, 0.9):
        print(f"   -{loss:.0%} needs +{recovery_needed(loss):.0%}")

    print("\nRULE 2 — +50% then -50%:", f"{(1.5*0.5-1):+.0%}",
          "| 20% avg return with 40% vol compounds at ~", f"{geometric_return(0.20, 0.40):.0%}")

    print("\nRULE 8 — accounts ruined in 2,000 trades at 50.75% wins:")
    print(f"   fixed 1% risk: {ruin_rate('fixed'):.1%}   martingale: {ruin_rate('martingale'):.1%}")

    print("\nRULE 10 — paste a manager's monthly returns into smoothness_report():")
    rng = random.Random(1)
    honest = [rng.gauss(0.008, 0.04) for _ in range(120)]
    too_smooth = [abs(rng.gauss(0.010, 0.004)) * (1 if rng.random() > 0.05 else -0.3) for _ in range(120)]
    for name, series in (("honest-looking", honest), ("too smooth", too_smooth)):
        rep = smoothness_report(series)
        print(f"   {name:>15}: {rep['positive_share']:.0%} up months, Sharpe {rep['sharpe']:.1f},"
              f" max DD {rep['max_drawdown']:.1%} -> flags: {rep['red_flags'] or 'none'}")
