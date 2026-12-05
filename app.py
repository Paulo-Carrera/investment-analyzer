import yfinance as yf


def analyze_stock():
    ticker = input("\nEnter Stock Ticker: ").upper()

    try:
        stock = yf.Ticker(ticker)

        info = stock.info

        print("\n=== Stock Information ===")

        print(f"Company: {info.get('longName', 'N/A')}")
        print(f"Current Price: ${info.get('currentPrice', 'N/A')}")
        print(f"Sector: {info.get('sector', 'N/A')}")

        market_cap = info.get("marketCap")

        if market_cap:
            print(f"Market Cap: ${market_cap:,.0f}")
        else:
            print("Market Cap: N/A")

        history = stock.history(period="1y")

        if history.empty:
            print("\nNo historical data available.")
            return

        close = history["Close"]

        current_price = close.iloc[-1]
        ma50 = close.rolling(50).mean().iloc[-1]
        ma200 = close.rolling(200).mean().iloc[-1]

        print("\n=== Trend Analysis ===")

        print(f"Current Price: ${current_price:.2f}")
        print(f"50-Day Average: ${ma50:.2f}")
        print(f"200-Day Average: ${ma200:.2f}")

        if current_price > ma50 and current_price > ma200:
            print("\nTrend: Bullish")
            print("Description: The stock is trading above both its short-term and long-term averages.")
            print("This generally suggests upward momentum and growing investor confidence.")

        elif current_price < ma50 and current_price < ma200:
            print("\nTrend: Bearish")
            print("Description: The stock is trading below both its short-term and long-term averages.")
            print("This generally suggests downward momentum and weaker investor sentiment.")

        else:
            print("\nTrend: Neutral")
            print("Description: The stock is showing mixed signals.")
            print("It may be transitioning between an uptrend and downtrend, or moving sideways.")

        print("\n=== Education Corner ===")
        print("50-Day Average = Short-term trend")
        print("200-Day Average = Long-term trend")
        print("Price Above Both Averages = Generally a positive sign")
        print("Price Below Both Averages = Generally a negative sign")
        print("Remember: This is not investment advice, just trend analysis.")

    except Exception as e:
        print(f"\nError: {e}")



def main():
    print("Welcome to Trading Platform!")

    while True:
        print("\n--- Main Menu ---")
        print("1. Analyze Stock")
        print("2. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            analyze_stock()

        elif choice == "2":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()