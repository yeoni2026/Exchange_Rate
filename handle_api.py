import os
from dotenv import load_dotenv
import requests

load_dotenv()
api_key = os.getenv("EXCHANGE_RATE_API_KEY")

def get_exchange_rate(from_currency, to_currency):
    url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{from_currency}"
    response = requests.get(url)
    data = response.json()
    return data["conversion_rates"][f"{to_currency}"]