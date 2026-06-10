import os
from data_engine import fetch_market_data, format_data_for_llm
from agent import analyze_market_and_generate_signal
from execution import execute_trade_signal
from dotenv import load_dotenv
import time
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

load_dotenv()

def run_trading_loop():
    symbol = os.getenv('TRADING_SYMBOL', 'BTC/USDT')
    webhook_url = os.getenv('WEBHOOK_URL', 'http://localhost:5000/webhook')

    logger.info("--- Starting AlphaAgent Phase 1 MVP Loop ---")

    try:
        # 1. Fetch Market Data
        logger.info(f"Fetching market data for {symbol}...")
        df = fetch_market_data(symbol=symbol, timeframe='15m', limit=20)
        if df is None or df.empty:
            logger.error("Failed to fetch market data.")
            return

        market_data_str = format_data_for_llm(df)

        # 2. Analyze & Generate Signal
        logger.info("Analyzing market data with LLM agent...")
        signal = analyze_market_and_generate_signal(market_data_str)

        if signal:
            logger.info(f"Agent Signal: {signal['action']} | Reasoning: {signal.get('reasoning')}")

            # 3. Execute Signal via Webhook
            if signal['action'] != 'HOLD':
                logger.info(f"Executing signal to {webhook_url}...")
                execute_trade_signal(signal, webhook_url)
            else:
                logger.info("Signal is HOLD, skipping execution.")
        else:
            logger.error("Failed to generate signal.")

    except Exception as e:
        logger.error(f"An unexpected error occurred in the trading loop: {e}")

    logger.info("--- Loop Complete ---")

if __name__ == "__main__":
    run_trading_loop()
