import { useState, type MouseEvent, type KeyboardEvent } from 'react';
import { Menu, Terminal, X, ArrowUpRight, ArrowDownRight } from 'lucide-react';
import { DiscordIcon, GitHubIcon, TelegramIcon } from './SocialIcons';
import { TICKER_TAPE } from '../data/portfolioData';

const NAV_LINKS = [
  { href: '#terminal', label: 'Terminal' },
  { href: '#modules', label: 'Modules' },
  { href: '#cli', label: 'CLI' },
  { href: '#compare', label: 'Compare' },
  { href: '#faq', label: 'FAQ' },
];

interface NavbarProps {
  onCopyDiscord: () => void;
}

export function Navbar({ onCopyDiscord }: NavbarProps) {
  const [mobileOpen, setMobileOpen] = useState(false);

  const handleDiscordClick = (e: MouseEvent<HTMLAnchorElement>) => {
    e.preventDefault();
    onCopyDiscord();
  };

  const handleDiscordKeyDown = (e: KeyboardEvent<HTMLAnchorElement>) => {
    if (e.key === ' ') {
      e.preventDefault();
      onCopyDiscord();
    }
  };

  return (
    <>
      {/* Top single-row US-market telemetry ticker strip (separate from sticky header so layers never collide) */}
      <div
        className="ticker-rail relative z-30 h-9 w-full overflow-hidden border-b border-[#192638] bg-[#060b13] text-[11px] leading-none"
        aria-label="Sample US market and portfolio telemetry"
      >
        <div className="mx-auto grid h-full max-w-7xl grid-cols-[auto_minmax(0,1fr)] items-center px-4 sm:px-6 lg:px-8">
          {/* Dedicated non-overlapping badge slot */}
          <div className="relative z-10 flex h-full shrink-0 items-center gap-2 whitespace-nowrap border-r border-[#192638] bg-[#060b13] pr-3 text-[#22d3ee]">
            <span className="inline-block h-1.5 w-1.5 shrink-0 rounded-full bg-[#34d399]" aria-hidden="true" />
            <span className="font-semibold tracking-wider uppercase">US-EQ</span>
            <span className="hidden text-[#7489a6] sm:inline">LOCAL ENGINE</span>
          </div>

          {/* Isolated single-row scrolling marquee slot */}
          <div className="ticker-viewport relative flex h-full min-w-0 items-center overflow-hidden">
            <div className="ticker-track tnum gap-6 pl-4">
              {TICKER_TAPE.map((item) => (
                <div
                  key={`primary-${item.symbol}`}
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
                      <ArrowUpRight className="h-3 w-3 shrink-0" aria-hidden="true" />
                    ) : (
                      <ArrowDownRight className="h-3 w-3 shrink-0" aria-hidden="true" />
                    )}
                    {item.delta}
                  </span>
                  <span className="ml-2 text-[#1e2f47]" aria-hidden="true">
                    /
                  </span>
                </div>
              ))}
              {TICKER_TAPE.map((item) => (
                <div
                  key={`dup-${item.symbol}`}
                  aria-hidden="true"
                  className="ticker-dup flex shrink-0 items-center gap-2 whitespace-nowrap"
                >
                  <span className="font-semibold text-[#e6edf7]">{item.symbol}</span>
                  <span className="text-[#96a8c1]">{item.value}</span>
                  <span
                    className={`inline-flex items-center gap-0.5 ${
                      item.positive ? 'text-[#34d399]' : 'text-[#a78bfa]'
                    }`}
                  >
                    {item.positive ? (
                      <ArrowUpRight className="h-3 w-3 shrink-0" aria-hidden="true" />
                    ) : (
                      <ArrowDownRight className="h-3 w-3 shrink-0" aria-hidden="true" />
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
      <header className="sticky top-0 z-40 w-full border-b border-[#192638] bg-[#04070c]/95 backdrop-blur-md">
        <div className="mx-auto flex min-h-[60px] max-w-7xl items-center justify-between gap-2 px-4 py-2.5 sm:gap-4 sm:px-6 lg:px-8">
          <a
            href="#top"
            className="group inline-flex min-h-[36px] min-w-0 shrink-0 items-center gap-2 text-[#e6edf7] no-underline sm:gap-2.5"
          >
            <span className="flex h-8 w-8 shrink-0 items-center justify-center rounded-[3px] border border-[#22d3ee]/45 bg-[#080e18] text-xs font-bold text-[#22d3ee] transition-colors group-hover:border-[#22d3ee] group-hover:bg-[#22d3ee]/10">
              PA
            </span>
            <span className="flex flex-col leading-tight">
              <span className="whitespace-nowrap text-xs font-bold tracking-tight text-[#e6edf7] sm:text-sm">
                Portfolio Analysis
              </span>
              <span className="tnum hidden whitespace-nowrap text-[10px] tracking-widest text-[#7489a6] uppercase sm:block">
                v2.4.0 · MIT · US-STOCKS
              </span>
            </span>
          </a>

          <nav aria-label="Primary" className="hidden items-center gap-0.5 lg:flex lg:gap-1">
            {NAV_LINKS.map((link) => (
              <a
                key={link.href}
                href={link.href}
                className="inline-flex min-h-[36px] items-center rounded-[3px] px-3 py-1.5 text-xs font-medium whitespace-nowrap text-[#96a8c1] transition-colors hover:bg-[#0c1422] hover:text-[#22d3ee]"
              >
                {link.label}
              </a>
            ))}
          </nav>

          {/* Top-right contact & action cluster (visible at all widths without collision) */}
          <div className="flex shrink-0 items-center gap-1.5 sm:gap-2">
            {/* Telegram */}
            <a
              href="https://t.me/yyexe"
              target="_blank"
              rel="noopener noreferrer"
              aria-label="Contact on Telegram (@yyexe)"
              className="inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-[3px] border border-[#192638] bg-[#080e18] transition-colors hover:border-[#2AABEE]/60 hover:bg-[#0c1422]"
            >
              <TelegramIcon className="h-4 w-4" />
            </a>

            {/* Discord (copy handle yyexee) */}
            <a
              href="https://discord.com"
              rel="noopener noreferrer"
              aria-label="Copy Discord handle yyexee"
              onClick={handleDiscordClick}
              onKeyDown={handleDiscordKeyDown}
              className="inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-[3px] border border-[#192638] bg-[#080e18] transition-colors hover:border-[#5865F2]/60 hover:bg-[#0c1422]"
            >
              <DiscordIcon className="h-4 w-4" />
            </a>

            {/* GitHub */}
            <a
              href="https://github.com/portfolio-analysis/portfolio-analysis"
              target="_blank"
              rel="noopener noreferrer"
              aria-label="Portfolio Analysis GitHub repository"
              className="tnum inline-flex h-9 shrink-0 items-center justify-center gap-2 rounded-[3px] border border-[#192638] bg-[#080e18] px-2.5 text-xs font-medium text-[#e6edf7] transition-colors hover:border-[#2b405d] hover:bg-[#0c1422] sm:px-3"
            >
              <GitHubIcon className="h-4 w-4 text-[#a78bfa]" />
              <span className="hidden md:inline">Star</span>
              <span className="hidden border-l border-[#192638] pl-2 text-[#96a8c1] md:inline">
                4.8k
              </span>
            </a>

            {/* Quickstart CTA */}
            <a
              href="#cli"
              className="hidden h-9 shrink-0 items-center gap-1.5 rounded-[3px] bg-[#22d3ee] px-3.5 text-xs font-bold whitespace-nowrap text-[#04070c] transition-colors hover:bg-[#5ce1f6] sm:inline-flex"
            >
              <Terminal className="h-3.5 w-3.5" aria-hidden="true" />
              <span>Quickstart</span>
            </a>

            {/* Mobile / tablet menu button */}
            <button
              type="button"
              className="inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-[3px] border border-[#192638] bg-[#080e18] text-[#e6edf7] lg:hidden"
              aria-expanded={mobileOpen}
              aria-controls="mobile-nav-drawer"
              aria-label={mobileOpen ? 'Close navigation menu' : 'Open navigation menu'}
              onClick={() => setMobileOpen((prev) => !prev)}
            >
              {mobileOpen ? (
                <X className="h-4 w-4" aria-hidden="true" />
              ) : (
                <Menu className="h-4 w-4" aria-hidden="true" />
              )}
            </button>
          </div>
        </div>

        {/* Mobile / tablet menu drawer */}
        {mobileOpen && (
          <nav
            id="mobile-nav-drawer"
            aria-label="Mobile"
            className="border-t border-[#192638] bg-[#060b13] px-4 py-4 lg:hidden"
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
            </div>
          </nav>
        )}
      </header>
    </>
  );
}
