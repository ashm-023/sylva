"""US subsidy-consulting model, version 2 (22 December 2026). Run: python us_model.py (a few seconds).

Sourced: contract sizes (USAspending FY2025), award rates (IATP, FY2022 and FY2025), $115/h contractor rate.
Assumed by us, untested: hours, support time, fixed cost, share of contract paid, share of fees collected.
"Large CSP" means contracts over $100,000 in Nebraska, Montana, the Dakotas, New Mexico, Oregon.
"""
import random

FIXED, HOURS, SUPPORT, PAID, SALES = 120_000, 30, 8, 0.85, 300


def breakeven_wins(contract, years, fee, wage, n=100, partner=0.0):
    """Wins needed out of n applications for lifetime fees to cover that year's costs."""
    per_win = contract * PAID * fee * (1 - partner) - SUPPORT * years * wage
    return (FIXED + n * (SALES + HOURS * wage)) / per_win if per_win > 0 else float("inf")


def cash(n, contract, years, win, fee, wage, horizon=8, fixed=FIXED):
    """Yearly cash in $k: fees arrive evenly over the contract, starting the year after applying."""
    total = low = 0
    flow = []
    for t in range(horizon):
        live = n * win * min(t, years)
        net = live * (contract * PAID * fee / years - SUPPORT * wage) - fixed - n * (SALES + HOURS * wage)
        total += net
        low = min(low, total)
        flow.append(round(net / 1000))
    return flow, round(low / 1000)


tri = random.triangular  # (low, high, most likely)


def simulate(n, contract, years, win, fee, partner=0.0, flat=0, fixed=(90e3, 180e3, 120e3), trials=8000):
    """Share of trials in which one year's clients end up profitable over their contracts' life."""
    out = []
    for _ in range(trials):
        p, wage = tri(*win), tri(46, 115, 60)
        wins = sum(random.random() < p for _ in range(n)) if fee else 0
        per_win = tri(*contract) * tri(0.6, 0.95, 0.85) * fee * (1 - partner) * tri(0.8, 1.0, 0.95)
        cost = tri(*fixed) + n * (tri(100, 800, 300) + tri(20, 60, 30) * wage) + wins * years * tri(4, 16, 8) * wage
        out.append(n * flat + wins * per_win - cost)
    out.sort()
    q = lambda x: round(out[int(x * trials)] / 1000)
    return f"profit in {sum(o > 0 for o in out) / trials:4.0%} of trials | bad {q(.1)}k, middle {q(.5)}k, good {q(.9)}k"


if __name__ == "__main__":
    random.seed(1)
    print("BREAK-EVEN: wins needed per 100 applications ($55/h, $115/h)")
    for label, c, y, fee, part in (
        ("average EQIP $53k, 20%", 53e3, 3, .20, 0), ("typical EQIP $24k, 20%", 24e3, 3, .20, 0),
        ("large CSP $150k, 20%", 150e3, 5, .20, 0), ("large CSP, 20%, partner keeps 30%", 150e3, 5, .20, .3),
        ("large CSP $150k, 10%", 150e3, 5, .10, 0)):
        print(f"  {label:36}", *(round(breakeven_wins(c, y, fee, w, partner=part), 1) for w in (55, 115)))
    print("  flat $3,000 per farm: farms needed at $55/h", round(FIXED / (3000 - HOURS * 55)), "| at $115/h never")

    print("CASH $k per year and lowest point, large CSP $150k, 20% fee, 100 applications, $55/h")
    for w in (.14, .25, .40):
        print(f"  {w:.0%} win", *cash(100, 150e3, 5, w, .20, 55))
    print("  40 applications, 30% win, fixed cost $40k:", *cash(40, 150e3, 5, .30, .20, 55, fixed=40_000))

    print("ODDS OF PROFIT, all inputs varied together")
    big, ordinary = (110e3, 190e3, 150e3), (40e3, 65e3, 53e3)
    west, avg = (.12, .65, .30), (.13, .43, .25)
    for label, args in {
        "average EQIP farms, 20%": (100, ordinary, 3, avg, .20),
        "large CSP, 20%": (100, big, 5, west, .20),
        "large CSP, 20%, partner keeps 30%": (100, big, 5, west, .20, .3),
        "large CSP, 10%": (100, big, 5, west, .10),
        "large CSP, $1,500 upfront + 10%": (100, big, 5, west, .10, 0, 1500),
        "firm pays $3,000 flat, 100 farms": (100, big, 5, avg, 0, 0, 3000),
        "firm pays $3,000 flat, 200 farms": (200, big, 5, avg, 0, 0, 3000),
        "firm pays $4,500 flat, 100 farms": (100, big, 5, avg, 0, 0, 4500),
        "small start: 40 large CSP, 20%": (40, big, 5, west, .20, 0, 0, (30e3, 60e3, 40e3)),
        "bad-year test: large CSP, 12-18% win": (100, big, 5, (.12, .18, .15), .20),
    }.items():
        print(f"  {label:38}", simulate(*args))
