import sys
import requests

args = sys.argv
arg_count = len(args)
try:
    if arg_count != 2:
        sys.exit("Invalid argument")

    n = float(args[1])

    response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json").json()
    bitcoin_value = response["bpi"]["USD"]["rate_float"]
    amount = bitcoin_value * n
    print(f"${amount:,.4f}", end="")

except (requests.RequestException, ValueError):
    sys.exit("Something wrong!")
