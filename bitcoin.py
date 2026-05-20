import requests
import sys

if len(sys.argv) != 2:
    sys.exit("Missing command line argument")

try:
    bitcoin = float(sys.argv[1])

except requests.RequestException:
    sys.exit("Command-line argument is not a number")

try:
    url = ("https://rest.coincap.io/v3/assets/bitcoin?apiKey=a1a5aa308da83a136eab5565c11000f05f8b4da8b794d2ae6f4f4cab91cddce1")
    r = requests.get(url)
    data = r.json()
    price = float(data["data"]["priceUsd"])
    total = bitcoin * price
    print(f"${total:,.4f}")
except requests.RequestException:
    sys.exit("Request failed")
