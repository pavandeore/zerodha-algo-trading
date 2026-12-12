from kite_client import get_kite

def show_dashboard():
    kite = get_kite()

    holdings = kite.holdings()

    total_invested = 0
    total_current = 0
    total_pnl = 0

    print("\n" + "=" *92)
    print(" PORTFOLIO HOLDINGS")
    print("=" *92)

    print(
        f"{'Symbol':<18}"
        f"{'Qty':>6}"
        f"{'AVG Price':>14}"
        f"{'LTP':>14}"
        f"{'Value':>16}"
        f"{'P&L':>16}"
    )
    print("-"*92)

    for h in holdings:
        invested = h["average_price"] * h["quantity"]
        current = h["last_price"] * h["quantity"]

        total_invested += invested
        total_current += current
        total_pnl += h["pnl"]

        print(
            f"{h['tradingsymbol']:<18}"
            f"{h['quantity']:>6}"
            f"{h['average_price']:>14,.2f}"
            f"{h['last_price']:>14,.2f}"
            f"{current:>16,.2f}"
            f"{h['pnl']:>16,.2f}"
        )

    overall_return = (
        (total_pnl / total_invested) * 100
        if total_invested
        else 0
    )

    print("=" *92)
    print(f"{'Total Invested':<25}: INR {total_invested:>15,.2f}")
    print(f"{'Current Value':<25}: INR {total_current:>15,.2f}")
    print(f"{'Overall Profit/Loss':<25}: INR {total_pnl:>15,.2f}")
    print(f"{'Overall Return':<25}: {overall_return:>15,.2f}")
    print("=" *92)

    winner = max(holdings, key=lambda h:h['pnl'])
    loser = min(holdings, key=lambda h:h['pnl'])
    largest = max(
        holdings,
        key=lambda h: h["last_price"] * h["quantity"],
    )
    largest_value = largest["last_price"] * largest["quantity"]

    print("\n\n POFOLIO INSIGHTS")
    print("-"*50)
    print(f"{'Stocks Held':<28}: {len(holdings)}")
    print(
        f"{'Largest Holding':<28}:"
        f"{largest['tradingsymbol']} (INR {largest_value:,.2f})"
    )
    print(
        f"{'Best Performaer':<28}:"
        f"{winner['tradingsymbol']} (INR {winner['pnl']:,.2f})"
    )
    print(
        f"{'Worst Performer':<28}:"
        f"{loser['tradingsymbol']} (INR {loser['pnl']:,.2f})"
    )
    print("-"*50)
    show_live_positions(kite)


def show_live_positions(kite):
    positions = kite.positions()
    net_positions = positions.get("net", [])

    # only show positions that are currently open
    open_positions = [
        p for p in net_positions
        if int(p.get("quantity", 0)) != 0
    ]

    print("\n\n" + "=" * 95)
    print("LIVE POSITIONS")
    print("="*95)

    if not open_positions:
        print("No open positions currently")
        print("="*95)
        return

    print(
        f"{'Symbol':<16}"
        f"{'Product':<10}"
        f"{'Qty':>8}"
        f"{'Avg Price':>14}"
        f"{'LTP':>14}"
        f"{'P&L':>14}"
    )

    print("-"*95)

    total_pnl = 0

    for p in open_positions:
        symbol = p['tradingsymbol']
        product = p["product"]
        quantity = p["quantity"]
        avg_price = p["average_price"]
        ltp = p["last_price"]
        pnl = p["pnl"]

        total_pnl += pnl

        print(
            f"{symbol:<16}"
            f"{product:<10}"
            f"{quantity:>8}"
            f"{avg_price:>14,.2f}"
            f"{ltp:>14,.2f}"
            f"{pnl:>14,.2f}"
        )

    print("-"*95)
    print(f"{'Total P&L ':<62}{total_pnl:>14.2f}")
    print("-"*95)


if __name__ == "__main__":
    show_dashabord()