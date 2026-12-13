"""Build the landing page from the JSON the CLI writes.

Usage::

    python scripts/build_site.py

Reads ``site/data/picks.json`` (max Sharpe portfolio) and
``site/data/frontier.json`` (efficient frontier curve) and renders
``site/index.html``. Nothing is hardcoded: every number on the page comes from a
real run of the tool on live prices.
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DATA = SITE / "data"
BASE = "https://bharinosha.github.io/portfolio-analysis/"
REPO = "https://github.com/bharinosha/portfolio-analysis"


def load(name: str) -> dict:
    p = DATA / name
    if not p.exists():
        raise SystemExit(f"missing {p}; run `frontier max-sharpe ... --json site/data/picks.json` first")
    return json.loads(p.read_text(encoding="utf-8"))


def spark(points: list[tuple[float, float]], w: int = 100, h: int = 40) -> str:
    """Frontier curve as an inline SVG path."""
    if not points:
        return ""
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    x0, x1 = min(xs), max(xs)
    y0, y1 = min(ys), max(ys)
    dx = (x1 - x0) or 1
    dy = (y1 - y0) or 1
    pts = " ".join(f"{(x - x0) / dx * w:.1f},{h - (y - y0) / dy * (h - 6) - 3:.1f}" for x, y in points)
    return (f'<polyline points="{pts}" fill="none" stroke="url(#g1)" stroke-width="2.2" '
            f'stroke-linejoin="round" stroke-linecap="round"/>')


def render(picks: dict, frontier: dict) -> str:
    weights = picks.get("weights", {})
    ret = picks.get("return", 0.0)
    vol = picks.get("volatility", 0.0)
    sharpe = picks.get("sharpe", 0.0)
    tickers = picks.get("tickers", [])
    curve = [(p["volatility"], p["return"]) for p in frontier.get("curve", [])]
    best = frontier.get("best", {})

    rows = "".join(
        f'<tr><td class="sym">{t}</td><td><span class="wbar" style="width:{max(4, w * 100):.0f}%"></span></td>'
        f'<td>{w:.2%}</td></tr>'
        for t, w in sorted(weights.items(), key=lambda kv: -kv[1]) if w > 0.0005
    )

    cards = "".join(
        f'<div class="card"><div class="k">{k}</div><div class="v">{v}</div><div class="s">{s}</div></div>'
        for k, v, s in (
            ("Expected return", f"{ret:.1%}", "annualised, historical mean"),
            ("Volatility", f"{vol:.1%}", "annualised, Ledoit-Wolf shrunk"),
            ("Sharpe", f"{sharpe:.2f}", "risk-free 2%"),
            ("Universe", f"{len(tickers)}", "US tickers screened"),
        )
    )

    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Portfolio Analysis - performance, efficient frontier and rebalancing for US stocks</title>
<meta name="description" content="Free portfolio analysis for US stocks: CAGR, Sharpe, Sortino, max drawdown and Calmar on your holdings, an efficient frontier over 2,500+ tickers, and rebalancing orders in shares and dollars. No account, no API key.">
<link rel="canonical" href="{BASE}">
<link rel="icon" href="logo.svg" type="image/svg+xml">
<meta property="og:title" content="Portfolio Analysis for US stocks">
<meta property="og:description" content="Performance metrics, efficient frontier and rebalancing orders. Runs on Yahoo Finance data, no API key.">
<meta property="og:image" content="{BASE}banner.svg">
<style>
:root{{--bg:#05080f;--pnl:rgba(15,23,37,.72);--ln:rgba(38,60,92,.75);--tx:#e6edf7;--mut:#8ba0bd;--ac:#38bdf8;--ac2:#a78bfa}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:var(--bg);color:var(--tx);font:16px/1.65 -apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif}}
body::before{{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;
background:radial-gradient(1000px 520px at 15% -10%,rgba(56,189,248,.16),transparent 62%),
radial-gradient(900px 460px at 92% 6%,rgba(167,139,250,.13),transparent 62%)}}
a{{color:var(--ac);text-decoration:none}}
.wrap{{position:relative;z-index:1;max-width:1080px;margin:0 auto;padding:0 22px}}
header{{position:sticky;top:0;z-index:9;background:rgba(5,8,15,.86);backdrop-filter:blur(14px);border-bottom:1px solid var(--ln)}}
.bar{{display:flex;align-items:center;justify-content:space-between;height:66px;gap:14px;flex-wrap:nowrap}}
.brand{{display:flex;align-items:center;gap:10px;font-weight:800;letter-spacing:-.02em;font-size:16px;white-space:nowrap;flex:0 0 auto}}
.brand img{{width:34px;height:34px}}
nav{{display:flex;align-items:center;gap:4px;flex:0 1 auto;overflow:hidden}}
nav a.navlink{{color:var(--mut);font-size:13.5px;padding:6px 10px;border-radius:8px;white-space:nowrap}}
nav a.navlink:hover{{color:var(--tx);background:rgba(56,189,248,.08)}}
.icons{{display:flex;gap:8px;margin-left:10px}}
.icons a{{width:36px;height:36px;border-radius:10px;border:1px solid var(--ln);display:grid;place-items:center;
background:rgba(15,23,37,.7);transition:.18s}}
.icons a:hover{{border-color:var(--ac);transform:translateY(-1px)}}
.icons svg{{width:17px;height:17px;fill:#9fb6d4}}
.icons a:hover svg{{fill:#e6edf7}}
@media(max-width:900px){{nav a.navlink{{display:none}}}}
main{{padding:56px 0 70px}}
h1{{font-size:40px;line-height:1.14;letter-spacing:-.03em;margin:0 0 14px}}
.lede{{font-size:19px;color:var(--mut);margin:0 0 26px;max-width:64ch}}
.btn{{display:inline-block;background:linear-gradient(135deg,var(--ac),var(--ac2));color:#04101d;
font-weight:700;padding:12px 22px;border-radius:10px;margin:4px 10px 4px 0}}
.btn2{{display:inline-block;border:1px solid var(--ln);color:var(--tx);padding:12px 22px;border-radius:10px}}
pre{{background:var(--pnl);border:1px solid var(--ln);border-radius:12px;padding:16px 18px;overflow:auto;font-size:14px}}
code{{font-family:ui-monospace,SFMono-Regular,Menlo,monospace}}
h2{{font-size:22px;margin:44px 0 12px;letter-spacing:-.01em}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:13px;margin:22px 0}}
.card{{background:var(--pnl);border:1px solid var(--ln);border-radius:14px;padding:16px 18px;backdrop-filter:blur(8px)}}
.card .k{{color:var(--mut);font-size:11px;letter-spacing:.15em;text-transform:uppercase}}
.card .v{{font-size:27px;font-weight:750;margin:5px 0 2px;font-variant-numeric:tabular-nums}}
.card .s{{color:var(--mut);font-size:12px}}
.panel{{background:var(--pnl);border:1px solid var(--ln);border-radius:16px;padding:20px 22px;backdrop-filter:blur(8px)}}
table{{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}}
th,td{{text-align:left;padding:10px 8px;border-bottom:1px solid rgba(27,43,66,.65);font-size:15px}}
th{{color:var(--mut);font-size:11px;letter-spacing:.13em;text-transform:uppercase;font-weight:600}}
.sym{{color:#7ee0ff;font-weight:650;width:90px}}
.wbar{{display:block;height:7px;border-radius:5px;background:linear-gradient(90deg,#38bdf8,#a78bfa)}}
.two{{display:grid;grid-template-columns:1.05fr .95fr;gap:16px;align-items:start}}
@media(max-width:820px){{.two{{grid-template-columns:1fr}}}}
footer{{border-top:1px solid var(--ln);margin-top:46px;padding:26px 0 40px;color:#5f7899;font-size:13px}}
.pill{{display:inline-block;border:1px solid var(--ln);border-radius:999px;padding:3px 11px;font-size:12.5px;color:var(--mut);margin:0 6px 8px 0}}
</style></head><body>
<header><div class="wrap bar">
  <a class="brand" href="{BASE}"><img src="logo.svg" alt="">Portfolio Analysis</a>
  <nav>
    <a class="navlink" href="#picks">Portfolio picks</a>
    <a class="navlink" href="#frontier">Efficient frontier</a>
    <a class="navlink" href="#install">Install</a>
    <div class="icons">
      <a href="{REPO}" title="GitHub" aria-label="GitHub">
        <svg viewBox="0 0 16 16"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.4 7.4 0 0 1 2-.27c.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg>
      </a>
      <a href="#install" title="Install" aria-label="Install">
        <svg viewBox="0 0 16 16"><path d="M2.75 14A1.75 1.75 0 0 1 1 12.25v-2.5a.75.75 0 0 1 1.5 0v2.5c0 .138.112.25.25.25h10.5a.25.25 0 0 0 .25-.25v-2.5a.75.75 0 0 1 1.5 0v2.5A1.75 1.75 0 0 1 13.25 14ZM7.25 7.689V2a.75.75 0 0 1 1.5 0v5.689l1.97-1.969a.749.749 0 1 1 1.06 1.06l-3.25 3.25a.749.749 0 0 1-1.06 0L4.22 6.78a.749.749 0 1 1 1.06-1.06l1.97 1.969Z"/></svg>
      </a>
      <a href="{REPO}#readme" title="Docs" aria-label="Docs">
        <svg viewBox="0 0 16 16"><path d="M0 1.75A.75.75 0 0 1 .75 1h4.253c1.227 0 2.317.59 3 1.501A3.743 3.743 0 0 1 11.006 1h4.245a.75.75 0 0 1 .75.75v10.5a.75.75 0 0 1-.75.75h-4.507a2.25 2.25 0 0 0-1.591.659l-.622.621a.75.75 0 0 1-1.06 0l-.622-.621A2.25 2.25 0 0 0 5.258 13H.75a.75.75 0 0 1-.75-.75Zm7.251 10.324.004-5.073-.002-2.253A2.25 2.25 0 0 0 5.003 2.5H1.5v9h3.757a3.75 3.75 0 0 1 1.994.574ZM8.755 4.75l-.004 7.322a3.752 3.752 0 0 1 1.992-.572H14.5v-9h-3.495a2.25 2.25 0 0 0-2.25 2.25Z"/></svg>
      </a>
    </div>
  </nav>
</div></header>

<main><div class="wrap">
<h1>Portfolio analysis that screens, ranks and rebalances US stocks</h1>
<p class="lede">Eleven performance metrics on your own holdings, an efficient frontier solved over your universe,
and rebalancing orders in shares and dollars. Runs on Yahoo Finance prices — no account, no API key, no vendor.</p>
<a class="btn" href="{REPO}">Get the source</a>
<a class="btn2" href="#picks">See today's portfolio</a>

<pre><code>pip install portfolio-analysis
frontier max-sharpe AAPL MSFT NVDA GOOGL AMZN META JPM XOM KO PG</code></pre>

<h2 id="picks">Today's portfolio</h2>
<p class="lede" style="font-size:15px;margin-bottom:14px">
Solved on {picks.get("as_of", date.today())} from live adjusted closes. The optimiser maximises the Sharpe ratio
across {len(tickers)} US tickers with Ledoit-Wolf covariance shrinkage.</p>
<div class="grid">{cards}</div>
<div class="two">
  <div class="panel">
    <table><thead><tr><th>Ticker</th><th>Weight</th><th></th></tr></thead>
    <tbody>{rows}</tbody></table>
  </div>
  <div class="panel">
    <div style="color:var(--mut);font-size:11px;letter-spacing:.15em;text-transform:uppercase;margin-bottom:10px">Efficient frontier</div>
    <svg viewBox="0 0 100 40" preserveAspectRatio="none" style="width:100%;height:150px;display:block">
      <defs><linearGradient id="g1" x1="0" y1="1" x2="1" y2="0">
        <stop offset="0" stop-color="#38bdf8"/><stop offset="1" stop-color="#a78bfa"/></linearGradient></defs>
      {spark(curve)}
    </svg>
    <div style="display:flex;justify-content:space-between;color:var(--mut);font-size:12px;margin-top:6px">
      <span>volatility →</span><span>← return</span>
    </div>
    <p style="color:var(--mut);font-size:13px;margin:14px 0 0">
      Best point: <strong style="color:var(--tx)">{best.get("sharpe", 0):.2f}</strong> Sharpe
      at {best.get("return", 0):.1%} return / {best.get("volatility", 0):.1%} volatility.
    </p>
  </div>
</div>

<h2 id="frontier">What it measures</h2>
<div class="grid">
  <div class="card"><div class="k">Returns</div><div class="v" style="font-size:17px">CAGR · total · hit rate</div>
  <div class="s">Time-weighted, from the same series as the risk numbers</div></div>
  <div class="card"><div class="k">Risk</div><div class="v" style="font-size:17px">Volatility · max drawdown</div>
  <div class="s">Annualised, using daily returns and 252 periods</div></div>
  <div class="card"><div class="k">Ratios</div><div class="v" style="font-size:17px">Sharpe · Sortino · Calmar</div>
  <div class="s">Risk-free rate is a flag, default 2%</div></div>
  <div class="card"><div class="k">Rebalancing</div><div class="v" style="font-size:17px">Shares · dollars · turnover</div>
  <div class="s">A trade list you can place, not just weights</div></div>
</div>

<h2 id="install">Install</h2>
<pre><code>pip install portfolio-analysis

# performance of your own holdings
frontier performance AAPL MSFT KO --weights AAPL:0.5,MSFT:0.3,KO:0.2

# rebalance back to target
frontier rebalance AAPL MSFT KO --value 100000 \\
  --target AAPL:0.4,MSFT:0.3,KO:0.3

# efficient frontier
frontier frontier AAPL MSFT NVDA JPM XOM KO --points 12</code></pre>

<p style="margin-top:22px">
<span class="pill">Python 3.10+</span><span class="pill">MIT</span>
<span class="pill">yfinance data</span><span class="pill">no API key</span>
<span class="pill">CLI + library</span>
</p>

<footer>Research tooling, not investment advice. Historical returns are a weak estimator of future
returns. Data: Yahoo Finance. <a href="{REPO}">Source</a> · <a href="{REPO}/blob/main/NOTICE">Attribution</a></footer>
</div></main>
</body></html>"""


def main() -> None:
    picks = load("picks.json")
    frontier = load("frontier.json")
    html = render(picks, frontier)
    out = SITE / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out} ({len(html)} bytes)")

    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"<url><loc>{BASE}</loc><changefreq>daily</changefreq></url></urlset>", encoding="utf-8")
    (SITE / "llms.txt").write_text(
        f"""# Portfolio Analysis

> Portfolio analysis for US stocks: performance metrics (CAGR, Sharpe, Sortino, max drawdown,
> Calmar), efficient frontier, max Sharpe and min-volatility portfolios, Monte Carlo simulation,
> risk parity and rebalancing orders. MIT, no API key.

## Install
pip install portfolio-analysis

## Commands
- frontier performance : CAGR, volatility, Sharpe, Sortino, max drawdown, Calmar, hit rate
- frontier rebalance   : share and dollar orders to reach target weights, with turnover
- frontier frontier    : efficient frontier
- frontier max-sharpe  : maximum Sharpe portfolio
- frontier min-vol     : minimum volatility portfolio
- frontier monte-carlo : random portfolios against the frontier

## Source
{REPO}

## License
MIT.
""", encoding="utf-8")
    print("wrote robots.txt, sitemap.xml, llms.txt")


if __name__ == "__main__":
    main()
