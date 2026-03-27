import random

stocks = ["AAPL", "TSLA", "GOOG", "MSFT"]

def get_market_data():
    data = []
    for stock in stocks:
        data.append({
            "symbol": stock,
            "price": random.randint(90, 200),
            "prev_price": random.randint(80, 190),
            "trend": random.choice(["up", "down", "sideways"]),
            "volatility": random.uniform(0.1, 1.0),
            "news": random.choice([
                "strong earnings growth",
                "market uncertainty rising",
                "stable performance"
            ])
        })
    return data
