import argparse
from datetime import datetime, time
from zoneinfo import ZoneInfo

from dashboard import show_dashboard
from analysis import analyze_watchlist
from trader import buy_recommendations, sell


IST = ZoneInfo("Asia/Kolkata")

TRADING_START = time(9, 15)
TRADING_END = time(15, 15)

def is_trading_allowed():
    now = datetime.now(IST)
    current_time = now.time()
    weekday = now.weekday()

    # M = 0
    # T = 1
    # W = 2
    # TH = 3
    # FR = 4
    # SA = 5
    # SU = 6

    if weekday >= 5:
        print(
            "Trading is not allowed on Weekends"
        )
        return False

    if current_time < TRADING_START:
        print(
            "Trading is not allowed before 9:15 am"
        )
        return False

    if current_time > TRADING_END:
        print(
            "Trading is not allowed after 3:15 pm"
        )
        return False

    return True


def main():
    parser = argparse.ArgumentParser(
        description="Personal Zerodha Assistant"
    )

    sub = parser.add_subparsers(
        dest="command",
        required=True,
    )

    sub.add_parser(
        "dashboard",
        help="Show portfolio dashboard",
    )

    sub.add_parser(
        "analyze",
        help="Analyze watchlist"
    )

    buy_parser = sub.add_parser(
        "buy",
        help="Buy recommended stocks",
    )

    buy_parser.add_argument(
        "--quantity",
        "-q",
        type = int,
        default = 1,
        help = "Quantity to buy for each stock"
    )

    buy_parser.add_argument(
        "--type",
        choices=["intra", "longterm"],
        default="longterm",
        help = "Trade type: intra or longterm"
    )

    sell_parser = sub.add_parser(
        "sell",
        help = "Sell a stock"
    )

    sell_parser.add_argument(
        "symbol",
        type = str,
        help = "Stock Symbol e.g. INFY"
    )

    sell_parser.add_argument(
        "quantity",
        type = int,
        help = "Quantity to suv run python main.py dashbordell"
    )

    sell_parser.add_argument(
        "--type",
        choices=["intra", "longterm"],
        required=True,
        help = "Trade type: intra or longterm"
    )

    args = parser.parse_args()

    if args.command == "dashboard":
        show_dashboard()

    elif args.command == "analyze":
        analyze_watchlist()

    elif args.command == "buy":

        if not is_trading_allowed():
            return

        buy_recommendations(
            quantity = args.quantity,
            trade_type = args.type,
        )

    elif args.command == "sell":

        if not is_trading_allowed():
            return

        sell(
            symbol=args.symbol,
            quantity = args.quantity,
            trade_type = args.type,
        )



if __name__ == "__main__":
    main()