# Portfolio Analysis

**Portfolio analysis for US stocks, in Python and from the command line.**
Portfolio performance (CAGR, Sharpe, Sortino, max drawdown, Calmar), efficient
frontier, maximum Sharpe and minimum volatility portfolios, Monte Carlo
simulation, risk parity and portfolio rebalancing — on live Yahoo Finance
prices, with no account and no API key.

```bash
pip install portfolio-analysis
frontier performance AAPL MSFT KO JPM XOM --weights AAPL:0.3,MSFT:0.3,KO:0.2,JPM:0.1,XOM:0.1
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
| `frontier performance` | Portfolio performance: CAGR, volatility, Sharpe, Sortino, max drawdown, Calmar, hit rate |
| `frontier rebalance` | Portfolio rebalancing: the trades that get you back to target weights |
| `frontier frontier` | Efficient frontier: expected return against volatility |
| `frontier max-sharpe` | Maximum Sharpe portfolio |
| `frontier min-vol` | Minimum volatility portfolio |
| `frontier target-return` | Lowest risk at a target return |
| `frontier target-vol` | Highest return at a target volatility |
| `frontier monte-carlo` | Random portfolios, to show where the optimum actually sits |

Every command prints a readable table and `--json` writes the same numbers for a
site, a notebook or a cron job.

## Portfolio performance

```bash
frontier performance AAPL MSFT KO --weights AAPL:0.5,MSFT:0.3,KO:0.2
frontier performance AAPL MSFT KO            # no weights: uses the max Sharpe portfolio
```

Eleven metrics, all from the same return series, so they agree with each other:
total return, CAGR, annualised volatility, Sharpe, Sortino, maximum drawdown,
Calmar, hit rate, best day, worst day and the horizon in years.

## Portfolio rebalancing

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

Shares and dollars, not just weights — a rebalance plan you can place. Turnover
is printed so you can see the cost before you trade.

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

Dominating points only: anything costing more risk for less return than another
point on the curve is dropped before printing, so the table is the frontier and
not the solver's raw output.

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

## Scope

Research tooling, not investment advice. Historical returns are a weak estimator
of future returns; every number here is reproducible from public data, which is
the point.

## License

MIT. This is a derivative work — see [NOTICE](NOTICE) for the original project
and the full modification list.
