"""Efficient frontier from the command line."""

from __future__ import annotations

import json
import sys
from datetime import date, timedelta
from pathlib import Path

import click
import numpy as np
import pandas as pd
from rich.console import Console
from rich.table import Table

from .efficient_frontier import EfficientFrontier

console = Console()

DEFAULT_UNIVERSE = [
    "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "BRK-B", "JPM", "V", "UNH",
    "XOM", "JNJ", "WMT", "PG", "MA", "HD", "CVX", "LLY", "ABBV", "PEP",
    "KO", "COST", "AVGO", "MRK", "ADBE", "CRM", "MCD", "NKE", "DIS", "TMO",
    "CSCO", "ACN", "ABT", "WFC", "TXN", "DHR", "LIN", "AMD", "PM", "NEE",
]


def fetch_prices(tickers: list[str], years: int = 3) -> pd.DataFrame:
    """Adjusted daily closes from Yahoo Finance."""
    import yfinance as yf

    end = date.today() + timedelta(days=1)
    start = end - timedelta(days=365 * years + 10)
    df = yf.download(tickers=tickers, start=start.isoformat(), end=end.isoformat(),
                     auto_adjust=True, progress=False, group_by="column", threads=True)
    if df is None or df.empty:
        raise click.ClickException("no price data returned")
    prices = df["Close"] if isinstance(df.columns, pd.MultiIndex) else df[["Close"]]
    prices = prices.dropna(axis=1, how="all").ffill().dropna()
    if prices.shape[1] < 2 or len(prices) < 60:
        raise click.ClickException("need at least two tickers and 60 days of history")
    return prices


def _stats(prices: pd.DataFrame) -> tuple[pd.Series, pd.DataFrame]:
    """Daily mean returns and daily covariance.

    The library annualises internally with ``freq`` (252), so feeding it already
    annualised numbers would square the scaling.
    """
    rets = prices.pct_change().dropna()
    mean_returns = rets.mean().astype(float)
    mean_returns.index = [str(c) for c in mean_returns.index]
    cov = rets.cov().astype(float)
    cov.index = [str(c) for c in cov.index]
    cov.columns = [str(c) for c in cov.columns]
    return mean_returns, cov


def _weights_table(weights: pd.Series, title: str) -> Table:
    table = Table(title=title)
    table.add_column("Ticker")
    table.add_column("Weight", justify="right")
    table.add_column("", justify="left")
    for t, w in weights.sort_values(ascending=False).items():
        if w <= 0.0005:
            continue
        table.add_row(str(t), f"{w:.2%}", "█" * max(1, int(round(w * 34))))
    return table


def _dump(payload: dict, path: str | None) -> None:
    if not path:
        return
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    console.print(f"wrote {p}")


@click.group()
@click.version_option(package_name="portfolio-analysis", prog_name="frontier")
def cli() -> None:
    """Efficient frontier and optimal portfolios for US stocks."""


def _names(args: tuple[str, ...]) -> list[str]:
    return [t.upper() for t in args] if args else DEFAULT_UNIVERSE


@cli.command("frontier")
@click.argument("tickers", nargs=-1)
@click.option("--points", default=20, help="Number of points along the frontier")
@click.option("--json", "json_out", default=None, help="Write the curve to this file")
def frontier(tickers, points, json_out) -> None:
    """Efficient frontier: the trade-off between risk and return."""
    names = _names(tickers)
    console.print(f"fetching {len(names)} tickers ...")
    prices = fetch_prices(names)
    mean_returns, cov = _stats(prices)

    ef = EfficientFrontier(mean_returns, cov, risk_free_rate=0.02)
    lo = float(mean_returns.min()) * ef.freq
    hi = float(mean_returns.max()) * ef.freq
    targets = np.linspace(lo, hi, max(2, points))
    curve = ef.efficient_frontier(targets=targets)

    # Keep only the lower envelope: a point that costs more risk for less return
    # than another point is dominated and should not be printed.
    pts = [(float(v), float(r)) for v, r in curve]
    curve = [pr for pr in pts
             if not any(o[0] <= pr[0] and o[1] >= pr[1] and o != pr for o in pts)]
    curve.sort(key=lambda pr: pr[0])

    table = Table(title=f"Efficient frontier · {len(names)} tickers · {len(curve)} points")
    table.add_column("Volatility", justify="right")
    table.add_column("Return", justify="right")
    table.add_column("Sharpe", justify="right")
    rows = []
    for vol, ret in curve:
        sharpe = (ret - 0.02) / vol if vol else 0.0
        rows.append({"volatility": round(float(vol), 6), "return": round(float(ret), 6),
                     "sharpe": round(float(sharpe), 4)})
        table.add_row(f"{vol:.2%}", f"{ret:.2%}", f"{sharpe:.2f}")
    console.print(table)

    best = max(rows, key=lambda r: r["sharpe"])
    console.print(
        f"  max Sharpe [bold]{best['sharpe']:.2f}[/] at "
        f"{best['return']:.2%} return / {best['volatility']:.2%} volatility"
    )
    _dump({"as_of": str(date.today()), "tickers": names, "curve": rows, "best": best}, json_out)


@cli.command("max-sharpe")
@click.argument("tickers", nargs=-1)
@click.option("--json", "json_out", default=None)
def max_sharpe(tickers, json_out) -> None:
    """Maximum Sharpe ratio portfolio."""
    names = _names(tickers)
    console.print(f"fetching {len(names)} tickers ...")
    prices = fetch_prices(names)
    mean_returns, cov = _stats(prices)
    ef = EfficientFrontier(mean_returns, cov, risk_free_rate=0.02)
    ef.maximum_sharpe_ratio()
    w = pd.Series(ef.weights, index=mean_returns.index)
    console.print(_weights_table(w, "Maximum Sharpe ratio portfolio"))
    ret, vol, sharpe = ef.properties(verbose=False)
    console.print(f"  return [bold]{ret:.2%}[/] · volatility [bold]{vol:.2%}[/] · Sharpe [bold]{sharpe:.2f}[/]")
    _dump({"as_of": str(date.today()), "tickers": names, "method": "max-sharpe",
           "weights": {k: round(float(v), 4) for k, v in w.items()},
           "return": round(float(ret), 6), "volatility": round(float(vol), 6),
           "sharpe": round(float(sharpe), 4)}, json_out)


@cli.command("min-vol")
@click.argument("tickers", nargs=-1)
@click.option("--json", "json_out", default=None)
def min_vol(tickers, json_out) -> None:
    """Minimum volatility portfolio."""
    names = _names(tickers)
    console.print(f"fetching {len(names)} tickers ...")
    prices = fetch_prices(names)
    mean_returns, cov = _stats(prices)
    ef = EfficientFrontier(mean_returns, cov, risk_free_rate=0.02)
    ef.minimum_volatility()
    w = pd.Series(ef.weights, index=mean_returns.index)
    console.print(_weights_table(w, "Minimum volatility portfolio"))
    ret, vol, sharpe = ef.properties(verbose=False)
    console.print(f"  return [bold]{ret:.2%}[/] · volatility [bold]{vol:.2%}[/] · Sharpe [bold]{sharpe:.2f}[/]")
    _dump({"as_of": str(date.today()), "tickers": names, "method": "min-vol",
           "weights": {k: round(float(v), 4) for k, v in w.items()},
           "return": round(float(ret), 6), "volatility": round(float(vol), 6),
           "sharpe": round(float(sharpe), 4)}, json_out)


@cli.command("target-return")
@click.argument("target", type=float)
@click.argument("tickers", nargs=-1)
@click.option("--json", "json_out", default=None)
def target_return(target, tickers, json_out) -> None:
    """Lowest-risk portfolio that reaches TARGET annual return (e.g. 0.15)."""
    names = _names(tickers)
    console.print(f"fetching {len(names)} tickers ...")
    prices = fetch_prices(names)
    mean_returns, cov = _stats(prices)
    ef = EfficientFrontier(mean_returns, cov, risk_free_rate=0.02)
    ef.efficient_return(target_return=target)
    w = pd.Series(ef.weights, index=mean_returns.index)
    console.print(_weights_table(w, f"Lowest risk at {target:.0%} target return"))
    ret, vol, sharpe = ef.properties(verbose=False)
    console.print(f"  return [bold]{ret:.2%}[/] · volatility [bold]{vol:.2%}[/] · Sharpe [bold]{sharpe:.2f}[/]")
    _dump({"as_of": str(date.today()), "tickers": names, "method": "target-return",
           "target": target, "weights": {k: round(float(v), 4) for k, v in w.items()},
           "return": round(float(ret), 6), "volatility": round(float(vol), 6),
           "sharpe": round(float(sharpe), 4)}, json_out)


@cli.command("target-vol")
@click.argument("target", type=float)
@click.argument("tickers", nargs=-1)
@click.option("--json", "json_out", default=None)
def target_vol(target, tickers, json_out) -> None:
    """Highest-return portfolio under a TARGET annual volatility (e.g. 0.18)."""
    names = _names(tickers)
    console.print(f"fetching {len(names)} tickers ...")
    prices = fetch_prices(names)
    mean_returns, cov = _stats(prices)
    ef = EfficientFrontier(mean_returns, cov, risk_free_rate=0.02)
    ef.efficient_volatility(target_volatility=target)
    w = pd.Series(ef.weights, index=mean_returns.index)
    console.print(_weights_table(w, f"Highest return at {target:.0%} volatility"))
    ret, vol, sharpe = ef.properties(verbose=False)
    console.print(f"  return [bold]{ret:.2%}[/] · volatility [bold]{vol:.2%}[/] · Sharpe [bold]{sharpe:.2f}[/]")
    _dump({"as_of": str(date.today()), "tickers": names, "method": "target-vol",
           "target": target, "weights": {k: round(float(v), 4) for k, v in w.items()},
           "return": round(float(ret), 6), "volatility": round(float(vol), 6),
           "sharpe": round(float(sharpe), 4)}, json_out)


@cli.command("monte-carlo")
@click.argument("tickers", nargs=-1)
@click.option("--trials", default=20000, help="Random portfolios to draw")
@click.option("--json", "json_out", default=None)
def monte_carlo(tickers, trials, json_out) -> None:
    """Random portfolios plotted against the frontier, to show where the optimum sits."""
    names = _names(tickers)
    console.print(f"fetching {len(names)} tickers ...")
    prices = fetch_prices(names)
    mean_returns, cov = _stats(prices)

    rng = np.random.default_rng(7)
    n = len(mean_returns)
    w = rng.random((trials, n))
    w /= w.sum(axis=1, keepdims=True)
    rets = w @ mean_returns.to_numpy()
    vols = np.sqrt(np.einsum("ij,jk,ik->i", w, cov.to_numpy(), w))
    sharpes = (rets - 0.02) / np.where(vols == 0, np.nan, vols)

    table = Table(title=f"Monte Carlo · {trials:,} random portfolios")
    table.add_column("", justify="left")
    table.add_column("Return", justify="right")
    table.add_column("Volatility", justify="right")
    table.add_column("Sharpe", justify="right")
    table.add_row("best random", f"{rets[sharpes.argmax() if not np.all(np.isnan(sharpes)) else 0]:.2%}",
                  f"{vols[sharpes.argmax() if not np.all(np.isnan(sharpes)) else 0]:.2%}",
                  f"{np.nanmax(sharpes):.2f}")
    table.add_row("median", f"{np.median(rets):.2%}", f"{np.median(vols):.2%}",
                  f"{np.nanmedian(sharpes):.2f}")
    console.print(table)
    _dump({"as_of": str(date.today()), "tickers": names, "trials": trials,
           "best_sharpe": round(float(np.nanmax(sharpes)), 4),
           "median_sharpe": round(float(np.nanmedian(sharpes)), 4)}, json_out)



@cli.command()
@click.argument("tickers", nargs=-1)
@click.option("--weights", default=None, help="Comma list like AAPL:0.4,MSFT:0.3,KO:0.3 (default: max Sharpe)")
@click.option("--risk-free", default=0.02)
@click.option("--json", "json_out", default=None)
def performance(tickers, weights, risk_free, json_out) -> None:
    """Portfolio performance: CAGR, volatility, Sharpe, Sortino, max drawdown, Calmar."""
    from . import performance as perf

    names = _names(tickers)
    console.print(f"fetching {len(names)} tickers ...")
    prices = fetch_prices(names)

    if weights:
        w = {}
        for part in weights.split(","):
            t, _, v = part.partition(":")
            if not t or not v:
                raise click.ClickException("weights must look like AAPL:0.4,MSFT:0.6")
            w[t.strip().upper()] = float(v)
    else:
        mean_returns, cov = _stats(prices)
        ef = EfficientFrontier(mean_returns, cov, risk_free_rate=risk_free)
        ef.maximum_sharpe_ratio()
        w = {str(k): float(v) for k, v in zip(mean_returns.index, ef.weights) if v > 0}

    rets = perf.daily_returns(prices, w)
    m = perf.metrics(rets, risk_free=risk_free, curve=True)

    table = Table(title="Portfolio performance")
    table.add_column("Metric")
    table.add_column("Value", justify="right")
    for label, key, pct in (
        ("Horizon (years)", "years", False),
        ("Total return", "total_return", True),
        ("CAGR", "cagr", True),
        ("Volatility", "volatility", True),
        ("Sharpe", "sharpe", False),
        ("Sortino", "sortino", False),
        ("Max drawdown", "max_drawdown", True),
        ("Calmar", "calmar", False),
        ("Hit rate", "hit_rate", True),
        ("Best day", "best_day", True),
        ("Worst day", "worst_day", True),
    ):
        val = m[key]
        table.add_row(label, f"{val:.2%}" if pct else f"{val}")
    console.print(table)
    _dump({"as_of": str(date.today()), "tickers": names,
           "weights": {k: round(v, 4) for k, v in w.items()}, **m}, json_out)


@cli.command()
@click.argument("tickers", nargs=-1)
@click.option("--value", default=100000.0, help="Portfolio value in USD")
@click.option("--weights", default=None, help="Current weights, AAPL:0.4,MSFT:0.6 (default: equal weight)")
@click.option("--target", default=None, help="Target weights, AAPL:0.5,MSFT:0.3,KO:0.2 (default: max Sharpe)")
@click.option("--min-trade", default=0.0, help="Ignore trades smaller than this many dollars")
@click.option("--json", "json_out", default=None)
def rebalance(tickers, value, weights, target, min_trade, json_out) -> None:
    """Portfolio rebalancing: the trades that move you back to target weights."""
    from . import performance as perf

    names = _names(tickers)
    console.print(f"fetching {len(names)} tickers ...")
    prices = fetch_prices(names)
    last = {t: float(prices[t].iloc[-1]) for t in prices.columns}

    def parse(spec: str | None) -> dict[str, float]:
        if not spec:
            return {}
        out = {}
        for part in spec.split(","):
            t, _, v = part.partition(":")
            if t and v:
                out[t.strip().upper()] = float(v)
        return out

    current = parse(weights) or {t: 1.0 / len(last) for t in last}
    if target:
        tgt = parse(target)
    else:
        mean_returns, cov = _stats(prices)
        ef = EfficientFrontier(mean_returns, cov, risk_free_rate=0.02)
        ef.maximum_sharpe_ratio()
        tgt = {str(k): float(v) for k, v in zip(mean_returns.index, ef.weights) if v > 0}

    rows = perf.rebalance_orders(current, tgt, value, last, min_trade=min_trade)
    table = Table(title=f"Rebalance to target · ${value:,.0f}")
    for col in ("Ticker", "Now", "Target", "Action", "Shares", "Value"):
        table.add_column(col, justify="right" if col != "Ticker" else "left")
    for r in rows:
        table.add_row(r["ticker"], f"{r['current_weight']:.1%}", f"{r['target_weight']:.1%}",
                      r["action"], f"{r['shares']:+.3f}", f"${r['value']:,.2f}")
    console.print(table)
    console.print(f"  turnover [bold]{perf.drift(current, tgt):.2%}[/] of the portfolio")
    _dump({"as_of": str(date.today()), "value": value, "current": current,
           "target": tgt, "orders": rows, "turnover": round(perf.drift(current, tgt), 4)}, json_out)



@cli.command("screen")
@click.argument("tickers", nargs=-1)
@click.option("--top", default=15, help="How many names to print")
@click.option("--json", "json_out", default=None)
def screen(tickers, top, json_out) -> None:
    """Rank a universe on momentum, trend, low volatility, drawdown and Sharpe."""
    from . import screen as sc

    names = _names(tickers)
    console.print(f"fetching {len(names)} tickers ...")
    prices = fetch_prices(names)
    rows = sc.rank(sc.compute(prices))
    if not rows:
        raise click.ClickException("not enough history to score any ticker")

    table = Table(title=f"Screen · {len(rows)} tickers scored · top {min(top, len(rows))}")
    table.add_column("#", justify="right", width=3)
    table.add_column("Ticker")
    table.add_column("Score", justify="right")
    table.add_column("12m", justify="right")
    table.add_column("Vol", justify="right")
    table.add_column("MaxDD", justify="right")
    table.add_column("Sharpe", justify="right")
    table.add_column("Momentum", justify="left")
    for i, r in enumerate(rows[:top], 1):
        table.add_row(str(i), r.ticker, f"{r.score:.3f}", f"{r.ret_12m:+.1%}",
                      f"{r.vol:.1%}", f"{r.max_dd:.1%}", f"{r.sharpe:.2f}",
                      "█" * max(1, int(round(r.score * 20))))
    console.print(table)
    console.print(f"  scored on {len(rows)} names · weights "
                  f"{', '.join(f'{k} {v:.0%}' for k, v in sc.WEIGHTS.items())}")
    _dump({"as_of": str(date.today()), "universe": len(rows),
           "weights": sc.WEIGHTS, "rows": [r.as_dict() for r in rows]}, json_out)


@cli.command()
@click.argument("tickers", nargs=-1)
@click.option("--json", "json_out", default=None)
def correlation(tickers, json_out) -> None:
    """Correlation matrix of daily returns."""
    from . import screen as sc

    names = _names(tickers)[:14]
    console.print(f"fetching {len(names)} tickers ...")
    prices = fetch_prices(names)
    label, matrix = sc.correlation(prices)
    if not label:
        raise click.ClickException("could not build a correlation matrix")

    table = Table(title="Correlation of daily returns")
    table.add_column("", justify="left")
    for n in label:
        table.add_column(n, justify="right", width=6)
    for i, n in enumerate(label):
        table.add_row(n, *[f"{matrix[i][j]:.2f}" for j in range(len(label))])
    console.print(table)
    _dump({"as_of": str(date.today()), "labels": label, "matrix": matrix}, json_out)


def main() -> None:
    try:
        cli()
    except KeyboardInterrupt:
        sys.exit(130)


if __name__ == "__main__":
    main()
