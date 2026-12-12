from kiteconnect import KiteConnect

from analysis import analyze_watchlist
from kite_client import get_kite

def get_product(trade_type: str):

    trade_type = trade_type.strip().lower()

    if trade_type == "intra":
        return KiteConnect.PRODUCT_MIS

    if trade_type == "longterm":
        return KiteConnect.PRODUCT_CNC

    return ValueError(
        f"Invalid trade type: {trade_type}."
        "Expected intra or longterm"
    )
    


def buy_recommendations(
    quantity: int,
    trade_type: str,
):
    if quantity <= 0:
        raise ValueError("Quanity must be greater than 0")

    kite = get_kite()
    product = get_product(trade_type)
    recommendations = analyze_watchlist()

    buys = [
        r
        for r in recommendations
        if r["action"] == "BUY"
    ]

    if not buys:
        print("Nothing to buy")
        return

    print("\n Stocks to buy")
    print("-------------------")

    for stock in buys:
        print(
            f"{stock['symbol']}"
            f"[{trade_type.upper()}]"
            f"Qty: {quantity}"
        )

    confirm = input("\n Proceed? (y/N)")

    if confirm.strip().lower() != "y":
        print("Cancelled!")
        return 

    
    print()

    order_ids = []

    for stock in buys:
        symbol = stock["symbol"]
        print(
            f"Buying {symbol}"
        )

        try: 
            order_id = kite.place_order(
               variety = KiteConnect.VARIETY_REGULAR,
               exchange = KiteConnect.EXCHANGE_NSE,
               tradingsymbol = symbol,
               transaction_type = KiteConnect.TRANSACTION_TYPE_BUY,
               quantity = quantity,
               product = product,
               order_type = KiteConnect.ORDER_TYPE_MARKET,
               validity = KiteConnect.VALIDITY_DAY,
               market_protection = KiteConnect.MARKET_PROTECTION_AUTO,
            )

            print(f" BUY order placed: {order_id}")

            order_ids.append(order_id)

        except Exception as e:
            print(
                f" x Failed to buy {symbol}: {e}"
            )
    return order_ids


def sell(
    symbol: str,
    quantity: int,
    trade_type: str
):

    if quantity <= 0: 
        raise ValueError("Quanity must be greater than 0")

    
    kite = get_kite()
    product = get_product(trade_type)
    symbol = symbol.strip().upper()

    print(
        f"Selling {symbol} "
        f"[{trade_type.upper()}] "
        f"Qty: {quantity}"
    )

    try:
        order_id = kite.place_order(
            variety = KiteConnect.VARIETY_REGULAR,
            exchange = KiteConnect.EXCHANGE_NSE,
            tradingsymbol = symbol,
            transaction_type = KiteConnect.TRANSACTION_TYPE_SELL,
            quantity = quantity,
            product = product,
            order_type = KiteConnect.ORDER_TYPE_MARKET,
            validity = KiteConnect.VALIDITY_DAY,
            market_protection = KiteConnect.MARKET_PROTECTION_AUTO,
        )

        print(f" SELL order placed: {order_id}")

        return order_id

    except Exception as e:
        print(
            f"x Failed to sell {symbol}: {e}"
        )

        return None
   