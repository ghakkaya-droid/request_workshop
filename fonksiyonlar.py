import requests

def calling_stock(symbol):
    try:
        url = "https://api.binance.com/api/v3/ticker/price?symbol="
        symbol = symbol.upper()
        url = url + symbol + "USDT"
        response = requests.get(url)
        response = response.json()
        currency = response['symbol']
        price = response['price']
        return currency,float(price)
    except:
        return None