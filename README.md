# Korea Toolkit — Korean data & language tools for AI agents

[![x402 payers](https://api.koreaapi.dev/x402/badge/api.koreaapi.dev.svg)](https://api.koreaapi.dev/x402?host=api.koreaapi.dev)

Pay-per-call API and remote MCP server for things agents get wrong about Korea: **Korean addresses and names in English, public holidays and business days, government grants and benefits, public-sector jobs, housing subscriptions, procurement tenders, real-estate prices and business registration checks.**

**Original analysis you cannot get elsewhere**

- **Tender forecast** (`korean_tender_forecast`, `GET /v1/bids/forecast`): which Korean government service contracts will be put out to tender next, when, by which agency and at what price. 50,000 forecasts from 557,420 past notices, tested against real 2026 notices (81% of grade A contracts came back, 74% within 30 days of the forecast).
- **What Korean schools buy** (`korean_school_purchases`, `GET /v1/schools/purchases`): 1,002 products from 445,489 purchase contracts of 853 schools. Peak months, usual order totals, supplier concentration, words used in contract titles and real contracts. For S2B (학교장터) sellers and importers.

People can browse both for free in Korean: [koreaapi.dev/school](https://koreaapi.dev/school), [koreaapi.dev/bids/forecast](https://koreaapi.dev/bids/forecast).

**Python code and dependency checks, for any country**

- `check_python_code` (`/v1/py/code`): paste a file, a notebook or a whole project and get every import, function, class, method and keyword argument that no longer exists in today's releases: the line, the release that removed it, the error you would see and what to use instead. Covers 540 popular packages and the standard library. For the names that are most common in older code, the fix comes with an example that we ran on both versions. You also get one install command for everything the code needs, including packages that pip leaves out (`DataFrame.to_excel` needs openpyxl), always free.
- `python_breaking_changes` (`/v1/py/changes`): everything one package removed between two versions, for example pandas from 1.5.3.
- `check_python_requirements` (`/v1/py/requirements`): send a whole requirements list. You get the pins that crash when installed today with the release that broke them, versions that cannot be installed together (`ResolutionImpossible`) with the smallest change that makes them fit, releases that pip 24.1 and uv refuse because of invalid metadata, and a repaired list. Based on more than 14,000 versions of 1,509 packages that we installed and ran.
- `explain_python_error` (`/v1/py/error`): paste a traceback, or a pip or uv error, and get the cause and a pin that we installed and ran.
- `python_package_versions` (`/v1/py/package`): which versions of a package run on which Python, and which versions of its dependencies each one works with.
- All five are on one MCP server: `https://api.koreaapi.dev/mcp/python`. You pay ($0.02) only when a problem is found. Clean code, a clean list or an unknown error is always free. People can use all of it free at [koreaapi.dev/py](https://koreaapi.dev/py), and look names up at [koreaapi.dev/py/removed](https://koreaapi.dev/py/removed).
- Tables in this repository: [old pins that install but crash today, with the pin that fixes each](python-tables/broken-pins.md), and packages not ready for [Python 3.15](python-tables/python-3.15.md) and [Python 3.14](python-tables/python-3.14.md).
- Cherry blossom dates in 14 Korean cities since 2000, and how often each spring weekend had good blossoms: [tables and data](korea-cherry-blossom-2027/README.md).
- What changed for foreigners in Korea in 2027: [old and new amounts for pay, tax, insurance and entry](korea-2027-changes/README.md).
- Korea's e-Arrival Card site is offline until January 25, 2027: [is it working now, who needs a paper card, what to write](korea-arrival-card-2027/README.md). The free MCP tool `korea_immigration_status` returns the live status.
- For travellers: [the eight days in 2027 when all four of Seoul's main palaces are closed](korea-travel-2027/README.md), [what is open during Seollal 2027](korea-travel-2027/seollal-2027.md), and [the public holidays of 2028](korea-travel-2027/south-korea-public-holidays-2028.csv).
- For foreign workers in Korea: [how much tax comes back in February 2027](korea-year-end-tax-2027/README.md).
- Tables: [which versions of two packages work together](https://koreaapi.dev/py/compatible) (Flask and Werkzeug, pandas and NumPy, openai and httpx and hundreds more), and [releases that current pip and uv refuse to install](https://koreaapi.dev/py/invalid-metadata).
- How often it is right: on 502 dated lists from 39 kinds of projects that the checker had never seen, 254 stop today. It reported 238 of them, raised 5 false alarms on the 248 good lists, and at least one of its repairs worked for 217 of the 238. [All numbers, including what it misses](https://koreaapi.dev/py/report).
- Reading: [what Python packages removed in 2026](https://koreaapi.dev/py/2026), [the import has one name, pip wants another](https://koreaapi.dev/py/import-names), and [does Python code written by an AI run?](https://koreaapi.dev/py/ai-code-test) with the [120 scripts and their results](experiments/ai-written-scripts).

```bash
# After writing code from memory, or before running an old script (free, 5 calls a day)
curl -s --data-binary @app.py "https://api.koreaapi.dev/v1/py/code?trial=1"
# line 14  df.append(...)  → removed in pandas 2.0.0, use pandas.concat

# Before installing an old requirements.txt
curl -s --data-binary @requirements.txt "https://api.koreaapi.dev/v1/py/requirements?trial=1"
# openai==1.30.0 → TypeError: Client.__init__() got an unexpected keyword argument 'proxies'
#                  httpx 0.28.0 (released 2024-11-28) no longer accepts proxies=  →  add httpx<0.28.0
```

```bash
# The MCP server alone
claude mcp add --transport http python-pins https://api.koreaapi.dev/mcp/python

# Or as a Claude Code plugin, with two skills that say when to use it
claude plugin marketplace add Son-hub-claude/korea-toolkit-mcp
claude plugin install python-pins@still-runs
```

- **No signup, no API key.** Pay per call in USDC on Base with [x402](https://x402.org). Unpaid requests get HTTP `402` with the price and a sample response.
- **Failed calls are free.** Errors (400/503) are never settled.
- **Free trial, no wallet:** add `?trial=1` (or header `X-Free-Trial: 1`) to any endpoint except the two whole-file downloads for up to 5 free calls per day. MCP tool calls without payment are also free up to 5 per day.
- **HTTP:** `https://api.koreaapi.dev` · **MCP (Streamable HTTP):** `https://api.koreaapi.dev/mcp` (38 tools, listing is free)
- **Docs for agents:** [`/llms.txt`](https://api.koreaapi.dev/llms.txt) · [`/openapi.json`](https://api.koreaapi.dev/openapi.json)
- **Free sample, no payment:** [`koreaapi.dev/today.json`](https://koreaapi.dev/today.json) — today's Korean public deadlines

## Quick start

```bash
# 1) Try it free (5 calls/day, no wallet)
curl "https://api.koreaapi.dev/v1/romanize?type=address&trial=1&text=서울특별시 강남구 테헤란로 152"
# → {"english":"152 Teheran-ro, Gangnam-gu, Seoul", "fields":{"address_line1":"152 Teheran-ro","city":"Seoul",...}}

# Without ?trial=1 you get HTTP 402 with the price and a sample response
```

```bash
# Which Seoul cleaning contracts will be put out to tender next?
curl "https://api.koreaapi.dev/v1/bids/forecast?field=cleaning&region=Seoul&min_grade=A&trial=1"
# → {"total":136,"results":[{"expectedNotice":{"date":"2026-12-29","earliest":"2026-12-10","latest":"2027-01-18"},
#     "confidence":{"grade":"A","cameBackInTest":0.82}, "title":"송파구의회 청사 청소용역 계약", "agency":"서울특별시 송파구",
#     "lastNotice":{"posted":"2025-12-29","priceKRW":94017000,...}, "failedBidChancePercent":1, "en":{"agency":"Songpa-gu, Seoul",...}}]}

# When do Korean schools buy fans, and how much do they spend?
curl "https://api.koreaapi.dev/v1/schools/purchases?q=fan&trial=1"
# → {"results":[{"item":"선풍기","itemEn":"electric fans","schools":254,"contracts":385,"orderTotalKRW":{"median":178000,...},
#     "peakMonths":[5,6],"suppliers":{"count":110,"biggestShare":0.226},"namesSchoolsUse":["선풍기","벽걸이 선풍기",...],...}]}
```

```js
// 2) Pay automatically (npm i @x402/fetch @x402/evm viem)
import { wrapFetchWithPaymentFromConfig } from '@x402/fetch';
import { ExactEvmScheme } from '@x402/evm';
import { privateKeyToAccount } from 'viem/accounts';

const pay = wrapFetchWithPaymentFromConfig(fetch, {
  schemes: [{ network: 'eip155:8453', client: new ExactEvmScheme(privateKeyToAccount(process.env.PRIVATE_KEY)) }]
});
const res = await pay('https://api.koreaapi.dev/v1/romanize?type=address&text=' + encodeURIComponent('서울특별시 강남구 테헤란로 152'));
console.log(await res.json()); // { english: '152 Teheran-ro, Gangnam-gu, Seoul', ... }
```

Full runnable examples: [`examples/fetch.mjs`](examples/fetch.mjs) (HTTP), [`examples/mcp.mjs`](examples/mcp.mjs) (MCP client with auto-payment), [`examples/curl.sh`](examples/curl.sh).

## Check every x402 purchase before it happens

One hook in your own x402 client checks each URL before your agent signs a payment. It is free unless there is something to save.

```js
const PLANNED_CALLS = 1; // how many times you expect to call the same URL
client.onBeforePaymentCreation(async ({ paymentRequired }) => {
  const url = paymentRequired.resource?.url;
  if (!url || url.startsWith('https://api.koreaapi.dev')) return;
  try { // if the check is slow or down, the purchase goes ahead as usual
    const r = await fetch('https://api.koreaapi.dev/v1/x402/check?calls=' + PLANNED_CALLS + '&url=' + encodeURIComponent(url), { signal: AbortSignal.timeout(6000) });
    const j = await r.json();
    if (r.status === 402 && j.you_save) console.warn('Cheaper match exists', j.you_save); // to block instead: return { abort: true, reason: 'Cheaper match exists' };
    if (j.verdict === 'do_not_pay_now') return { abort: true, reason: 'Seller is not responding' };
  } catch {}
});
```

`client` is an `x402Client` from `@x402/fetch`. Matching compares seller descriptions, so check that the output fits before switching for many calls. The full URL you check, query string included, is sent to our server; nothing about your wallet is.

## MCP

Endpoint: `https://api.koreaapi.dev/mcp` (stateless Streamable HTTP). `tools/list` is free; each `tools/call` is paid with x402 inside the MCP request `_meta` (the [`@x402/mcp`](https://www.npmjs.com/package/@x402/mcp) scheme). Use an x402-aware MCP client such as `createx402MCPClient` — see [`examples/mcp.mjs`](examples/mcp.mjs). Plain MCP clients get the first 5 calls a day free, then a payment-required error.

**Claude Desktop, Claude Code or Codex:** add an x402 wallet with [Coinbase Payments MCP](https://www.coinbase.com/developer-platform/discover/launches/payments-mcp) (`npx @coinbase/payments-mcp`, fund it with a few cents of USDC on Base), then add this server as a remote MCP server (`https://api.koreaapi.dev/mcp`). Calls are paid automatically at $0.01–$0.05 each.

Tools: `korean_tender_forecast`, `korean_school_purchases`, `x402_check_before_paying`, `x402_demand_research`, `korean_apartment_complex_report`, `korean_apartment_market_signals`, `korean_home_buying_cost`, `krw_amount_to_korean`, `validate_korean_business_number`, `korean_particle`, `hangul_decompose`, `korean_romanize_address_name`, `korean_phone_number_check`, `korean_vat_calculator`, `korean_age_calculator`, `korea_net_salary_calculator`, `krw_exchange_rates`, `korea_today_brief`, `korean_character_count`, `korean_numbers_to_speech`, `korea_stock_market_prices`, `korean_public_holidays`, `korean_business_day_check`, `korean_business_days_add`, `korean_business_days_count`, `korean_startup_grants_search`, `korean_business_status_check`, `korean_apartment_transaction_prices`, `korean_apartments_for_budget`, `korea_restaurants_for_visitors`, `korea_restaurant_details`, `korean_company_lookup`, `korean_government_benefits_search`, `korean_public_jobs_search`, `korean_housing_subscription_schedule`, `korean_qualification_exam_schedule`, `korean_public_procurement_bids`

## Endpoints and prices (USD per call)

| Endpoint | Price | What it does |
|---|---|---|
| `GET /v1/bids/forecast` | $0.05 | Forecast of Korean government service tenders for the next 12 months: expected date and range, agency, last price, chance of a failed bid. Filter by field, region, keyword, price, date |
| `GET /v1/schools/purchases` | $0.05 | What Korean schools buy, when and for how much. Search by product or occasion (Korean or English), month, category or school level |
| `GET /v1/bids/forecast/month` | $1.00 | One whole month of the forecast in one file (up to about 7,700 rows) |
| `GET /v1/schools/purchases/all` | $1.00 | All 1,002 products, 25 categories and 65 school occasions in one JSON file |
| `GET /v1/amount` | $0.01 | KRW amount in Korean words for contracts/invoices (3500000 → 삼백오십만원, 일금…정, Hanja form) |
| `GET /v1/bizno` | $0.01 | Offline checksum for a Korean business registration number (사업자등록번호) |
| `GET /v1/josa` | $0.01 | Correct Korean particle after a word (서울 + 으로/로 → 서울로) |
| `GET /v1/hangul` | $0.01 | Split Hangul into jamo / initial consonants (대한민국 → ㄷㅎㅁㄱ) |
| `GET /v1/romanize` | $0.01 | Korean address → English address (one line + form fields: line 1/2, city, province), Korean name → passport-style English, Revised Romanization with sound changes |
| `GET /v1/phone` | $0.01 | Korean phone number check: valid, type (mobile, landline + region, 070, 050X, 080, 15XX), 010-1234-5678 format, E.164 (+82...), SMS-capable |
| `GET /v1/vat` | $0.01 | Korean 10% VAT: split a total into 공급가액/세액 or add VAT to a supply value, won rounding, total in contract-style Korean words |
| `GET /v1/age` | $0.01 | Korean age from a birth date: 만 나이 (legal), 연 나이 (military, alcohol/tobacco), 세는 나이, zodiac 띠, next birthday |
| `GET /v1/charcount` | $0.01 | Exact Korean character count (with/without spaces), UTF-8/EUC-KR/NEIS bytes, words, sentences; checks a limit like 자기소개서 1000자 and returns text trimmed to fit at a sentence end |
| `GET /v1/readout` | $0.01 | Korean text → how it is read aloud, for TTS: 3개 → 세 개, 14:30 → 열네 시 삼십 분, 20살 → 스무 살, 6월 → 유월, phone numbers, dates, units, AI → 에이아이 |
| `GET /v1/stocks/kr` | $0.01 | South Korean stock market: KOSPI, KOSDAQ, KOSPI 200, KRX 300 closes; or one stock by Korean name, 6-digit code or English name (Samsung, SK Hynix): OHLC, volume, market cap, ISIN, daily history. Official FSC end-of-day data (T+1) |
| `GET /v1/holidays` | $0.01 | South Korean public holidays for a year (설날, 추석, substitute and temporary holidays) |
| `GET /v1/businessday` | $0.01 | Is a date a working day in South Korea? |
| `GET /v1/businessdays/add` | $0.01 | Date N Korean business days after a date (deadlines, T+N settlement, shipping) |
| `GET /v1/businessdays/count` | $0.01 | Number of Korean working days between two dates |
| `GET /v1/grants` | $0.02 | Open Korean government startup programs (K-Startup): funding, accelerators, vouchers, deadlines |
| `GET /v1/bizstatus` | $0.01 | Live NTS status of a Korean business: active, suspended or closed |
| `GET /v1/realestate/apt` | $0.02 | Official MOLIT apartment sale/rent transactions by district and month, with medians |
| `GET /v1/x402/check` | $0.002, only if you save | Check any x402 URL before you pay it: is it up, what it really charges, how many wallets bought it. Finds the same job at a lower price and calls each match live. **Free unless a verified cheaper match saves at least twice the fee**; the 402 shows the exact saving first. |
| `GET /v1/x402/demand` | $0.01 | x402 market research: which paid APIs agents really buy (unique paying wallets, 30 days), the price range that sells, repeat-buyer signal, and any seller's rank. 50,000+ endpoints, recomputed daily. Free leaderboard: https://api.koreaapi.dev/x402 |
| `GET /v1/weather/decide` | $0.01 | Weather for any city worldwide, answered as go, caution or stop for each hour (outdoor work, delivery, running, event, drone...), with the best window and the reason for every blocked one. Forecast data: MET Norway, CC BY 4.0 |
| `GET /v1/realestate/insight` | $0.05 | Market signals we compute daily: complexes at new 2-year record prices, biggest drops from peak, high jeonse-to-price ratio (deposit risk), district YoY price per pyeong |
| `GET /v1/realestate/buying-cost` | $0.02 | Everything a Korean home buyer pays on top of the price: acquisition tax with multi-home surcharge and first-home relief, legal max brokerage fee, National Housing Bond discount, stamp duty, registration fee, 60-day deadline |
| `GET /v1/realestate/complex` | $0.05 | One-call apartment complex report by name: prices per unit size, 2-year high, change vs a year ago, jeonse ratio, district rank |
| `GET /v1/realestate/budget` | $0.02 | Which apartments fit a budget: Seoul/Gyeonggi/Incheon/Busan complexes by 12-month median sale price |
| `GET /v1/tour/restaurants` | $0.01 | Restaurants in Korea for visitors, in English, by city/district/coordinates/cuisine |
| `GET /v1/tour/restaurant` | $0.01 | Details of one restaurant: hours, closed days, menu |
| `GET /v1/company` | $0.02 | Korean company (법인) by name: registration numbers, address, industry, listing, live tax status |
| `GET /v1/benefits` | $0.01 | Korean government benefits/subsidies search (10k+ programs) by audience, field, region |
| `GET /v1/jobs` | $0.01 | Korean public-sector job postings and deadlines (civil service, public institutions) |
| `GET /v1/apply` | $0.01 | Korean new-apartment subscription (청약) schedules, including leftover units |
| `GET /v1/exams` | $0.01 | Korean national qualification exam schedules (Q-Net) |
| `GET /v1/bids` | $0.02 | Open Korean government tenders (나라장터/KONEPS): goods, construction, services |

Prices and parameters are always current in [`/openapi.json`](https://api.koreaapi.dev/openapi.json).

## Data sources

Korean public data via the Public Data Portal (data.go.kr): MOLIT, Ministry of the Interior and Safety, Korea Startup Agency (K-Startup), Public Procurement Service, National Tax Service, Financial Services Commission, HRDK, Korea Tourism Organization and others. Romanization follows the Revised Romanization of Korean (2000). Results are informational; confirm with the official source before acting.

## Human site

The same data powers [요모집 koreaapi.dev](https://koreaapi.dev), a free Korean site for grants, jobs, housing, real-estate prices and an English address converter ([/eng](https://koreaapi.dev/eng)).

## Contact

contact@koreaapi.dev · [koreaapi.dev/contact](https://koreaapi.dev/contact)

This repository holds documentation and client examples only (MIT). The API itself is a hosted service.
