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

        volatility = close.pct_change().std() * 100

        print("\n=== Risk Analysis ===")

        print(f"Volatility: {volatility:.2f}%")

        print("\nVolatility measures how much a stock's price moves around.")
        print("Higher volatility means larger price swings and potentially more risk.")

        if volatility < 2:
            print("\nRisk Level: Low")
            print("Description: Price movements are generally stable.")
            print("This stock tends to experience smaller day-to-day swings.")

        elif volatility < 4:
            print("\nRisk Level: Medium")
            print("Description: Moderate price fluctuations.")
            print("Investors should expect some ups and downs.")

        else:
            print("\nRisk Level: High")
            print("Description: Large price swings are common.")
            print("This stock may offer higher rewards, but also greater risks.")

        print("\n=== Risk Education ===")
        print("Low Risk = Typically more stable prices")
        print("Medium Risk = Moderate price swings")
        print("High Risk = Larger gains and losses are possible")
        print("Higher risk does not guarantee higher returns")

            # === Investment Score ===

        trend_score = 0

        if current_price > ma50:
            trend_score += 1

        if current_price > ma200:
            trend_score += 1

        risk_score = 0

        if volatility < 2:
            risk_score = 2
        elif volatility < 4:
            risk_score = 1
        else:
            risk_score = 0

        overall_score = trend_score + risk_score

        investment_score = round((overall_score / 4) * 10)

        print("\n=== Investment Score ===")

        print(f"Score: {investment_score}/10")

        if investment_score >= 8:
            print("\nSummary: Strong trend with relatively low risk.")
            print("This stock may be worth further research.")

        elif investment_score >= 5:
            print("\nSummary: Mixed signals.")
            print("Consider reviewing additional factors before investing.")

        else:
            print("\nSummary: Higher risk or weaker trend.")
            print("Proceed carefully and do additional research.")

        print("\nScore Breakdown:")
        print(f"Trend Score: {trend_score}/2")
        print(f"Risk Score: {risk_score}/2")

            # === Historical Performance ===

        print("\n=== Historical Performance ===")

        start_price = close.iloc[0]
        end_price = close.iloc[-1]

        percent_return = ((end_price - start_price) / start_price) * 100

        starting_investment = 1000
        current_value = starting_investment * (end_price / start_price)
        profit = current_value - starting_investment

        print(f"If you invested ${starting_investment:,} one year ago:")

        print(f"Current Value: ${current_value:,.2f}")
        print(f"Profit/Loss: ${profit:,.2f}")
        print(f"Return: {percent_return:.2f}%")

        print("\n=== Stock Health Metrics ===")

        pe_ratio = info.get("trailingPE", "N/A")
        dividend_yield = info.get("dividendYield")
        fifty_two_week_high = info.get("fiftyTwoWeekHigh", "N/A")
        fifty_two_week_low = info.get("fiftyTwoWeekLow", "N/A")

        print(f"P/E Ratio: {pe_ratio}")

        if dividend_yield:
            print(f"Dividend Yield: {dividend_yield * 100:.2f}%")
        else:
            print("Dividend Yield: N/A")

        print(f"52-Week High: ${fifty_two_week_high}")
        print(f"52-Week Low: ${fifty_two_week_low}")

        print("\n=== Metric Education ===")

        print("P/E Ratio compares a company's stock price to its earnings.")
        print("Lower is not always better, but extremely high values may indicate higher expectations.")

        print("\nDividend Yield shows how much income a stock pays investors.")
        print("Not all companies offer dividends.")

        print("\n52-Week High and Low show the highest and lowest prices reached during the last year.")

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