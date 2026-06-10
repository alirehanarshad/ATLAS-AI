from flask import Flask, request, jsonify
import logging

app = Flask(__name__)

# Configure logging to write to a file
logging.basicConfig(filename='webhook_server.log', level=logging.INFO,
                    format='%(asctime)s %(levelname)s: %(message)s')

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    if data:
        print(f"Received trade signal: {data}")
        logging.info(f"Received trade signal: {data}")
        return jsonify({"status": "success", "received": data}), 200
    else:
        return jsonify({"status": "error", "message": "No JSON data received"}), 400

if __name__ == '__main__':
    print("Starting dummy webhook server on port 5000...")
    app.run(port=5000)
