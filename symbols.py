import requests

url = "https://api.binance.com/api/v3/exchangeInfo"

response = requests.get(url)
response = response.json()

#print(len(response["symbols"]))

print(response["symbols"][0]["symbol"])