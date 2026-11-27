"""CoinGecko scraper API: DataGuru Python SDK example.

Runs DataGuru's CoinGecko APIs and prints the JSON they return:
  - CoinGecko Coin Details: $0.0022 per successful request ($2.20 per 1,000)
  - CoinGecko Coin Listings: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py coingecko-coin-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def coingecko_coin_details(dg):
    """CoinGecko Coin Details: Get a cryptocurrency's details from its CoinGecko page, including price, rank, market cap, volume, price changes from 1h to 1y, 24h and all-time highs and lows, supply, contract addresses, links, categories and description."""
    return dg.call(
        "coingecko-coin-details",
        coin_url="https://www.coingecko.com/en/coins/bitcoin",
    )


def coingecko_coin_listings(dg):
    """CoinGecko Coin Listings: Get CoinGecko's ranked cryptocurrency list, optionally for one category, with each coin's price, market cap, 24h volume, supply, all-time high and low and 1h/24h/7d/30d/1y price changes in your chosen currency."""
    return dg.call("coingecko-coin-listings")


EXAMPLES = {
    "coingecko-coin-details": coingecko_coin_details,
    "coingecko-coin-listings": coingecko_coin_listings,
}
DEFAULT = ['coingecko-coin-details', 'coingecko-coin-listings']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
