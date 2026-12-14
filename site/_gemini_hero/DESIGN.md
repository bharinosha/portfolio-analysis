# Basis — US-Stock Portfolio Analysis Hero Design System

## 1. Product Positioning & Audience
- **Product**: **Basis** (`basis.markets`) — Institutional-grade US-stock portfolio analytics for serious individual investors, active stock pickers, and RIAs.
- **Core Job-to-be-Done**: Brokerages show raw P&L; Basis decomposes *why* a US equity portfolio beats or lags the S&P 500 / Nasdaq-100 (true time-weighted return, active alpha, beta, factor/sector concentration, dividend yield, and tax-loss harvesting opportunities).
- **Primary Conversion**: Connect a read-only brokerage account (`Analyze your portfolio`) or inspect live sample portfolios directly in the hero workbench.

## 2. Visual Direction — Swiss Editorial × Institutional Precision
Deliberately rejects generic AI-SaaS tropes (no dark-purple gradients, no glowing neon blobs, no emoji icons, no symmetrical 3-card clutter). Anchored in the visual grammar of **Financial Times / Stripe / Mercury / Koyfin**:
- Architectural hairline rules (`1px solid`), crisp tabular numbers, calm whitespace rhythm, and one unmistakable focal centerpiece: a live, interactive US-equity portfolio workbench.

## 3. Color System (`color-scheme: light dark` via CSS `light-dark()`)
All tokens adapt automatically to OS light/dark preference with WCAG AA+ contrast (>= 4.5:1 body text, >= 3:1 UI graphics & focus rings).

| Role | Light Mode | Dark Mode | Usage |
| :--- | :--- | :--- | :--- |
| Canvas (`--bg-canvas`) | `#F7F7F4` | `#0A0C10` | Page background (warm alabaster / deep obsidian) |
| Surface (`--bg-surface`) | `#FFFFFF` | `#12161E` | Interactive workbench card, modal dialog |
| Surface Subtle (`--bg-subtle`) | `#F0F1EE` | `#1A1F2B` | Pill tabs, KPI rails, table header |
| Hairline Border (`--border`) | `#E1E4E8` | `#242A38` | 1px architectural dividers |
| Strong Border (`--border-strong`) | `#C8CDD6` | `#353E52` | Interactive hover borders & inputs |
| Ink Primary (`--text-primary`) | `#0E1116` | `#F3F5F8` | Headlines, primary financial values |
| Ink Secondary (`--text-secondary`) | `#4B5563` | `#9CA3AF` | Subheadline, metadata labels |
| Ink Muted (`--text-muted`) | `#6B7280` | `#7C8596` | Axis ticks, brokerage captions |
| Accent Primary (`--cta-bg`) | `#111827` | `#F3F5F8` | Primary CTA fill (inverted high-contrast) |
| Positive / Alpha (`--positive`) | `#0A7B5C` | `#34D399` | Active alpha, gains, positive attribution |
| Positive Wash (`--positive-soft`) | `#E6F5F0` | `rgba(52,211,153,0.14)` | Alpha badge background |
| Negative / Risk (`--negative`) | `#C43B33` | `#F87171` | Drawdowns, negative spread |
| Alert / Tax (`--warning`) | `#9A5B13` | `#FBBF24` | Concentration & tax-loss diagnostic callout |
| Benchmark Line (`--benchmark`) | `#7C8696` | `#6B7487` | Dashed S&P 500 / Nasdaq-100 comparison line |

## 4. Typography & Numeric Precision
- **Display Serif**: `'Newsreader', Georgia, 'Times New Roman', serif` — editorial authority on `<h1>` (`clamp(2.35rem, 1.5rem + 2.5vw, 3.75rem)`, ratio 1.6x <= 2.5x for WCAG 200% zoom, `line-height: 1.06`, `letter-spacing: -0.025em`).
- **UI Sans**: `'Inter', system-ui, -apple-system, sans-serif` — neutral legibility for navigation, body (`1.0625rem`, `line-height: 1.6`), and buttons.
- **Financial Mono**: `'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace` — paired with `font-variant-numeric: tabular-nums` on every dollar amount, percentage, beta, Sharpe ratio, ticker weight, and chart date readout so values never jitter during state transitions.

## 5. Layout, Spacing & Container Architecture
- **Max container width**: `1280px` with fluid inline padding `clamp(1.25rem, 3vw, 2.5rem)`.
- **Above-the-fold Hero Grid**: Asymmetric 12-column desktop split (`5fr` narrative left + `7fr` interactive workbench right, `gap: clamp(2rem, 4vw, 4rem)`), aligned to fit cleanly within `1440×900` desktop viewports.
- **Container Queries**: The interactive workbench declares `container-type: inline-size` so its KPI strip and bottom 2-column attribution/diagnostic split adapt cleanly to the card's own width across desktop, tablet, and `390px` mobile without viewport hacks.
- **Radii**: `6px` small controls, `10px` buttons/inputs, `14px` outer analytical workbench frame.

## 6. Interactive Craft, Motion & Accessibility
- **Interactive Workbench States**:
  - 3 realistic US equity portfolios (`Core US Growth`, `Dividend Quality`, `Mega-Cap Tech`) update KPIs, chart path, attribution bars, and actionable tax/risk diagnostic simultaneously.
  - Timeframe tabs (`1M`, `YTD`, `1Y`, `3Y`, `ALL`) with full ARIA `tablist`/`tab` arrow-key navigation.
  - Benchmark toggle (`SPY` vs `QQQ`) recalculates active alpha in real time.
  - Pointer & keyboard-navigable SVG crosshair scrub showing date, portfolio return, benchmark return, and active spread in basis points (`bps`).
  - Native `<dialog>` modal on `Analyze your portfolio` CTA demonstrating read-only brokerage sync or ticker-weight CSV paste.
- **Motion Discipline**: Compositor-only `opacity`/`transform` transitions (`180ms–260ms`, `cubic-bezier(0.22, 1, 0.36, 1)`), strictly gated behind `@media (prefers-reduced-motion: no-preference)`.
- **Accessibility**: Semantic landmarks (`<header>`, `<nav aria-label="Primary">`, `<main>`), skip link, single `<h1>`, `min-block-size: 40px` (`44px` on `pointer: coarse`) targets, high-contrast `:focus-visible` outlines (`2px` with `3px` offset), and screen-reader accessible chart summary + live readout.
