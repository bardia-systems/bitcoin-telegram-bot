import requests
import time

TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"

url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"

response = requests.get(url)

veri = response.json()

fiyat = veri["bitcoin"]["usd"]

url_telegram = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

while True:
    if fiyat > 50000:

        mesaj = f"🚀 Bitcoin {fiyat} USD oldu!"

        requests.post(
            url_telegram,
            data={
                "chat_id": CHAT_ID,
                "text": mesaj
            }
        )


        print("Mesaj gönderildi.")

    time.sleep(60)







