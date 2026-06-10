import requests
import json

def execute_trade_signal(signal, webhook_url):
    """
    Sends the structured JSON trade signal to the specified webhook URL.
    """
    if not signal or signal.get('action') == 'HOLD':
        print("Signal is HOLD or None. No execution sent.")
        return None

    try:
        headers = {'Content-Type': 'application/json'}
        response = requests.post(webhook_url, data=json.dumps(signal), headers=headers)

        if response.status_code == 200:
            print(f"Successfully sent signal to webhook: {signal['action']} {signal['ticker']}")
            return response.json()
        else:
            print(f"Failed to send signal. Status code: {response.status_code}")
            return None
    except Exception as e:
        print(f"Error during execution: {e}")
        return None

if __name__ == "__main__":
    dummy_signal = {
        "action": "BUY",
        "ticker": "BTCUSD",
        "contracts": 0.1,
        "tp": 65000,
        "sl": 60000,
        "reasoning": "Test signal"
    }
    execute_trade_signal(dummy_signal, "http://localhost:5000/webhook")
