import os
import requests

TELEGRAM_TOKEN = os.environ.get("TG_TOKEN")
CHAT_ID = os.environ.get("TG_CHAT_ID")

# Apni pasand ke target prices yahan set karein (USD mein)
TARGETS = {
    "bitcoin": 95000,
    "ethereum": 3500,
    "solana": 200
}

def send_telegram_alert(message):
    if not TELEGRAM_TOKEN or not CHAT_ID:
        print("Telegram credentials missing!")
        return
    url = f"https://telegram.org{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message, "parse_mode": "Markdown"}
    requests.post(url, json=payload)

def check_prices():
    ids = ",".join(TARGETS.keys())
    url = f"https://coingecko.com{ids}&vs_currencies=usd"
    
    try:
        response = requests.get(url, timeout=10).json()
        alerts = []

        for coin, target_price in TARGETS.items():
            current_price = response.get(coin, {}).get("usd")
            if current_price:
                print(f"{coin.capitalize()}: ${current_price} (Target: ${target_price})")
                if current_price >= target_price:
                    alerts.append(f"🚀 *{coin.upper()}* ne target cross kar liya!\nCurrent Price: *${current_price:,}* (Target: ${target_price:,})")

        if alerts:
            send_telegram_alert("\n\n".join(alerts))
            
    except Exception as e:
        print(f"Error fetching prices: {e}")

if __name__ == "__main__":
    check_prices()
