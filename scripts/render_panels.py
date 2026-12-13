"""Render the CLI's tables as SVG panels for the README.

ASCII tables read as "someone typed a terminal dump". A panel with a title bar,
a proper header row, zebra striping and right-aligned numbers reads as a product.
These are plain SVG, so GitHub renders them inline and they stay sharp at any
zoom.

Usage::

    python scripts/render_panels.py
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "assets"

BG = "#080c14"
PANEL = "#0d1626"
LINE = "#1b2b42"
TEXT = "#e6edf7"
MUT = "#8ba0bd"
ACC = "#7ee0ff"
ACC2 = "#c4b5fd"
UP = "#9ff0b6"
DN = "#ff9f9f"

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def _esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def panel(
    title: str,
    subtitle: str,
    columns: list[tuple[str, int, str]],
    rows: list[list[tuple[str, str]]],
    footer: str = "",
    width: int = 900,
) -> str:
    """One panel.

    ``columns`` is ``(label, width, align)``; ``rows`` holds ``(text, colour)``
    per cell so a number can be green, red or cyan without a second pass.
    """
    pad = 26
    row_h = 34
    head_h = 54
    title_h = 46
    body_h = head_h + row_h * len(rows) + (34 if footer else 8)
    height = title_h + body_h + pad

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="{MONO}">',
        f'<rect width="{width}" height="{height}" rx="14" fill="{BG}"/>',
        f'<rect x="0.5" y="0.5" width="{width-1}" height="{height-1}" rx="14" fill="none" stroke="{LINE}"/>',
        f'<path d="M0 14a14 14 0 0 1 14-14h{width-28}a14 14 0 0 1 14 14v{title_h-14}H0Z" fill="{PANEL}"/>',
        f'<line x1="0" y1="{title_h}" x2="{width}" y2="{title_h}" stroke="{LINE}"/>',
        f'<circle cx="24" cy="23" r="5" fill="#ff5f57"/>',
        f'<circle cx="42" cy="23" r="5" fill="#febc2e"/>',
        f'<circle cx="60" cy="23" r="5" fill="#28c840"/>',
        f'<text x="82" y="27" font-size="13" fill="{MUT}">{_esc(title)}</text>',
    ]
    if subtitle:
        parts.append(f'<text x="{width-24}" y="27" font-size="12" fill="{MUT}" text-anchor="end">{_esc(subtitle)}</text>')

    # header
    x = pad
    for idx, (label, w, align) in enumerate(columns):
        anchor = "end" if align == "right" else "start"
        tx = x + w - 10 if align == "right" else (x + (8 if idx else 0))
        parts.append(
            f'<text x="{tx}" y="{title_h + 32}" font-size="11" fill="{MUT}" '
            f'letter-spacing="1.1" text-anchor="{anchor}">{_esc(label.upper())}</text>'
        )
        x += w
    parts.append(f'<line x1="{pad}" y1="{title_h + head_h - 6}" x2="{width-pad}" y2="{title_h + head_h - 6}" stroke="{LINE}"/>')

    # rows
    y = title_h + head_h + 22
    for i, row in enumerate(rows):
        if i % 2 == 1:
            parts.append(f'<rect x="{pad-8}" y="{y-21}" width="{width-2*pad+16}" height="{row_h-6}" rx="6" fill="#0f1a2b"/>')
        x = pad
        for idx, ((text, colour), (_, w, align)) in enumerate(zip(row, columns)):
            anchor = "end" if align == "right" else "start"
            tx = x + w - 10 if align == "right" else (x + (10 if idx else 0))
            parts.append(
                f'<text x="{tx}" y="{y}" font-size="13.5" fill="{colour}" '
                f'text-anchor="{anchor}">{_esc(text)}</text>'
            )
            x += w
        y += row_h

    if footer:
        parts.append(f'<line x1="{pad}" y1="{y-10}" x2="{width-pad}" y2="{y-10}" stroke="{LINE}"/>')
        parts.append(f'<text x="{pad}" y="{y+14}" font-size="12.5" fill="{MUT}">{_esc(footer)}</text>')
    parts.append("</svg>")
    return "".join(parts)


def load(name: str) -> dict:
    p = ROOT / "site" / "data" / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def perf_panel() -> str:
    data = load("performance.json")
    if not data:
        return ""
    rows_raw = [
        ("Horizon (years)", f'{data["years"]:.1f}', TEXT),
        ("Total return", f'{data["total_return"]:.2%}', UP),
        ("CAGR", f'{data["cagr"]:.2%}', UP),
        ("Volatility", f'{data["volatility"]:.2%}', TEXT),
        ("Sharpe", f'{data["sharpe"]:.4f}', ACC),
        ("Sortino", f'{data["sortino"]:.4f}', ACC),
        ("Max drawdown", f'{data["max_drawdown"]:.2%}', DN),
        ("Calmar", f'{data["calmar"]:.4f}', ACC),
        ("Hit rate", f'{data["hit_rate"]:.2%}', TEXT),
        ("Best day", f'{data["best_day"]:.2%}', UP),
        ("Worst day", f'{data["worst_day"]:.2%}', DN),
    ]
    rows = [[(k, MUT), (v, c)] for k, v, c in rows_raw]
    return panel("frontier performance AAPL MSFT KO JPM XOM",
                 "3 years · daily returns",
                 [("Metric", 520, "left"), ("Value", 320, "right")],
                 rows,
                 footer="eleven metrics from one return series, so they cannot contradict each other")


def rebalance_panel() -> str:
    data = load("rebalance.json")
    if not data:
        return ""
    rows = []
    for r in data["orders"]:
        colour = UP if r["action"] == "buy" else DN if r["action"] == "sell" else MUT
        rows.append([
            (r["ticker"], ACC),
            (f'{r["current_weight"]:.1%}', MUT),
            (f'{r["target_weight"]:.1%}', MUT),
            (r["action"], colour),
            (f'{r["shares"]:+.3f}', TEXT),
            (f'${r["value"]:,.2f}', TEXT),
        ])
    return panel(f'frontier rebalance --value ${data["value"]:,.0f}',
                 "target weights → trade list",
                 [("Ticker", 110, "left"), ("Now", 110, "right"), ("Target", 118, "right"),
                  ("Action", 130, "left"), ("Shares", 150, "right"), ("Value", 190, "right")],
                 rows,
                 footer=f'turnover {data["turnover"]:.2%} of the portfolio — the cost is visible before you trade')


def frontier_panel() -> str:
    data = load("frontier.json")
    if not data:
        return ""
    rows = []
    for p in data.get("curve", []):
        rows.append([(f'{p["volatility"]:.2%}', TEXT), (f'{p["return"]:.2%}', UP), (f'{p["sharpe"]:.2f}', ACC)])
    best = data.get("best", {})
    return panel("frontier frontier AAPL MSFT NVDA JPM XOM KO --points 12",
                 "dominating points only",
                 [("Volatility", 260, "right"), ("Return", 260, "right"), ("Sharpe", 260, "right")],
                 rows,
                 footer=f'max Sharpe {best.get("sharpe", 0):.2f} at {best.get("return", 0):.2%} return / '
                        f'{best.get("volatility", 0):.2%} volatility — dominated points are dropped')


def weights_panel() -> str:
    data = load("picks.json")
    if not data:
        return ""
    rows = []
    for t, w in sorted(data.get("weights", {}).items(), key=lambda kv: -kv[1]):
        rows.append([(t, ACC), (f"{w:.2%}", TEXT), ("█" * max(1, int(round(w * 40))), ACC2)])
    return panel("frontier max-sharpe  (10 US tickers)",
                 f'solved {data.get("as_of", "")}',
                 [("Ticker", 160, "left"), ("Weight", 160, "right"), ("Allocation", 460, "left")],
                 rows,
                 footer=f'return {data.get("return", 0):.2%} · volatility {data.get("volatility", 0):.2%} · '
                        f'Sharpe {data.get("sharpe", 0):.2f} · Ledoit-Wolf covariance')


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    made = []
    for name, fn in (("panel-performance.svg", perf_panel),
                     ("panel-rebalance.svg", rebalance_panel),
                     ("panel-frontier.svg", frontier_panel),
                     ("panel-weights.svg", weights_panel)):
        svg = fn()
        if not svg:
            print(f"skip {name}: missing data")
            continue
        (OUT / name).write_text(svg, encoding="utf-8")
        made.append(name)
        print(f"wrote docs/assets/{name} ({len(svg)} bytes)")
    if not made:
        raise SystemExit("no panels written")


if __name__ == "__main__":
    main()
