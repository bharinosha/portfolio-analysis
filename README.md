<p align="center">
  <a href="https://bharinosha.github.io/portfolio-analysis/">
    <img src="docs/assets/banner.svg" alt="Portfolio Analysis" width="840">
  </a>
</p>

<p align="center">
  <a href="https://github.com/bharinosha/portfolio-analysis/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/bharinosha/portfolio-analysis/ci.yml?branch=main&label=tests&logo=github" alt="Tests"></a>
  <img src="https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-3776ab?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-3da639" alt="License">
  <img src="https://img.shields.io/badge/lint-ruff-261230" alt="Ruff">
  <img src="https://img.shields.io/badge/platform-linux%20%7C%20macOS%20%7C%20windows-lightgrey" alt="Platform">
  <img src="https://img.shields.io/github/stars/bharinosha/portfolio-analysis?style=flat&logo=github" alt="Stars">
</p>

<h1 align="center">Portfolio Analysis</h1>

<p align="center"><em>Portfolio analysis for US stocks — performance metrics, the efficient frontier, and rebalancing orders, from a CLI or a Python import.</em></p>

<p align="center">
  <a href="https://bharinosha.github.io/portfolio-analysis/">Website</a> ·
  <a href="#install">Install</a> ·
  <a href="#commands">Commands</a> ·
  <a href="#performance">Performance</a> ·
  <a href="#rebalancing">Rebalancing</a> ·
  <a href="#python-api">Python API</a> ·
  <a href="NOTICE">Attribution</a>
</p>

---

## What it does

Eleven performance metrics on a portfolio you already hold, an efficient frontier
solved over any US universe, and rebalancing orders in shares and dollars. Prices
come from Yahoo Finance, so there is no account, no API key and no vendor.

```bash
pip install portfolio-analysis
frontier performance AAPL MSFT KO --weights AAPL:0.5,MSFT:0.3,KO:0.2
```

```
    Portfolio performance
+---------------------------+
| Metric          |   Value |
|-----------------+---------|
| Horizon (years) |     3.0 |
| Total return    |  67.99% |
| CAGR            |  18.85% |
| Volatility      |  15.18% |
| Sharpe          |  1.0817 |
| Sortino         |  1.5678 |
| Max drawdown    | -16.90% |
| Calmar          |  1.1154 |
| Hit rate        |  55.22% |
| Best day        |   9.39% |
| Worst day       |  -5.61% |
+---------------------------+
```

Real output, 2026-12-13, three years of adjusted closes.

## Commands

| Command | What it gives you |
|---|---|
| `frontier performance` | CAGR, volatility, Sharpe, Sortino, max drawdown, Calmar, hit rate, best and worst day |
| `frontier rebalance` | Share and dollar orders that move current weights to target, plus turnover |
| `frontier frontier` | Efficient frontier, dominating points only |
| `frontier max-sharpe` | Maximum Sharpe portfolio |
| `frontier min-vol` | Minimum volatility portfolio |
| `frontier target-return` | Lowest risk at a target return |
| `frontier target-vol` | Highest return at a target volatility |
| `frontier monte-carlo` | Random portfolios, to show where the optimum actually sits |

Every command prints a table and `--json` writes the same numbers for a site, a
notebook or a cron job.

## Performance

```bash
frontier performance AAPL MSFT KO --weights AAPL:0.5,MSFT:0.3,KO:0.2
frontier performance AAPL MSFT KO          # no weights: measures the max Sharpe portfolio
```

All eleven metrics come from one return series, so they agree with each other:
you cannot get a Sharpe that contradicts the drawdown next to it.

## Rebalancing

```bash
frontier rebalance AAPL MSFT KO JPM XOM \
  --value 100000 \
  --weights AAPL:0.4,MSFT:0.3,KO:0.3,JPM:0,XOM:0 \
  --target  AAPL:0.25,MSFT:0.25,KO:0.20,JPM:0.20,XOM:0.10
```

```
| Ticker |   Now | Target | Action |   Shares |       Value |
|--------|-------|--------|--------|----------|-------------|
| JPM    |  0.0% |  20.0% |    buy |  +66.028 |  $20,000.00 |
| AAPL   | 40.0% |  25.0% |   sell |  -44.294 | $-15,000.00 |
| KO     | 30.0% |  20.0% |   sell | -106.180 | $-10,000.00 |
| XOM    |  0.0% |  10.0% |    buy |  +65.557 |  $10,000.00 |
| MSFT   | 30.0% |  25.0% |   sell |  -11.366 |  $-5,000.00 |
  turnover 60.00% of the portfolio
```

Shares and dollars, not just weights — a plan you can place. Turnover is printed
so the cost is visible before you trade.

## Efficient frontier

```bash
frontier frontier AAPL MSFT NVDA JPM XOM KO --points 8
```

```
| Volatility | Return | Sharpe |
|------------|--------|--------|
|     11.58% | 20.46% |   1.59 |
|     13.16% | 25.73% |   1.80 |
|     20.08% | 31.01% |   1.44 |
|     29.73% | 36.28% |   1.15 |
|     40.32% | 41.56% |   0.98 |
|     51.77% | 46.83% |   0.87 |
  max Sharpe 1.80 at 25.73% return / 13.16% volatility
```

Points that cost more risk for less return than another point are dropped before
printing, so the table is the frontier and not the solver's raw output.

## Python API

```python
import yfinance as yf
from frontier import EfficientFrontier
from frontier.performance import daily_returns, metrics

prices = yf.download(["AAPL", "MSFT", "KO"], period="3y", auto_adjust=True)["Close"]

rets = prices.pct_change().dropna()
ef = EfficientFrontier(rets.mean(), rets.cov(), risk_free_rate=0.02)  # daily inputs
ef.maximum_sharpe_ratio()
weights = ef.weights

m = metrics(daily_returns(prices, weights))
print(m["cagr"], m["sharpe"], m["max_drawdown"])
```

The optimiser takes daily mean returns and a daily covariance matrix and
annualises internally with `freq=252`.

## Install

```bash
pip install portfolio-analysis
frontier --help
```

Python 3.10+. Core dependencies: numpy, pandas, scipy, scikit-learn, matplotlib,
click, rich, yfinance.

## Examples

Five runnable scripts in [`example/`](example):

| Script | What it shows |
|---|---|
| [`01-performance.py`](example/01-performance.py) | Measure a fixed-weight portfolio |
| [`02-rebalance.py`](example/02-rebalance.py) | Turn drift into a trade list |
| [`03-frontier.py`](example/03-frontier.py) | Solve and print the frontier |
| [`04-max-sharpe.py`](example/04-max-sharpe.py) | The tangency portfolio |
| [`05-monte-carlo.py`](example/05-monte-carlo.py) | Where random portfolios land |

## Scope

Research tooling, not investment advice. Historical returns are a weak estimator
of future returns; every number here is reproducible from public data, which is
the point.

## License

MIT. This is a derivative work — see [NOTICE](NOTICE) for the original project
and the full modification list.
