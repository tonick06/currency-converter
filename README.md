[README.md](https://github.com/user-attachments/files/25459693/README.md)
# 💱 Currency Converter

A live currency converter web app built with Python and Flask. Fetches real-time exchange rates and converts between 11 major currencies instantly in the browser.

## Features

- Live exchange rates fetched from open.er-api.com
- Rates cached and refreshed every hour
- Instant conversion — no page reload needed
- Swap currencies with one click
- Fallback to hardcoded rates if API is unavailable

## Supported Currencies

GBP, USD, EUR, INR, AUD, CAD, SGD, CHF, MYR, JPY, CNY

## How to Run

**1. Clone the repo**
```
git clone https://github.com/tonick06/currency-converter.git
cd currency-converter
```

**2. Install dependencies**
```
pip install flask requests
```

**3. Run the app**
```
python app.py
```

**4. Open your browser and go to**
```
http://localhost:5000
```

## Project Structure

```
currency_app/
├── app.py              # Flask backend & API logic
└── templates/
    └── index.html      # Frontend UI
```

## Built With

- [Python](https://python.org)
- [Flask](https://flask.palletsprojects.com)
- [Open Exchange Rates API](https://open.er-api.com)
