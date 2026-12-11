# CoinGecko Scraper API

Scrape CoinGecko with a JSON API. This repo has working Python examples for DataGuru's CoinGecko scraper APIs: CoinGecko Coin Details and CoinGecko Coin Listings.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## CoinGecko APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [CoinGecko Coin Details](#coingecko-coin-details) | Get a cryptocurrency's details from its CoinGecko page, including price, rank, market cap, volume, price changes from 1h to 1y, 24h and all-time highs and lows, supply, contract addresses, links, categories and description. | $0.0022 | [https://dataguru.cc/apis/coingecko-coin-details/](https://dataguru.cc/apis/coingecko-coin-details/) |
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
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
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
  "id": "1234567890",
  "name": "string",
  "symbol": "string",
  "slug": "string",
  "url": "https://example.com/...",
  "image": "string",
  "currency": "USD",
  "rank": 0,
  "price": 0.0,
  "percent_change_1h": 0.0,
  "percent_change_24h": 0.0,
  "percent_change_7d": 0.0,
  "percent_change_14d": 0.0,
  "percent_change_30d": 0.0,
  "percent_change_60d": 0.0,
  "percent_change_200d": 0.0,
  "percent_change_1y": 0.0,
  "price_change_24h": 0.0,
  "market_cap": 0.0,
  "market_cap_change_24h": 0.0,
  "fully_diluted_valuation": 0.0,
  "total_value_locked": 0.0,
  "volume_24h": 0.0,
  "high_24h": 0.0,
  "low_24h": 0.0,
  "all_time_high": 0.0,
  "all_time_high_change": 0.0,
  "all_time_high_date": "2026-01-01T12:00:00Z",
  "all_time_low": 0.0,
  "all_time_low_change": 0.0,
  "all_time_low_date": "2026-01-01T12:00:00Z",
  "roi_percent": 0.0,
  "circulating_supply": 0.0,
  "total_supply": 0.0,
  "max_supply": 0.0,
  "hashing_algorithm": "string",
  "block_time_minutes": 0,
  "genesis_date": "2026-01-01T12:00:00Z",
  "country_origin": "string",
  "asset_platform": "string",
  "sentiment_votes_up_percent": 0.0,
  "watchlist_users": 0,
  "last_updated": "string",
  "categories": [
    "string"
  ],
  "platforms": [
    {
      "platform": "string",
      "contract_address": "string",
      "decimals": 0
    }
  ],
  "links": {},
  "description": "string",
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
- Rate limit: 60 requests/minute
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
  "sort": "string",
  "category": "string",
  "returned_results": 0,
  "results": [
    {
      "rank": 0,
      "id": "1234567890",
      "name": "string",
      "symbol": "string",
      "url": "https://example.com/...",
      "image": "string",
      "currency": "USD",
      "price": 0.0,
      "market_cap": 0.0,
      "fully_diluted_valuation": 0.0,
      "volume_24h": 0.0,
      "high_24h": 0.0,
      "low_24h": 0.0,
      "price_change_24h": 0.0,
      "percent_change_1h": 0.0,
      "percent_change_24h": 0.0,
      "percent_change_7d": 0.0,
      "percent_change_30d": 0.0,
      "percent_change_1y": 0.0,
      "market_cap_change_24h": 0.0,
      "circulating_supply": 0.0,
      "total_supply": 0.0,
      "max_supply": 0.0,
      "all_time_high": 0.0,
      "all_time_high_change": 0.0,
      "all_time_high_date": "2026-01-01T12:00:00Z",
      "all_time_low": 0.0,
      "all_time_low_change": 0.0,
      "all_time_low_date": "2026-01-01T12:00:00Z",
      "roi_percent": 0.0,
      "last_updated": "string"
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
