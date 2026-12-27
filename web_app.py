from flask import Flask, render_template, request
import yfinance as yf
import plotly.graph_objs as go

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    results = None

    if request.method == "POST":

        ticker = request.form["ticker"].upper()

        try:
            stock = yf.Ticker(ticker)

            info = stock.info
            history = stock.history(period="1y")

            close = history["Close"]

            current_price = float(close.iloc[-1])

                        # Momentum Analysis

            one_month_price = float(close.iloc[-21])
            three_month_price = float(close.iloc[-63])
            six_month_price = float(close.iloc[-126])

            one_month_return = ((current_price - one_month_price) / one_month_price) * 100
            three_month_return = ((current_price - three_month_price) / three_month_price) * 100
            six_month_return = ((current_price - six_month_price) / six_month_price) * 100

            ma50 = float(close.rolling(50).mean().iloc[-1])
            ma200 = float(close.rolling(200).mean().iloc[-1])

            fig = go.Figure()

            fig.add_trace(
                go.Scatter(
                    x=history.index,
                    y=history["Close"],
                    mode="lines",
                    name="Price"
                )
            )

            fig.add_trace(
                go.Scatter(
                    x=history.index,
                    y=history["Close"].rolling(50).mean(),
                    mode="lines",
                    name="50-Day MA"
                )
            )

            fig.add_trace(
                go.Scatter(
                    x=history.index,
                    y=history["Close"].rolling(200).mean(),
                    mode="lines",
                    name="200-Day MA"
                )
            )

            fig.update_layout(
    template="plotly_dark",

    height=450,

    autosize=True,

    margin=dict(
        l=20,
        r=20,
        t=40,
        b=20
    ),

    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
)

            chart_html = fig.to_html(
                full_html=False
            )

            # Trend
            if current_price > ma50 and current_price > ma200:
                trend = "Bullish"
            elif current_price < ma50 and current_price < ma200:
                trend = "Bearish"
            else:
                trend = "Neutral"

            # Risk
            volatility = float(close.pct_change().std() * 100)

            if volatility < 2:
                risk = "Low"
                risk_score = 2

            elif volatility < 4:
                risk = "Medium"
                risk_score = 1

            else:
                risk = "High"
                risk_score = 0

            # Score
            trend_score = 0

            if current_price > ma50:
                trend_score += 1

            if current_price > ma200:
                trend_score += 1

            momentum_score = 0

            if six_month_return > 20:
                momentum_score = 2
            elif six_month_return > 0:
                momentum_score = 1
            
            overall_score = trend_score + risk_score + momentum_score
            
            investment_score = round((overall_score / 6) * 10)

                        # Trend Description

            if trend == "Bullish":
                trend_description = (
                    "The stock is trading above both its short-term and long-term averages. "
                    "This generally suggests upward momentum and growing investor confidence."
                )

            elif trend == "Bearish":
                trend_description = (
                    "The stock is trading below both its short-term and long-term averages. "
                    "This generally suggests downward momentum and weaker investor sentiment."
                )

            else:
                trend_description = (
                    "The stock is showing mixed signals. "
                    "It may be transitioning between trends or moving sideways."
                )

            # Risk Description

            if risk == "Low":
                risk_description = (
                    "Price movements are generally stable with smaller day-to-day swings."
                )

            elif risk == "Medium":
                risk_description = (
                    "Moderate price fluctuations. Expect some ups and downs."
                )

            else:
                risk_description = (
                    "Large price swings are common. Potential rewards and risks are both higher."
                )

            # Overall Summary

            if investment_score >= 8:
                overall_summary = (
                    "Strong trend, healthy momentum, and manageable risk. "
                    "This stock may be worth further research."
                )

            elif investment_score >= 5:
                overall_summary = (
                    "Mixed signals detected. Consider additional research before investing."
                )

            else:
                overall_summary = (
                    "Higher risk or weaker trend. Proceed carefully."
                )

                        # Trend Description

            company = info.get("longName", ticker)

            # Trend Description

            if trend == "Bullish":
                trend_description = (
                    f"{company} is currently trading above both its short-term "
                    f"and long-term moving averages. This suggests positive "
                    f"momentum and growing investor confidence."
                )

            elif trend == "Bearish":
                trend_description = (
                    f"{company} is currently trading below key moving averages. "
                    f"This may indicate weaker momentum and reduced investor confidence."
                )

            else:
                trend_description = (
                    f"{company} is showing mixed trend signals. "
                    f"The stock may be transitioning between trends or moving sideways."
                )

            # Risk Description

            if risk == "Low":
                risk_description = (
                    f"{company} currently demonstrates relatively stable price movements. "
                    f"This may make it more suitable for conservative investors."
                )

            elif risk == "Medium":
                risk_description = (
                    f"{company} experiences moderate price swings. "
                    f"Investors should be prepared for both gains and losses."
                )

            else:
                risk_description = (
                    f"{company} experiences significant volatility. "
                    f"Larger gains may be possible, but so are larger losses."
                )

            # Overall Assessment

            if investment_score >= 8:
                signal = "BUY",
                overall_summary = (
                    f"{company} currently receives an Investment Score of "
                    f"{investment_score}/10. The stock shows a {trend.lower()} trend, "
                    f"{risk.lower()} risk profile, and strong momentum. "
                    f"It may be worth further research before investing."
                )

            elif investment_score >= 5:
                signal = "WATCH",
                overall_summary = (
                    f"{company} currently receives an Investment Score of "
                    f"{investment_score}/10. The stock displays mixed signals. "
                    f"Additional research is recommended before making an investment decision."
                )

            else:
                signal = "AVOID",
                overall_summary = (
                    f"{company} currently receives an Investment Score of "
                    f"{investment_score}/10. The stock shows elevated risk or weaker trend signals. "
                    f"Proceed carefully and perform additional research."
                )

            results = {
                "signal": signal,
                "ticker": ticker,
                "company": company,
                "price": round(current_price, 2),
                "market_cap": info.get("marketCap", "N/A"),
                "sector": info.get("sector", "N/A"),
                "trend": trend,
                "trend_description": trend_description,
                "risk": risk,
                "risk_description": risk_description,
                "score": investment_score,
                "volatility": round(volatility, 2),
                                "one_month_return": round(one_month_return, 2),
                "three_month_return": round(three_month_return, 2),
                "six_month_return": round(six_month_return, 2),
                "overall_summary": overall_summary,
                "chart": chart_html
            }

        except Exception as e:

            results = {
                "error": str(e)
            }

    return render_template("index.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)