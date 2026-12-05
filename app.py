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
        print(f"Market Cap: {info.get('marketCap', 'N/A')}")

    except Exception as e:
        print(f"Error: {e}")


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
            print("Invalid option")


if __name__ == "__main__":
    main()