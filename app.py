from flask import Flask, render_template, request, jsonify
import requests
import time

app = Flask(__name__)

# --- Constants ---

SYMBOLS = {
    "USD": "$",
    "EUR": "€",
    "INR": "₹",
    "AUD": "A$",
    "CAD": "C$",
    "SGD": "S$",
    "CHF": "CHF",
    "MYR": "RM",
    "JPY": "¥",
    "CNY": "¥",
    "GBP": "£"
}

FALLBACK_RATES = {
    "USD": 1.347989,
    "EUR": 1.143966,
    "INR": 122.306898,
    "AUD": 1.903940,
    "CAD": 1.844858,
    "SGD": 1.707366,
    "CHF": 1.045458,
    "MYR": 5.261102,
    "JPY": 209.030631,
    "CNY": 9.313144,
    "GBP": 1.0
}

# --- Live Rates (cached) ---

cached_rates = None
last_fetched = 0

def get_rates():
    global cached_rates, last_fetched
    # Refresh every hour
    if not cached_rates or time.time() - last_fetched > 3600:
        try:
            res = requests.get("https://open.er-api.com/v6/latest/GBP", timeout=5)
            data = res.json()
            if data.get("result") == "success":
                cached_rates = {k: v for k, v in data["rates"].items() if k in SYMBOLS}
                last_fetched = time.time()
            else:
                cached_rates = FALLBACK_RATES
        except Exception:
            cached_rates = FALLBACK_RATES
    return cached_rates

# --- Routes ---

@app.route("/")
def home():
    rates = get_rates()
    currencies = [{"code": code, "symbol": SYMBOLS[code]} for code in rates]
    return render_template("index.html", currencies=currencies)

@app.route("/convert")
def convert():
    try:
        amount = float(request.args.get("amount"))
        cur1 = request.args.get("from").upper()
        cur2 = request.args.get("to").upper()

        rates = get_rates()

        if cur1 not in rates or cur2 not in rates:
            return jsonify({"error": "Invalid currency"}), 400

        converted = round((amount / rates[cur1]) * rates[cur2], 2)

        return jsonify({
            "result": converted,
            "symbol": SYMBOLS[cur2],
            "from": cur1,
            "to": cur2,
            "amount": amount,
            "from_symbol": SYMBOLS[cur1]
        })

    except (TypeError, ValueError):
        return jsonify({"error": "Invalid input"}), 400


if __name__ == "__main__":
    app.run(debug=True)
