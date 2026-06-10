import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
API_KEY = os.getenv('GOOGLE_API_KEY')

if API_KEY:
    genai.configure(api_key=API_KEY)
else:
    print("Warning: GOOGLE_API_KEY not found in environment variables.")

def analyze_market_and_generate_signal(market_data_str):
    """
    Sends market data to Gemini and returns a structured trade signal.
    Falls back to mock implementation if API quota is exceeded or fails.
    """
    if not API_KEY:
        return mock_analyze_market(market_data_str)

    try:
        model = genai.GenerativeModel('gemini-2.0-flash')

        prompt = f"""
        You are an expert crypto trader and analyst.
        Analyze the following OHLCV data and provide a trade signal.

        Data:
        {market_data_str}

        Output ONLY a JSON object with the following fields:
        - action: "BUY", "SELL", or "HOLD"
        - ticker: "BTCUSD"
        - contracts: a number (e.g., 0.1)
        - tp: Take Profit price (number)
        - sl: Stop Loss price (number)
        - reasoning: A brief explanation of your decision.

        Ensure the JSON is valid.
        """

        response = model.generate_content(prompt)
        text_response = response.text.strip()

        # Extract JSON from response text
        if "```json" in text_response:
            text_response = text_response.split("```json")[1].split("```")[0].strip()
        elif "```" in text_response:
             text_response = text_response.split("```")[1].split("```")[0].strip()

        signal = json.loads(text_response)
        return signal
    except Exception as e:
        print(f"API Error or Quota exceeded, falling back to mock: {e}")
        return mock_analyze_market(market_data_str)

def mock_analyze_market(market_data_str):
    """
    Mocks the LLM analysis and returns a structured trade signal.
    """
    if "C=" in market_data_str:
        try:
            last_line = market_data_str.strip().split('\n')[-1]
            close_price_str = last_line.split('C=')[1].split(',')[0]
            close_price = float(close_price_str)

            signal = {
                "action": "BUY",
                "ticker": "BTCUSD",
                "contracts": 0.1,
                "tp": round(close_price * 1.02, 2),
                "sl": round(close_price * 0.98, 2),
                "reasoning": f"Simulated bullish momentum detected at {close_price}. (Mocked Signal)"
            }
            return signal
        except Exception as e:
            print(f"Mock error: {e}")

    return {
        "action": "HOLD",
        "ticker": "BTCUSD",
        "contracts": 0,
        "tp": 0,
        "sl": 0,
        "reasoning": "Neutral market conditions or data parsing error. (Mocked Signal)"
    }

if __name__ == "__main__":
    sample_data = "2026-06-10 02:15:00: O=61576.6, H=61576.6, L=61352.5, C=61430.3, V=0.08793383"
    print(analyze_market_and_generate_signal(sample_data))
