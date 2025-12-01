import requests
import pandas as pd
import os

def fetch_binance(symbol="BTCUSDT", interval="1d", limit=1000):
    url = "https://api.binance.com/api/v3/klines"
    params = {"symbol": symbol, "interval": interval, "limit": limit}
    response = requests.get(url, params=params)
    response.raise_for_status()  # Raise error if request fails
    data = response.json()
    

    # Convert to DataFrame
    df = pd.DataFrame(data, columns=[
        "open_time","open","high","low","close","volume",
        "close_time","quote_asset_volume","num_trades",
        "taker_base_volume","taker_quote_volume","ignore"
    ])

    print(df.head())

    # Convert types
    df["open_time"] = pd.to_datetime(df["open_time"], unit='ms')
    df["close_time"] = pd.to_datetime(df["close_time"], unit='ms')
    numeric_cols = ["open","high","low","close","volume"]
    for col in numeric_cols:
        df[col] = df[col].astype(float)

    return df  # Return the DataFrame

def save_to_csv(df, filename="btcusdt_1d_raw.csv"):
    """
    Save DataFrame to data/raw/ folder.
    """
    os.makedirs("data/raw", exist_ok=True)
    filepath = os.path.join("data/raw", filename)
    df.to_csv(filepath, index=False)
    print(f"Saved {len(df)} rows to {filepath}")

# Example usage
if __name__ == "__main__":
    df = fetch_binance()
    save_to_csv(df)
