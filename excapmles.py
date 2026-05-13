import requests

url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"

response = requests.get(url=url)

print (response)
print(response.text)
print(type (response))

print(response.json())
print(f"Sembol: {response.json()["symbol"]} - Değeri: {response.json()["price"]}")

a = "haluk"
b = " Akkaya"
a = a.upper()
c = a+b
print(c)