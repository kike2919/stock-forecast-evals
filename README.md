# stock-forecast-evals

An AI analyst for US stocks that records every forecast before the outcome is known, then measures what it got right and wrong.

> **Status:** initial scaffolding. The modules have no functionality yet.

## What the MVP will do

- Track 10 stocks using daily closing data: AAPL, MSFT, NVDA, AMZN, GOOGL, JPM, JNJ, XOM, WMT and CAT.
- Write a report for each stock with facts, inferences, risks and sources.
- Estimate the probability that each stock will outperform the S&P 500 over 5 trading sessions.
- Compare the results with a simple statistical model.

It does not trade real money or give personalized recommendations.

## Architecture

`collector` → `indicators` → `agent` → `evaluator`

- **`collector`**: fetches prices and official company filings.
- **`indicators`**: runs the calculations in testable code.
- **`agent`**: interprets the data and issues forecasts with sources.
- **`evaluator`**: scores forecasts once their horizon has passed.

Data will be stored in SQLite under `data/`, whose contents are not committed.

## Development

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run ruff check .
uv run ruff format --check .
uv run pytest
```

Once real data sources are connected, copy `.env.example` to `.env` and add your keys.

## Roadmap

1. Data and indicators
2. Agent and forecast log
3. Dashboard and evaluator
4. Three months of real-world use

## Disclaimer

This is an experimental project for informational purposes only. It is not investment advice.
