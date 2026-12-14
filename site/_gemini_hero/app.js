(() => {
  'use strict';

  /**
   * Realistic US-equity sample datasets for the interactive hero workbench.
   * All returns are cumulative TWR percentages relative to period start.
   */
  const PORTFOLIOS = {
    growth: {
      name: 'Core US Growth',
      value: '$482,940.18',
      beta: '1.12',
      sharpe: '1.64',
      drawdown: '-8.4%',
      contributors: [
        { ticker: 'NVDA', delta: '+4.8%', pct: 92, neg: false },
        { ticker: 'MSFT', delta: '+3.1%', pct: 64, neg: false },
        { ticker: 'BRK.B', delta: '+2.2%', pct: 46, neg: false },
        { ticker: 'COST', delta: '+1.6%', pct: 34, neg: false },
        { ticker: 'UNH', delta: '-0.9%', pct: 22, neg: true }
      ],
      diagnostic: {
        tag: 'Tax & Risk Diagnostic',
        impact: '$3,420 est.',
        title: 'Harvest short-term loss in UNH without dropping healthcare weight.',
        body: 'Top 3 positions drive 46% of total beta. Rotating 32 shares of UNH into XLV preserves sector exposure while offsetting Q4 realized gains.',
        metric: 'Wash-sale clear · 31d'
      },
      series: {
        '1M': {
          labels: ['Nov 15', 'Nov 20', 'Nov 25', 'Nov 30', 'Dec 05', 'Dec 10', 'Dec 14'],
          port: [0.0, 0.8, 1.4, 1.1, 2.3, 2.9, 3.6],
          SPY:  [0.0, 0.4, 0.7, 0.6, 1.3, 1.6, 2.1],
          QQQ:  [0.0, 0.7, 1.1, 0.9, 1.9, 2.4, 3.0]
        },
        'YTD': {
          labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
          port: [0.0, 3.1, 6.2, 4.4, 8.9, 11.7, 14.2, 13.5, 16.4, 19.2, 22.1, 24.8],
          SPY:  [0.0, 2.0, 4.1, 2.6, 5.8, 7.9, 9.6, 9.2, 11.8, 13.7, 16.1, 18.4],
          QQQ:  [0.0, 2.8, 5.4, 3.2, 7.6, 10.2, 12.1, 11.0, 14.3, 16.5, 19.4, 21.6]
        },
        '1Y': {
          labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
          port: [0.0, 3.1, 6.2, 4.4, 8.9, 11.7, 14.2, 13.5, 16.4, 19.2, 22.1, 24.8],
          SPY:  [0.0, 2.0, 4.1, 2.6, 5.8, 7.9, 9.6, 9.2, 11.8, 13.7, 16.1, 18.4],
          QQQ:  [0.0, 2.8, 5.4, 3.2, 7.6, 10.2, 12.1, 11.0, 14.3, 16.5, 19.4, 21.6]
        },
        '3Y': {
          labels: ['Q1 24', 'Q2 24', 'Q3 24', 'Q4 24', 'Q1 25', 'Q2 25', 'Q3 25', 'Q4 25', 'Q1 26', 'Q2 26', 'Q3 26', 'Q4 26'],
          port: [0.0, 7.4, 13.2, 19.8, 24.5, 31.0, 36.2, 43.8, 49.4, 56.1, 63.8, 71.4],
          SPY:  [0.0, 4.9, 9.8, 14.5, 18.2, 23.1, 26.8, 32.0, 36.4, 41.2, 46.8, 52.6],
          QQQ:  [0.0, 6.8, 11.9, 18.4, 22.6, 28.9, 33.4, 40.1, 45.2, 51.0, 58.3, 64.9]
        },
        'ALL': {
          labels: ['2021', '2022', '2023', '2024', '2025', '2026'],
          port: [0.0, -11.4, 24.6, 56.2, 88.4, 134.8],
          SPY:  [0.0, -18.1, 4.9, 31.2, 54.6, 83.1],
          QQQ:  [0.0, -32.6, 4.2, 34.8, 63.5, 98.8]
        }
      }
    },

    dividend: {
      name: 'Dividend Quality',
      value: '$716,420.55',
      beta: '0.78',
      sharpe: '1.82',
      drawdown: '-4.9%',
      contributors: [
        { ticker: 'AVGO', delta: '+3.4%', pct: 86, neg: false },
        { ticker: 'JPM', delta: '+2.6%', pct: 66, neg: false },
        { ticker: 'ABBV', delta: '+1.9%', pct: 48, neg: false },
        { ticker: 'PG', delta: '+1.2%', pct: 32, neg: false },
        { ticker: 'O', delta: '-0.5%', pct: 16, neg: true }
      ],
      diagnostic: {
        tag: 'Yield & Tax Efficiency',
        impact: '+48 bps/yr',
        title: 'Move REIT distributions to IRA to cut ordinary income drag.',
        body: '21% of annual dividends are non-qualified. Shifting O and VICI into tax-advantaged lots lifts after-tax yield from 2.94% to 3.42%.',
        metric: 'Yield 3.42% · 28 holdings'
      },
      series: {
        '1M': {
          labels: ['Nov 15', 'Nov 20', 'Nov 25', 'Nov 30', 'Dec 05', 'Dec 10', 'Dec 14'],
          port: [0.0, 0.5, 0.9, 1.1, 1.6, 2.0, 2.4],
          SPY:  [0.0, 0.4, 0.7, 0.6, 1.3, 1.6, 2.1],
          QQQ:  [0.0, 0.7, 1.1, 0.9, 1.9, 2.4, 3.0]
        },
        'YTD': {
          labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
          port: [0.0, 1.8, 3.9, 3.4, 6.2, 8.1, 10.4, 11.2, 13.1, 15.0, 17.3, 19.6],
          SPY:  [0.0, 2.0, 4.1, 2.6, 5.8, 7.9, 9.6, 9.2, 11.8, 13.7, 16.1, 18.4],
          QQQ:  [0.0, 2.8, 5.4, 3.2, 7.6, 10.2, 12.1, 11.0, 14.3, 16.5, 19.4, 21.6]
        },
        '1Y': {
          labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
          port: [0.0, 1.8, 3.9, 3.4, 6.2, 8.1, 10.4, 11.2, 13.1, 15.0, 17.3, 19.6],
          SPY:  [0.0, 2.0, 4.1, 2.6, 5.8, 7.9, 9.6, 9.2, 11.8, 13.7, 16.1, 18.4],
          QQQ:  [0.0, 2.8, 5.4, 3.2, 7.6, 10.2, 12.1, 11.0, 14.3, 16.5, 19.4, 21.6]
        },
        '3Y': {
          labels: ['Q1 24', 'Q2 24', 'Q3 24', 'Q4 24', 'Q1 25', 'Q2 25', 'Q3 25', 'Q4 25', 'Q1 26', 'Q2 26', 'Q3 26', 'Q4 26'],
          port: [0.0, 4.2, 8.6, 13.8, 17.9, 22.4, 27.1, 32.8, 37.9, 43.2, 49.0, 55.4],
          SPY:  [0.0, 4.9, 9.8, 14.5, 18.2, 23.1, 26.8, 32.0, 36.4, 41.2, 46.8, 52.6],
          QQQ:  [0.0, 6.8, 11.9, 18.4, 22.6, 28.9, 33.4, 40.1, 45.2, 51.0, 58.3, 64.9]
        },
        'ALL': {
          labels: ['2021', '2022', '2023', '2024', '2025', '2026'],
          port: [0.0, -3.2, 14.8, 35.6, 61.9, 93.4],
          SPY:  [0.0, -18.1, 4.9, 31.2, 54.6, 83.1],
          QQQ:  [0.0, -32.6, 4.2, 34.8, 63.5, 98.8]
        }
      }
    },

    tech: {
      name: 'Mega-Cap Tech',
      value: '$319,610.90',
      beta: '1.38',
      sharpe: '1.49',
      drawdown: '-14.2%',
      contributors: [
        { ticker: 'NVDA', delta: '+8.2%', pct: 96, neg: false },
        { ticker: 'META', delta: '+5.1%', pct: 68, neg: false },
        { ticker: 'AMZN', delta: '+3.9%', pct: 52, neg: false },
        { ticker: 'GOOGL', delta: '+2.4%', pct: 34, neg: false },
        { ticker: 'ADBE', delta: '-1.8%', pct: 28, neg: true }
      ],
      diagnostic: {
        tag: 'Concentration Alert',
        impact: '64% Tech beta',
        title: 'QQQ overlap pushes semiconductor factor risk 2.3x above index.',
        body: 'Holding NVDA + QQQ + SMH creates 19.4% look-through exposure to a single issuer. Trimming SMH lowers portfolio drawdown risk by 310 bps.',
        metric: 'Look-through ETF X-ray'
      },
      series: {
        '1M': {
          labels: ['Nov 15', 'Nov 20', 'Nov 25', 'Nov 30', 'Dec 05', 'Dec 10', 'Dec 14'],
          port: [0.0, 1.3, 2.2, 1.5, 3.1, 4.0, 4.9],
          SPY:  [0.0, 0.4, 0.7, 0.6, 1.3, 1.6, 2.1],
          QQQ:  [0.0, 0.7, 1.1, 0.9, 1.9, 2.4, 3.0]
        },
        'YTD': {
          labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
          port: [0.0, 4.5, 8.8, 4.1, 11.4, 15.9, 19.2, 15.8, 20.6, 24.4, 28.9, 32.6],
          SPY:  [0.0, 2.0, 4.1, 2.6, 5.8, 7.9, 9.6, 9.2, 11.8, 13.7, 16.1, 18.4],
          QQQ:  [0.0, 2.8, 5.4, 3.2, 7.6, 10.2, 12.1, 11.0, 14.3, 16.5, 19.4, 21.6]
        },
        '1Y': {
          labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
          port: [0.0, 4.5, 8.8, 4.1, 11.4, 15.9, 19.2, 15.8, 20.6, 24.4, 28.9, 32.6],
          SPY:  [0.0, 2.0, 4.1, 2.6, 5.8, 7.9, 9.6, 9.2, 11.8, 13.7, 16.1, 18.4],
          QQQ:  [0.0, 2.8, 5.4, 3.2, 7.6, 10.2, 12.1, 11.0, 14.3, 16.5, 19.4, 21.6]
        },
        '3Y': {
          labels: ['Q1 24', 'Q2 24', 'Q3 24', 'Q4 24', 'Q1 25', 'Q2 25', 'Q3 25', 'Q4 25', 'Q1 26', 'Q2 26', 'Q3 26', 'Q4 26'],
          port: [0.0, 10.2, 16.8, 26.4, 31.2, 41.8, 47.6, 59.1, 66.5, 76.2, 85.4, 96.2],
          SPY:  [0.0, 4.9, 9.8, 14.5, 18.2, 23.1, 26.8, 32.0, 36.4, 41.2, 46.8, 52.6],
          QQQ:  [0.0, 6.8, 11.9, 18.4, 22.6, 28.9, 33.4, 40.1, 45.2, 51.0, 58.3, 64.9]
        },
        'ALL': {
          labels: ['2021', '2022', '2023', '2024', '2025', '2026'],
          port: [0.0, -36.4, 18.2, 64.8, 112.5, 178.4],
          SPY:  [0.0, -18.1, 4.9, 31.2, 54.6, 83.1],
          QQQ:  [0.0, -32.6, 4.2, 34.8, 63.5, 98.8]
        }
      }
    }
  };

  const BENCH_NAMES = {
    SPY: 'S&P 500',
    QQQ: 'Nasdaq-100'
  };

  const state = {
    portfolio: 'growth',
    range: '1Y',
    bench: 'SPY',
    activeIndex: null
  };

  // DOM Elements
  const pTabs = Array.from(document.querySelectorAll('.wb-ptab'));
  const rangeTabs = Array.from(document.querySelectorAll('.range-btn'));
  const benchBtns = Array.from(document.querySelectorAll('.bench-btn'));

  const elValue = document.getElementById('wb-value');
  const elAlphaPill = document.getElementById('wb-alpha-pill');
  const elReturn = document.getElementById('wb-return');
  const elBeta = document.getElementById('wb-beta');
  const elSharpe = document.getElementById('wb-sharpe');
  const elDrawdown = document.getElementById('wb-drawdown');

  const elReadoutDate = document.getElementById('readout-date');
  const elReadoutPort = document.getElementById('readout-port');
  const elReadoutBenchName = document.getElementById('readout-bench-name');
  const elReadoutBench = document.getElementById('readout-bench');
  const elReadoutSpread = document.getElementById('readout-spread');
  const elFigcaption = document.getElementById('chart-figcaption');

  const elContributors = document.getElementById('wb-contributors');
  const elDiagTag = document.getElementById('wb-diag-tag');
  const elDiagImpact = document.getElementById('wb-diag-impact');
  const elDiagTitle = document.getElementById('wb-diag-title');
  const elDiagBody = document.getElementById('wb-diag-body');
  const elDiagMetric = document.getElementById('wb-diag-metric');

  // SVG Chart Elements
  const svgChart = document.getElementById('perf-chart');
  const svgGrid = document.getElementById('chart-grid');
  const svgArea = document.getElementById('chart-area');
  const svgBenchLine = document.getElementById('chart-bench-line');
  const svgPortLine = document.getElementById('chart-port-line');
  const svgCrosshair = document.getElementById('chart-crosshair');
  const svgBenchDot = document.getElementById('chart-bench-dot');
  const svgPortDot = document.getElementById('chart-port-dot');
  const svgXLabels = document.getElementById('chart-x-labels');
  const svgYLabels = document.getElementById('chart-y-labels');

  const SVG_NS = 'http://www.w3.org/2000/svg';
  const CHART_BOUNDS = { left: 42, right: 586, top: 14, bottom: 156 };

  let currentPoints = [];

  function fmtPct(v) {
    const sign = v >= 0 ? '+' : '';
    return `${sign}${v.toFixed(1)}%`;
  }

  function fmtBps(diffPct) {
    const bps = Math.round(diffPct * 100);
    const sign = bps >= 0 ? '+' : '';
    return `${sign}${bps.toLocaleString('en-US')} bps`;
  }

  function createSvgEl(tag, attrs = {}) {
    const el = document.createElementNS(SVG_NS, tag);
    Object.entries(attrs).forEach(([k, v]) => el.setAttribute(k, String(v)));
    return el;
  }

  function renderChart() {
    const pData = PORTFOLIOS[state.portfolio];
    const s = pData.series[state.range];
    const portVals = s.port;
    const benchVals = s[state.bench];
    const labels = s.labels;
    const count = labels.length;

    const allVals = [...portVals, ...benchVals];
    let minVal = Math.min(...allVals);
    let maxVal = Math.max(...allVals);
    const pad = Math.max((maxVal - minVal) * 0.14, 1.5);
    minVal = Math.floor(minVal - pad);
    maxVal = Math.ceil(maxVal + pad);

    const { left, right, top, bottom } = CHART_BOUNDS;
    const width = right - left;
    const height = bottom - top;

    const getX = (i) => left + (count === 1 ? width : (i / (count - 1)) * width);
    const getY = (val) => bottom - ((val - minVal) / (maxVal - minVal || 1)) * height;

    // Horizontal Gridlines & Y-axis labels (4 ticks)
    svgGrid.innerHTML = '';
    svgYLabels.innerHTML = '';
    const ticks = 4;
    for (let t = 0; t < ticks; t++) {
      const ratio = t / (ticks - 1);
      const val = minVal + (maxVal - minVal) * (1 - ratio);
      const y = top + ratio * height;

      svgGrid.appendChild(createSvgEl('line', { x1: left, x2: right, y1: y.toFixed(1), y2: y.toFixed(1) }));
      const label = createSvgEl('text', {
        x: left - 8,
        y: (y + 3.5).toFixed(1),
        'text-anchor': 'end'
      });
      label.textContent = `${Math.round(val)}%`;
      svgYLabels.appendChild(label);
    }

    // X-axis labels (pick evenly spaced labels to prevent crowding)
    svgXLabels.innerHTML = '';
    const step = count > 8 ? 2 : 1;
    for (let i = 0; i < count; i++) {
      if (i !== 0 && i !== count - 1 && i % step !== 0) continue;
      const x = getX(i);
      const anchor = i === 0 ? 'start' : i === count - 1 ? 'end' : 'middle';
      const txt = createSvgEl('text', {
        x: x.toFixed(1),
        y: bottom + 18,
        'text-anchor': anchor
      });
      txt.textContent = labels[i];
      svgXLabels.appendChild(txt);
    }

    // Build paths
    currentPoints = labels.map((label, i) => ({
      label,
      x: getX(i),
      portVal: portVals[i],
      portY: getY(portVals[i]),
      benchVal: benchVals[i],
      benchY: getY(benchVals[i])
    }));

    const portPath = currentPoints
      .map((pt, i) => `${i === 0 ? 'M' : 'L'} ${pt.x.toFixed(1)} ${pt.portY.toFixed(1)}`)
      .join(' ');
    const benchPath = currentPoints
      .map((pt, i) => `${i === 0 ? 'M' : 'L'} ${pt.x.toFixed(1)} ${pt.benchY.toFixed(1)}`)
      .join(' ');
    const areaPath = `${portPath} L ${right} ${bottom} L ${left} ${bottom} Z`;

    svgPortLine.setAttribute('d', portPath);
    svgBenchLine.setAttribute('d', benchPath);
    svgArea.setAttribute('d', areaPath);

    const lastIdx = count - 1;
    state.activeIndex = lastIdx;
    updateReadout(lastIdx);

    // Update header KPI values for selected range
    const finalPort = portVals[lastIdx];
    const finalBench = benchVals[lastIdx];
    const spread = finalPort - finalBench;

    elReturn.textContent = fmtPct(finalPort);
    elReturn.classList.toggle('is-positive', finalPort >= 0);
    elReturn.classList.toggle('is-negative', finalPort < 0);

    elAlphaPill.textContent = `${fmtPct(spread)} vs ${state.bench}`;
    elAlphaPill.classList.toggle('is-negative-pill', spread < 0);

    elFigcaption.textContent = `${pData.name} returned ${fmtPct(finalPort)} over ${state.range} versus ${fmtPct(finalBench)} for ${BENCH_NAMES[state.bench]} (${fmtBps(spread)} active spread).`;
  }

  function updateReadout(idx) {
    if (!currentPoints.length) return;
    const clamped = Math.max(0, Math.min(currentPoints.length - 1, idx));
    const pt = currentPoints[clamped];
    const spread = pt.portVal - pt.benchVal;

    svgCrosshair.setAttribute('x1', pt.x.toFixed(1));
    svgCrosshair.setAttribute('x2', pt.x.toFixed(1));
    svgPortDot.setAttribute('cx', pt.x.toFixed(1));
    svgPortDot.setAttribute('cy', pt.portY.toFixed(1));
    svgBenchDot.setAttribute('cx', pt.x.toFixed(1));
    svgBenchDot.setAttribute('cy', pt.benchY.toFixed(1));

    elReadoutDate.textContent = pt.label;
    elReadoutPort.textContent = fmtPct(pt.portVal);
    elReadoutBenchName.textContent = BENCH_NAMES[state.bench];
    elReadoutBench.textContent = fmtPct(pt.benchVal);
    elReadoutSpread.textContent = fmtBps(spread);
    elReadoutSpread.classList.toggle('is-positive', spread >= 0);
    elReadoutSpread.classList.toggle('is-negative', spread < 0);
  }

  function renderPortfolio() {
    const pData = PORTFOLIOS[state.portfolio];

    elValue.textContent = pData.value;
    elBeta.textContent = pData.beta;
    elSharpe.textContent = pData.sharpe;
    elDrawdown.textContent = pData.drawdown;

    // Contributors
    elContributors.innerHTML = '';
    pData.contributors.forEach((item) => {
      const li = document.createElement('li');
      li.className = 'contrib-row';

      const ticker = document.createElement('span');
      ticker.className = 'contrib-ticker mono';
      ticker.textContent = item.ticker;

      const track = document.createElement('div');
      track.className = 'contrib-bar-track';
      track.setAttribute('aria-hidden', 'true');

      const fill = document.createElement('div');
      fill.className = `contrib-bar-fill${item.neg ? ' is-neg' : ''}`;
      fill.style.width = `${item.pct}%`;
      track.appendChild(fill);

      const delta = document.createElement('span');
      delta.className = `contrib-delta mono ${item.neg ? 'is-negative' : 'is-positive'}`;
      delta.textContent = item.delta;

      li.append(ticker, track, delta);
      elContributors.appendChild(li);
    });

    // Diagnostic card
    elDiagTag.textContent = pData.diagnostic.tag;
    elDiagImpact.textContent = pData.diagnostic.impact;
    elDiagTitle.textContent = pData.diagnostic.title;
    elDiagBody.textContent = pData.diagnostic.body;
    elDiagMetric.textContent = pData.diagnostic.metric;

    renderChart();
  }

  // Accessible tablist helper (roving tabindex + Left/Right/Home/End)
  function wireTablist(tabs, onSelect) {
    tabs.forEach((tab, index) => {
      tab.addEventListener('click', () => {
        activateTab(tabs, index, onSelect);
      });
      tab.addEventListener('keydown', (e) => {
        let next = null;
        if (e.key === 'ArrowRight') next = (index + 1) % tabs.length;
        else if (e.key === 'ArrowLeft') next = (index - 1 + tabs.length) % tabs.length;
        else if (e.key === 'Home') next = 0;
        else if (e.key === 'End') next = tabs.length - 1;
        if (next !== null) {
          e.preventDefault();
          activateTab(tabs, next, onSelect);
          tabs[next].focus();
        }
      });
    });
  }

  function activateTab(tabs, activeIdx, onSelect) {
    tabs.forEach((t, i) => {
      const selected = i === activeIdx;
      t.setAttribute('aria-selected', String(selected));
      t.tabIndex = selected ? 0 : -1;
    });
    onSelect(tabs[activeIdx]);
  }

  wireTablist(pTabs, (tab) => {
    state.portfolio = tab.dataset.portfolio;
    renderPortfolio();
  });

  wireTablist(rangeTabs, (tab) => {
    state.range = tab.dataset.range;
    renderChart();
  });

  benchBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      state.bench = btn.dataset.bench;
      benchBtns.forEach((b) => b.setAttribute('aria-pressed', String(b === btn)));
      renderChart();
    });
  });

  // Pointer & Keyboard Crosshair Scrubbing on SVG Chart
  function handleChartPointer(clientX) {
    const rect = svgChart.getBoundingClientRect();
    const relX = ((clientX - rect.left) / rect.width) * 600;
    const { left, right } = CHART_BOUNDS;
    const norm = Math.max(0, Math.min(1, (relX - left) / (right - left)));
    const idx = Math.round(norm * (currentPoints.length - 1));
    state.activeIndex = idx;
    updateReadout(idx);
  }

  svgChart.addEventListener('pointermove', (e) => {
    handleChartPointer(e.clientX);
  });

  svgChart.addEventListener('pointerleave', () => {
    state.activeIndex = currentPoints.length - 1;
    updateReadout(state.activeIndex);
  });

  svgChart.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') {
      e.preventDefault();
      state.activeIndex = Math.max(0, (state.activeIndex ?? currentPoints.length - 1) - 1);
      updateReadout(state.activeIndex);
    } else if (e.key === 'ArrowRight') {
      e.preventDefault();
      state.activeIndex = Math.min(currentPoints.length - 1, (state.activeIndex ?? 0) + 1);
      updateReadout(state.activeIndex);
    }
  });

  // Secondary CTA cycles & focuses the live workbench smoothly
  const sampleBtn = document.getElementById('try-sample-btn');
  if (sampleBtn) {
    sampleBtn.addEventListener('click', (e) => {
      e.preventDefault();
      const order = ['growth', 'dividend', 'tech'];
      const nextIdx = (order.indexOf(state.portfolio) + 1) % order.length;
      activateTab(pTabs, nextIdx, (tab) => {
        state.portfolio = tab.dataset.portfolio;
        renderPortfolio();
      });
      pTabs[nextIdx].focus({ preventScroll: false });
    });
  }

  // Native <dialog> wiring for Primary CTA
  const dialog = document.getElementById('connect-dialog');
  const dialogClose = document.getElementById('dialog-close');
  const dialogFeedback = document.getElementById('dialog-feedback');
  const quickForm = document.getElementById('quick-ticker-form');
  const tickerInput = document.getElementById('ticker-input');

  document.querySelectorAll('[data-open-connect]').forEach((trigger) => {
    trigger.addEventListener('click', (e) => {
      e.preventDefault();
      dialogFeedback.textContent = '';
      dialog.showModal();
    });
  });

  dialogClose.addEventListener('click', () => dialog.close());

  dialog.addEventListener('click', (e) => {
    if (e.target === dialog) dialog.close();
  });

  document.querySelectorAll('.broker-option').forEach((btn) => {
    btn.addEventListener('click', () => {
      dialogFeedback.textContent = `Ready for read-only ${btn.dataset.broker} handoff (demo preview).`;
    });
  });

  quickForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const cleaned = tickerInput.value
      .toUpperCase()
      .split(/[,\s]+/)
      .map((s) => s.replace(/[^A-Z.]/g, ''))
      .filter(Boolean)
      .slice(0, 8);
    if (!cleaned.length) {
      dialogFeedback.textContent = 'Enter at least one US ticker symbol (e.g. NVDA, MSFT, VOO).';
      tickerInput.focus();
      return;
    }
    dialogFeedback.textContent = `Queued instant attribution preview for ${cleaned.join(', ')} (${cleaned.length} holdings).`;
  });

  // Initial render
  renderPortfolio();
})();
