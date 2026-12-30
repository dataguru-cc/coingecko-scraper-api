# CoinGecko Scraper API

Scrape CoinGecko with a JSON API. This repo has working Python examples for DataGuru's CoinGecko scraper APIs: CoinGecko Coin Details and CoinGecko Coin Listings.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## CoinGecko APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [CoinGecko Coin Details](#coingecko-coin-details) | Get a cryptocurrency's details from its CoinGecko page, including price, rank, market cap, volume, price changes from 1h to 1y, 24h and all-time highs and lows, supply, contract addresses, links, categories and description. | $0.0018 | [https://dataguru.cc/apis/coingecko-coin-details/](https://dataguru.cc/apis/coingecko-coin-details/) |
| [CoinGecko Coin Listings](#coingecko-coin-listings) | Get CoinGecko's ranked cryptocurrency list, optionally for one category, with each coin's price, market cap, 24h volume, supply, all-time high and low and 1h/24h/7d/30d/1y price changes in your chosen currency. | $0.0012 | [https://dataguru.cc/apis/coingecko-coin-listings/](https://dataguru.cc/apis/coingecko-coin-listings/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/coingecko-scraper-api.git
cd coingecko-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py coingecko-coin-details
```

## Examples

Every example covers all 2 CoinGecko APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O coingecko.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### CoinGecko Coin Details

Get a cryptocurrency's details from its CoinGecko page, including price, rank, market cap, volume, price changes from 1h to 1y, 24h and all-time highs and lows, supply, contract addresses, links, categories and description.

- Endpoint: `POST https://api.dataguru.cc/api/v1/coingecko/coins/details`
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/coingecko-coin-details/
- Documentation: https://dataguru.cc/documentation/coingecko-coin-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `coin_url` | string | yes | Full CoinGecko coin URL (e.g. https://www.coingecko.com/en/coins/bitcoin). |
| `currency` | string | no | Currency code to quote prices in, e.g. USD, EUR, GBP, BTC (default USD). Allowed: `USD`, `EUR`, `GBP`, `JPY`, `CAD`, `AUD`, `CHF`, `CNY`, `INR`, `KRW`, `BRL`, `RUB`, `TRY`, `HKD`, `SGD`, `MXN`, `SEK`, `NOK`, `DKK`, `PLN`, `ZAR`, `NZD`, `IDR`, `THB`, `PHP`, `MYR`, `VND`, `AED`, `SAR`, `ILS`, `ARS`, `CLP`, `CZK`, `HUF`, `NGN`, `PKR`, `UAH`, `TWD`, `BDT`, `BHD`, `KWD`, `LKR`, `GEL`, `BTC`, `ETH`. |

**Response fields:** `id`, `name`, `symbol`, `slug`, `url`, `image`, `currency`, `rank`, `price`, `percent_change_1h`, `percent_change_24h`, `percent_change_7d`, `percent_change_14d`, `percent_change_30d`, `percent_change_60d`, `percent_change_200d`, `percent_change_1y`, `price_change_24h`, `market_cap`, `market_cap_change_24h`, `fully_diluted_valuation`, `total_value_locked`, `volume_24h`, `high_24h`, `low_24h`, `all_time_high`, `all_time_high_change`, `all_time_high_date`, `all_time_low`, `all_time_low_change`, `all_time_low_date`, `roi_percent`, `circulating_supply`, `total_supply`, `max_supply`, `hashing_algorithm`, `block_time_minutes`, `genesis_date`, `country_origin`, `asset_platform`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/coingecko/coins/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"coin_url": "https://www.coingecko.com/en/coins/bitcoin"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "id": "chainlink",
  "name": "Chainlink",
  "symbol": "LINK",
  "slug": "chainlink",
  "url": "https://www.coingecko.com/en/coins/chainlink",
  "image": "https://coin-images.coingecko.com/coins/images/877/large/Chainlink_Logo_500.png?1760023405",
  "currency": "USD",
  "rank": 17,
  "price": 6.96,
  "percent_change_1h": 0.36225,
  "percent_change_24h": -3.04529,
  "percent_change_7d": -7.23621,
  "percent_change_14d": -24.98527,
  "percent_change_30d": -25.35387,
  "percent_change_60d": -44.63172,
  "percent_change_200d": -21.61224,
  "percent_change_1y": -49.14477,
  "price_change_24h": -0.21862926314833242,
  "market_cap": 5337765226.0,
  "market_cap_change_24h": -3.04529,
  "fully_diluted_valuation": 6960638237.0,
  "total_value_locked": 1578147547.0,
  "volume_24h": 210224336.0,
  "high_24h": 7.28,
  "low_24h": 6.74,
  "all_time_high": 52.7,
  "all_time_high_change": -86.79105,
  "all_time_high_date": "2021-05-09T16:13:57.000Z",
  "all_time_low": 0.148183,
  "all_time_low_change": 4597.33829,
  "all_time_low_date": "2017-11-28T16:00:00.000Z",
  "roi_percent": null,
  "circulating_supply": 766849970.424884,
  "total_supply": 1000000000.0,
  "max_supply": 1000000000.0,
  "hashing_algorithm": null,
  "block_time_minutes": null,
  "genesis_date": "2017-09-16",
  "country_origin": null,
  "asset_platform": "ethereum",
  "sentiment_votes_up_percent": 54.55,
  "watchlist_users": 658904,
  "last_updated": "2026-12-15T13:20:44.000Z",
  "categories": [
    "Infrastructure",
    "Decentralized Finance (DeFi)",
    "Oracle",
    "BNB Chain Ecosystem",
    "Solana Ecosystem"
  ],
  "platforms": [
    {
      "platform": "ethereum",
      "contract_address": "0x514910771af9ca656af840dff83e8264ecf986ca",
      "decimals": 18
    },
    {
      "platform": "monad",
      "contract_address": "0x76f257b1dda5cc71bee4ef637fbdde4c801310a9",
      "decimals": 18
    },
    {
      "platform": "bittensor",
      "contract_address": "0xf09afe78d3c7d359b334d7cb88995751f7ec5e13",
      "decimals": 18
    }
  ],
  "links": {
    "website": [
      "https://chain.link/"
    ],
    "whitepaper": [
      "https://research.chain.link/whitepaper-v2.pdf"
    ],
    "explorers": [
      "https://etherscan.io/token/0x514910771af9ca656af840dff83e8264ecf986ca",
      "https://intel.arkm.com/explorer/token/chainlink",
      "https://ethplorer.io/address/0x514910771af9ca656af840dff83e8264ecf986ca",
      "https://monadscan.com/token/0x76f257b1dda5cc71bee4ef637fbdde4c801310a9",
      "https://taostats.io/subnets/0xf09afe78d3c7d359b334d7cb88995751f7ec5e13/chart"
    ],
    "forums": [
      "https://www.linkedin.com/company/chainlink-labs"
    ],
    "chat": [
      "https://www.instagram.com/chainlinklabs"
    ],
    "announcements": [
      "https://blog.chain.link/"
    ],
    "twitter": [
      "https://x.com/chainlink"
    ],
    "telegram": [
      "https://t.me/chainlinkofficial"
    ],
    "reddit": [
      "https://www.reddit.com/r/Chainlink/"
    ],
    "source_code": [
      "https://github.com/smartcontractkit/chainlink",
      "https://github.com/smartcontractkit/chainlink-ruby"
    ]
  },
  "description": "Chainlink is the industry-standard decentralized oracle network that solves the \"oracle problem\" by connecting smart contracts with real-world data. Blockchains cannot access external information on their own, so Chainlink acts as a secure bridge, enabling smart contracts to react to real-world events using verified, tamper-proof data. It is widely considered one of the first decentralized oracle…",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "CoinGecko Coin Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### CoinGecko Coin Listings

Get CoinGecko's ranked cryptocurrency list, optionally for one category, with each coin's price, market cap, 24h volume, supply, all-time high and low and 1h/24h/7d/30d/1y price changes in your chosen currency.

- Endpoint: `POST https://api.dataguru.cc/api/v1/coingecko/coins/listings`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/coingecko-coin-listings/
- Documentation: https://dataguru.cc/documentation/coingecko-coin-listings/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `category` | string | no | Optional CoinGecko category id to list only that category, e.g. layer-1, decentralized-finance-defi, meme-token. |
| `currency` | string | no | Currency code to quote prices in, e.g. USD, EUR, GBP, BTC (default USD). Allowed: `USD`, `EUR`, `GBP`, `JPY`, `CAD`, `AUD`, `CHF`, `CNY`, `INR`, `KRW`, `BRL`, `RUB`, `TRY`, `HKD`, `SGD`, `MXN`, `SEK`, `NOK`, `DKK`, `PLN`, `ZAR`, `NZD`, `IDR`, `THB`, `PHP`, `MYR`, `VND`, `AED`, `SAR`, `ILS`, `ARS`, `CLP`, `CZK`, `HUF`, `NGN`, `PKR`, `UAH`, `TWD`, `BDT`, `BHD`, `KWD`, `LKR`, `GEL`, `BTC`, `ETH`. |
| `limit` | integer | no | Number of coins to return, starting from the top (1-500). Default: `100`. |
| `sort` | string | no | Rank coins by this field, highest first. Default: `market_cap`. Allowed: `market_cap`, `volume`. |

**Response fields:** `currency`, `sort`, `category`, `returned_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/coingecko/coins/listings" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "currency": "USD",
  "sort": "market_cap",
  "category": null,
  "returned_results": 100,
  "results": [
    {
      "rank": 46,
      "id": "quant-network",
      "name": "Quant",
      "symbol": "QNT",
      "url": "https://www.coingecko.com/en/coins/quant-network",
      "image": "https://coin-images.coingecko.com/coins/images/3370/large/5ZOu7brX_400x400.jpg?1696504070",
      "currency": "USD",
      "price": 116.43,
      "market_cap": 1694359363.0,
      "fully_diluted_valuation": 1700914488.0,
      "volume_24h": 40455286.0,
      "high_24h": 117.51,
      "low_24h": 109.77,
      "price_change_24h": 0.581359,
      "percent_change_1h": 2.4967,
      "percent_change_24h": 0.43039,
      "percent_change_7d": -4.1472,
      "percent_change_30d": -23.3318,
      "percent_change_1y": 51.6389,
      "market_cap_change_24h": 0.47703,
      "circulating_supply": 14556178.164081175,
      "total_supply": 14612493.0,
      "max_supply": 14612493.0,
      "all_time_high": 427.42,
      "all_time_high_change": -72.75994,
      "all_time_high_date": "2021-09-11T01:15:00.000Z",
      "all_time_low": 0.215773,
      "all_time_low_change": 53859.45193,
      "all_time_low_date": "2018-08-22T16:00:00.000Z",
      "roi_percent": 4634.675572693042,
      "last_updated": "2026-12-15T13:03:57.000Z"
    },
    {
      "rank": 67,
      "id": "algorand",
      "name": "Algorand",
      "symbol": "ALGO",
      "url": "https://www.coingecko.com/en/coins/algorand",
      "image": "https://coin-images.coingecko.com/coins/images/4380/large/download.png?1696504978",
      "currency": "USD",
      "price": 0.09968,
      "market_cap": 906012750.0,
      "fully_diluted_valuation": 906016107.0,
      "volume_24h": 101511950.0,
      "high_24h": 0.100633,
      "low_24h": 0.089781,
      "price_change_24h": 0.00521967,
      "percent_change_1h": 3.0739,
      "percent_change_24h": 5.39248,
      "percent_change_7d": -7.1458,
      "percent_change_30d": 24.9411,
      "percent_change_1y": -16.7597,
      "market_cap_change_24h": 5.54608,
      "circulating_supply": 9087626878.499338,
      "total_supply": 9087660544.37587,
      "max_supply": 10000000000.0,
      "all_time_high": 3.56,
      "all_time_high_change": -97.2009,
      "all_time_high_date": "2019-06-20T06:51:19.000Z",
      "all_time_low": 0.069639,
      "all_time_low_change": 43.13952,
      "all_time_low_date": "2026-11-21T06:17:20.000Z",
      "roi_percent": -94.7793723383408,
      "last_updated": "2026-12-15T13:03:57.000Z"
    },
    {
      "rank": 74,
      "id": "ethereum-classic",
      "name": "Ethereum Classic",
      "symbol": "ETC",
      "url": "https://www.coingecko.com/en/coins/ethereum-classic",
      "image": "https://coin-images.coingecko.com/coins/images/453/large/ethereum-classic-logo.png?1696501717",
      "currency": "USD",
      "price": 4.58,
      "market_cap": 730424026.0,
      "fully_diluted_valuation": 730424026.0,
      "volume_24h": 23571133.0,
      "high_24h": 4.81,
      "low_24h": 4.49,
      "price_change_24h": -0.22122450013130202,
      "percent_change_1h": 1.3849,
      "percent_change_24h": -4.60452,
      "percent_change_7d": -4.7161,
      "percent_change_30d": -23.6176,
      "percent_change_1y": -64.9976,
      "market_cap_change_24h": -4.57572,
      "circulating_supply": 159335320.44587147,
      "total_supply": 159335320.44587147,
      "max_supply": 210700000.0,
      "all_time_high": 167.09,
      "all_time_high_change": -97.25702,
      "all_time_high_date": "2021-05-06T10:34:22.000Z",
      "all_time_low": 0.615038,
      "all_time_low_change": 645.17641,
      "all_time_low_date": "2016-07-24T16:00:00.000Z",
      "roi_percent": 1917.071163095054,
      "last_updated": "2026-12-15T13:03:57.000Z"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "CoinGecko Coin Listings",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
