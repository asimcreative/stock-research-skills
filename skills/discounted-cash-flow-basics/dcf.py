"""Simple two-stage discounted cash flow with a sensitivity table.

Every input is an assumption chosen by the user. The output is an estimate
that moves a lot when the inputs move; it is not a fair value or a price target.

Example:
    python dcf.py --fcf 100 --growth 0.06 --years 5 --discount 0.10 \
        --terminal 0.02 --net-debt 300 --shares 50
"""
import argparse


def enterprise_value(fcf, growth, years, discount, terminal):
    if terminal >= discount:
        raise ValueError("terminal growth must be below the discount rate")
    total = 0.0
    flow = fcf
    for year in range(1, years + 1):
        flow *= 1 + growth
        total += flow / (1 + discount) ** year
    terminal_value = flow * (1 + terminal) / (discount - terminal)
    pv_terminal = terminal_value / (1 + discount) ** years
    return total + pv_terminal, pv_terminal


def main():
    p = argparse.ArgumentParser(description="Two-stage DCF with sensitivity table")
    p.add_argument("--fcf", type=float, required=True, help="last year free cash flow to the firm")
    p.add_argument("--growth", type=float, required=True, help="yearly growth in stage one, e.g. 0.06")
    p.add_argument("--years", type=int, default=5, help="length of stage one in years")
    p.add_argument("--discount", type=float, required=True, help="discount rate, e.g. 0.10")
    p.add_argument("--terminal", type=float, required=True, help="growth after stage one, e.g. 0.02")
    p.add_argument("--net-debt", type=float, default=0.0, help="net debt and other claims (negative for net cash)")
    p.add_argument("--shares", type=float, default=0.0, help="diluted share count, same units as the cash flows")
    a = p.parse_args()

    ev, pv_terminal = enterprise_value(a.fcf, a.growth, a.years, a.discount, a.terminal)
    equity = ev - a.net_debt
    print(f"Enterprise value: {ev:,.1f}")
    print(f"Share of value from the terminal value: {pv_terminal / ev:.0%}")
    print(f"Equity value: {equity:,.1f}")
    if a.shares > 0:
        print(f"Per share: {equity / a.shares:,.2f}")

    print("\nEquity value per share by discount rate (rows) and terminal growth (columns)")
    steps = (-0.01, 0.0, 0.01)
    header = "".join(f"{a.terminal + s:>10.1%}" for s in steps)
    print(f"{'':>8}{header}")
    for ds in steps:
        rate = a.discount + ds
        row = []
        for ts in steps:
            tg = a.terminal + ts
            if tg >= rate:
                row.append(f"{'n/a':>10}")
                continue
            value, _ = enterprise_value(a.fcf, a.growth, a.years, rate, tg)
            per = (value - a.net_debt) / a.shares if a.shares > 0 else value - a.net_debt
            row.append(f"{per:>10,.2f}")
        print(f"{rate:>8.1%}" + "".join(row))


if __name__ == "__main__":
    main()
