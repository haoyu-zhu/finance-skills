# Search & Evidence Strategy

This skill is self-contained and **web-search driven by default** — assume the user
has NOT pre-analyzed any financials. The investment call is only as good as the
data behind it, so evidence discipline is mandatory.

## Evidence record (attach to every quantitative claim)
- `evidence` — the figure/fact, with its period ("FY2025", "Q2 FY26", "H1 2025").
- `source` — where it came from.
- `confidence` — high / med / low.

## Source tiers
| Tier | Sources | Confidence |
|---|---|---|
| A | Company filings (10-K/Q, annual reports, prospectuses), sell-side research, established industry trackers (LightCounting, Cignal AI, IDC, McKinsey, IDTechEx) | high |
| B | Reputable news wire, earnings-call transcripts, trade press | med |
| C | Blogs, self-media (知乎/雪球/substack), forums | low |

Rules:
- Prefer Tier A. Use C only to find leads, then confirm from A/B.
- A low-confidence figure must be confirmed by a second source OR labeled
  "estimate". **Never fake precision.**
- **Search English sources first** for fresh / as-of data — filings and the
  trackers below are more timely and authoritative for global chains. Aim for
  English sources ≥ 50% of the evidence; add Chinese sources for A/HK-specific
  names. Then write the report in Chinese (see SKILL.md "Output language").

## What to search, per question
- **Q1 size/growth:** "<chain> market size 2025 forecast CAGR", a named tracker if
  one exists. Get a TAM and a forward CAGR.
- **Q2 structure:** "<node> market share 2025", "<node> top suppliers". Get CR3/CR5
  and whether share is moving.
- **Q3 profit pool:** "<representative company> gross margin operating margin
  2024 2025", pull **multiple periods** for the trend. Identify a peak vs mid-cycle.
- **Q4 power/moat:** "<node> bottleneck / shortage / supply", "<node> moat / barrier
  to entry", "<node> domestic substitution / next-gen technology" (for erosion).

## Margins: trend not point
Always pull a multi-period series so Q3's current-vs-mid-cycle split is grounded.
A single quarter's margin is a snapshot; the cycle is the story.

## Optional US enhancement
For US tickers, LLMQuant tools can verify quickly:
- `sec_filing_browse` / `sec_filing_read` — real filing figures.
- `equity_historical_prices` — price context for S6 valuation.
- `sec_13f_*` — who already owns it (crowding check).
These are enhancements for confirmation, not the default research path.

## Freshness
Record an `as_of` month for the whole analysis. Chains like AI hardware move fast;
a 6-month-old share figure may already be wrong. English trackers / filings usually
publish the freshest numbers — prefer them for anything time-sensitive.
