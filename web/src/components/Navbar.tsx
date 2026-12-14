import { useState } from 'react';
import { Menu, Terminal, X, ArrowUpRight, ArrowDownRight } from 'lucide-react';
import { GitHubIcon } from './GitHubIcon';
import { TICKER_TAPE } from '../data/portfolioData';

const NAV_LINKS = [
  { href: '#terminal', label: 'Terminal' },
  { href: '#modules', label: 'Modules' },
  { href: '#cli', label: 'CLI' },
  { href: '#compare', label: 'Compare' },
  { href: '#faq', label: 'FAQ' },
];

export function Navbar() {
  const [mobileOpen, setMobileOpen] = useState(false);

  return (
    <header className="sticky top-0 z-40 border-b border-[#192638] bg-[#04070c]/92 backdrop-blur-md">
      {/* Top US-market telemetry ticker rail */}
      <div
        className="ticker-rail border-b border-[#131f30] bg-[#060b13] text-[11px] leading-none"
        aria-label="Sample US market and portfolio telemetry"
      >
        <div className="mx-auto flex max-w-7xl items-center">
          <div className="flex shrink-0 items-center gap-2 border-r border-[#192638] bg-[#080e18] px-3 py-2 text-[#22d3ee]">
            <span className="inline-block h-1.5 w-1.5 rounded-full bg-[#34d399]" aria-hidden="true" />
            <span className="font-semibold tracking-wider uppercase">US-EQ</span>
            <span className="hidden text-[#7489a6] sm:inline">LOCAL ENGINE</span>
          </div>
          <div className="overflow-hidden py-2">
            <div className="ticker-track tnum gap-6 px-4">
              {[...TICKER_TAPE, ...TICKER_TAPE].map((item, idx) => (
                <div
                  key={`${item.symbol}-${idx}`}
                  aria-hidden={idx >= TICKER_TAPE.length ? true : undefined}
                  className="flex shrink-0 items-center gap-2 whitespace-nowrap"
                >
                  <span className="font-semibold text-[#e6edf7]">{item.symbol}</span>
                  <span className="text-[#96a8c1]">{item.value}</span>
                  <span
                    className={`inline-flex items-center gap-0.5 ${
                      item.positive ? 'text-[#34d399]' : 'text-[#a78bfa]'
                    }`}
                  >
                    {item.positive ? (
                      <ArrowUpRight className="h-3 w-3" aria-hidden="true" />
                    ) : (
                      <ArrowDownRight className="h-3 w-3" aria-hidden="true" />
                    )}
                    {item.delta}
                  </span>
                  <span className="ml-2 text-[#1e2f47]" aria-hidden="true">
                    /
                  </span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>

      {/* Main sticky command header */}
      <div className="mx-auto flex max-w-7xl items-center justify-between gap-4 px-4 py-3 sm:px-6 lg:px-8">
        <a
          href="#top"
          className="group inline-flex min-h-[36px] items-center gap-2.5 text-[#e6edf7] no-underline"
        >
          <span className="flex h-8 w-8 items-center justify-center rounded-[3px] border border-[#22d3ee]/45 bg-[#080e18] text-xs font-bold text-[#22d3ee] transition-colors group-hover:border-[#22d3ee] group-hover:bg-[#22d3ee]/10">
            PA
          </span>
          <span className="flex flex-col leading-tight">
            <span className="text-sm font-bold tracking-tight text-[#e6edf7]">
              Portfolio Analysis
            </span>
            <span className="tnum text-[10px] tracking-widest text-[#7489a6] uppercase">
              v2.4.0 · MIT · US-STOCKS
            </span>
          </span>
        </a>

        <nav aria-label="Primary" className="hidden items-center gap-1 md:flex">
          {NAV_LINKS.map((link) => (
            <a
              key={link.href}
              href={link.href}
              className="inline-flex min-h-[36px] items-center rounded-[3px] px-3 py-1.5 text-xs font-medium text-[#96a8c1] transition-colors hover:bg-[#0c1422] hover:text-[#22d3ee]"
            >
              {link.label}
            </a>
          ))}
        </nav>

        <div className="hidden items-center gap-2.5 md:flex">
          <a
            href="https://github.com/portfolio-analysis/portfolio-analysis"
            target="_blank"
            rel="noreferrer"
            className="tnum inline-flex min-h-[36px] items-center gap-2 rounded-[3px] border border-[#192638] bg-[#080e18] px-3 py-1.5 text-xs font-medium text-[#e6edf7] transition-colors hover:border-[#2b405d] hover:bg-[#0c1422]"
          >
            <GitHubIcon className="h-3.5 w-3.5 text-[#a78bfa]" />
            <span>Star</span>
            <span className="border-l border-[#192638] pl-2 text-[#96a8c1]">4.8k</span>
          </a>
          <a
            href="#cli"
            className="inline-flex min-h-[36px] items-center gap-1.5 rounded-[3px] bg-[#22d3ee] px-3.5 py-1.5 text-xs font-bold text-[#04070c] transition-colors hover:bg-[#5ce1f6]"
          >
            <Terminal className="h-3.5 w-3.5" aria-hidden="true" />
            <span>Quickstart</span>
          </a>
        </div>

        {/* Mobile menu button */}
        <button
          type="button"
          className="inline-flex min-h-[38px] min-w-[38px] items-center justify-center rounded-[3px] border border-[#192638] bg-[#080e18] text-[#e6edf7] md:hidden"
          aria-expanded={mobileOpen}
          aria-controls="mobile-nav-drawer"
          aria-label={mobileOpen ? 'Close navigation menu' : 'Open navigation menu'}
          onClick={() => setMobileOpen((prev) => !prev)}
        >
          {mobileOpen ? <X className="h-4 w-4" aria-hidden="true" /> : <Menu className="h-4 w-4" aria-hidden="true" />}
        </button>
      </div>

      {/* Mobile menu drawer */}
      {mobileOpen && (
        <nav
          id="mobile-nav-drawer"
          aria-label="Mobile"
          className="border-t border-[#192638] bg-[#060b13] px-4 py-4 md:hidden"
        >
          <ul className="flex flex-col gap-1">
            {NAV_LINKS.map((link) => (
              <li key={link.href}>
                <a
                  href={link.href}
                  onClick={() => setMobileOpen(false)}
                  className="flex min-h-[40px] items-center rounded-[3px] px-3 text-xs font-medium text-[#e6edf7] hover:bg-[#0c1422] hover:text-[#22d3ee]"
                >
                  {link.label}
                </a>
              </li>
            ))}
          </ul>
          <div className="mt-3 flex flex-col gap-2 border-t border-[#192638] pt-3">
            <a
              href="#cli"
              onClick={() => setMobileOpen(false)}
              className="flex min-h-[40px] items-center justify-center gap-2 rounded-[3px] bg-[#22d3ee] px-4 text-xs font-bold text-[#04070c]"
            >
              <Terminal className="h-3.5 w-3.5" aria-hidden="true" />
              <span>Install via CLI</span>
            </a>
            <a
              href="https://github.com/portfolio-analysis/portfolio-analysis"
              target="_blank"
              rel="noreferrer"
              className="flex min-h-[40px] items-center justify-center gap-2 rounded-[3px] border border-[#192638] bg-[#080e18] px-4 text-xs font-medium text-[#e6edf7]"
            >
              <GitHubIcon className="h-3.5 w-3.5 text-[#a78bfa]" />
              <span>GitHub Repository (4.8k)</span>
            </a>
          </div>
        </nav>
      )}
    </header>
  );
}
