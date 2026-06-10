import ccxt
import pandas as pd
from datetime import datetime

def fetch_market_data(symbol='BTC/USDT', timeframe='15m', limit=100):
    """
    Fetches OHLCV data from an exchange using ccxt.
    """
    try:
        # Try Kraken as an alternative if Binance is restricted
        exchange = ccxt.kraken()
        # Kraken uses BTC/USD or XBT/USDT usually. Let's try to adapt or use a common one.
        # For Kraken, BTC/USDT might be 'BTC/USDT' or 'XBT/USDT'
        if symbol == 'BTC/USDT':
            symbol = 'BTC/USDT' # CCXT usually normalizes this

        ohlcv = exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)

        df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
        df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')

        return df
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None

def format_data_for_llm(df):
    """
    Formats the OHLCV data into a string suitable for LLM analysis.
    """
    if df is None or df.empty:
        return "No data available."

    # We'll provide the last few candles to the LLM
    recent_data = df.tail(10)
    formatted_str = "Recent OHLCV Data (BTC/USDT, 15m):\n"
    for index, row in recent_data.iterrows():
        formatted_str += f"{row['timestamp']}: O={row['open']}, H={row['high']}, L={row['low']}, C={row['close']}, V={row['volume']}\n"

    return formatted_str

if __name__ == "__main__":
    data = fetch_market_data()
    print(format_data_for_llm(data))
