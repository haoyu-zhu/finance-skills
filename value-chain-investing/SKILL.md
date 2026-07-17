---
name: value-chain-investing
description: >-
  Industry value-chain analysis FOR INVESTING. Given a single industry sub-chain
  (e.g. "AI optical interconnect", "EV battery", "GLP-1 drugs", "solar modules"),
  map the chain, score every node, locate where profit is durably captured, then
  produce a ranked shortlist of investable companies with a buy discipline and
  risk gate. Self-contained: pulls operating data (revenue, margins, share,
  growth) by live web search — does NOT require pre-existing financial-report
  data. Triggers on: "产业链分析", "产业链投资", "这条链谁最赚钱", "价值捕获在哪",
  "帮我分析XX产业链找投资标的", "value chain analysis for investing",
  "where is the profit in the X supply chain", "which companies in the X chain to
  buy". This is the TOP of the research funnel: it outputs tickers; deep
  single-company work is handed off (optionally) to financial-report-analysis /
  company-valuation-mature. Does NOT do: single-company deep financials, product
  BOM teardown / sourcing strategy (that is supply-chain-analysis, a different
  skill), real-time quotes, or portfolio construction.
---

# Value-Chain Investing

Turn an industry sub-chain into an investment shortlist by answering one hard
question: **on this chain, whose pocket does the money end up in, why them, and
how long can that last?**

## Mental model (internalize before running)

A booming industry does NOT mean you make money. Profit is never spread evenly
across a chain — it concentrates in a few nodes: the ones that are a **chokepoint
others can't bypass**, or that have **pricing power to pass costs through**.
Liquid-crystal panels, solar modules, shared bikes all grew explosively while the
companies inside lost money collectively.

So the whole job is to draw two maps of the chain:
- a **profit map** — where the money is, and
- a **power map** — who calls the shots.

The node that scores high on BOTH is where durable value is captured. You buy the
best company *in that node* — not the company with the biggest revenue.

> **Revenue size ≠ value capture.** The assembler can have 10× the revenue of the
> chip designer and still capture less of every end-customer dollar.

## When to use / when NOT to use

USE when the user wants to find investable companies by reasoning across a chain,
or asks "who really makes the money in industry X."

Do NOT use for: a single company's deep financials (use financial-report-analysis),
a product BOM teardown / sourcing strategy for a product manager (use
supply-chain-analysis — different skill, do not couple), valuation of one named
stock (use company-valuation-mature), or live quotes.

## Input contract

Input = ONE industry **sub-chain**, narrow enough to analyze in one pass
(e.g. "AI optical interconnect", not "AI industry").

- If the input is too broad ("the AI industry", "semiconductors"), do NOT try to
  boil the ocean. First list the L1 sub-chains as a menu and ask the user to pick
  ONE, then proceed.
- Default market scope = all of A-share + HK + US (chains are cross-market). Narrow
  only if the user says so.

## Output language (READ FIRST)

Write ALL deliverables — the `<chain>_report.md` memo, every `「method note」`, the
`thesis` / `buy_discipline` / `evidence` text you put into the JSON, and the
rendered HTML — in **简体中文**. This is the house default; do NOT mirror the
English of this SKILL file. Keep company names, tickers, and proper nouns
(LightCounting, CPO, ROIC …) in their original form.

**But research in English first.** For fresh / as-of data (market size, share,
margins, the latest value-migration story) search **English sources first** —
filings, industry trackers (LightCounting / Cignal AI / IDC / IDTechEx),
sell-side, earnings transcripts — they are more timely and authoritative for
global chains. Aim for English sources ≥ 50% of the evidence, then translate the
findings into the Chinese report. Language of the *report* = Chinese; language of
the *sourcing* = English-first.

## Pipeline — run S1 → S6 in order

Output is **dual-layer**: the decision content, plus a short `「method note」`
after each step explaining *which of the four questions this answers / why this
call / the common trap*. The user is learning the method by watching it run.

### S1 — Map the chain
Define the boundary (where the chain starts and ends, in one sentence). Decompose
into nodes: upstream → midstream → downstream → end customer. For each node: what
it does, key inputs, key outputs, who it sells to. Annotate each edge with rough
**$ flow** — what fraction of the end-customer dollar lands in this node. That
annotation is the seed of the profit map.

### S2 — Four-question scorecard (the core hard skill)
Score EVERY node 1–5 on each of the four questions. Use the anchors and the
**short-board veto** in `reference/scorecard_rubric.md`. Every score must carry
**evidence + source + confidence** (see Data discipline below). Q3 (profit pool)
must record **two values — current and mid-cycle** — to avoid being fooled by a
cyclical peak.

### S3 — Locate value-capture nodes (3 lenses, archetype-aware)
Apply three lenses as cross-validation of the scorecard:
- **Chokepoint** — which node can't be bypassed (single source, IP, capex wall)?
- **Smile curve** — are profits piled at the ends (design / brand) vs the middle?
- **Pricing power** — which node raised price in the last 2–3 yrs without losing
  volume / passes cost through?

**Lenses are archetype-dependent** — pick them per `reference/archetype_lenses.md`.
The chokepoint lens is useless for a consumer-brand chain; a cyclical-commodity
chain needs the extra **through-cycle profit-pool** lens. Lock the 1–2 nodes where
the top scorecard total + ≥2 lenses + the S1 $-map all agree (triangulate).

### S4 — Dynamics & foresight (DO THIS BEFORE S5)
Value migrates along the chain (training→inference, hardware→software, pluggable→
CPO). Ask: where is value moving over the next 12–36 months? What does consensus
already price in? Where is the variant view? Re-rank the locked nodes by how well
each **survives the coming transition**, not by trailing data.

> Iron law (proven on optical modules): the trailing winner is often the forward
> loser. Run S4 before picking companies, or you will buy yesterday's leader.

### S5 — Company selection within the locked nodes
Horizontal comparison inside each value-capture node: market share, technology
generation gap, customer concentration, capacity, financial quality (gross-margin
trend, ROIC, FCF). Default: pull these by **live web search** (see Data
discipline). Output a ranked shortlist with role tags (core / offense / satellite).

Flag the **investable universe** explicitly: the strongest player may be private
(e.g. Dreame in robot vacuums) — list it as IPO-watch, not a buy. A company can win
the node and still be unbuyable.

> Iron law: in a value-migration era, **buy the company that owns the underlying
> IP, not the current product form.** (A "DSP company" that is really an
> interconnect-IP owner builds the next architecture instead of being killed by it.)

### S6 — Valuation & risk gate
A great node bought expensive still loses. For each shortlisted name: rough
valuation vs its own history / peers, plus risk flags — cyclicality, customer
concentration (a chokehold cuts both ways), geopolitics, technology disruption.
Give a buy discipline and a kill-switch per name.

> Iron law: ask of every fat margin — **"is this margin from a moat, or from a
> shortage?"** Shortage-driven margins revert when capacity arrives; treat them as
> cyclical and demand a valuation cushion.

(Optional deep-dive handoff: a shortlisted ticker → financial-report-grabber →
financial-report-analysis → company-valuation-mature. Never a prerequisite.)

## Data & evidence discipline

This skill runs on **live web search by default** — the user usually has NOT
pre-analyzed any financials. Therefore:
- Every quantitative claim (size, growth, share, margin) carries
  `evidence` + `source` + `confidence` (high / med / low).
- Source tier: filings / sell-side research / industry trackers = high; news wire
  = med; blogs / self-media = low. Prefer high. Confirm low-confidence figures
  from a second source or label them "estimate" — never fake precision.
- For margins, pull a **multi-period trend**, not a single point (mid-cycle needs
  it). Record the period/as-of date.
- US names only: LLMQuant `sec_filing_*` / `equity_historical_prices` may be used
  for quick verification — an enhancement, not the default path.
- Full search playbook: `reference/search_strategy.md`.

## Output artifacts (write all three to `output/`)

1. `<chain>_report.md` — the full dual-layer narrative (decision + method notes),
   like a research memo.
2. `<chain>_scorecard.json` — the structured scores + companies (schema below).
   This is the machine-readable spine and the input to the renderer.
3. `<chain>_report.html` — run `python scripts/render.py <scorecard.json>` to
   render the JSON into the dark investor-panel dashboard.

### scorecard.json schema
```json
{
  "chain": "string", "scope_note": "string",
  "archetype": "tech-hardware|consumer-brand|pharma-biotech|cyclical-commodity|platform-software|services-distribution",
  "lenses_used": ["chokepoint","smile-curve","pricing-power","through-cycle"],
  "as_of": "YYYY-MM",
  "nodes": [{
    "name": "string", "position": "upstream|midstream|downstream|end",
    "dollar_share_note": "string",
    "scores": {
      "q1_size":      {"score": 1, "evidence":"", "source":"", "confidence":"high|med|low"},
      "q2_structure": {"score": 1, "evidence":"", "source":"", "confidence":"high|med|low"},
      "q3_profit":    {"score": 1, "current":"", "midcycle":"", "evidence":"", "source":"", "confidence":"high|med|low"},
      "q4_power":     {"score": 1, "moat_type":["tech-generation"], "erosion":"", "evidence":"", "source":"", "confidence":"high|med|low"}
    },
    "veto": false, "value_capture": false,
    "method_note": "optional teaching note shown in HTML"
  }],
  "value_capture_nodes": ["string"],
  "companies": [{
    "name":"", "ticker":"", "market":"US|A|HK", "node":"",
    "role":"core|offense|satellite", "metrics":{"share":"","margin":"","growth":""},
    "thesis":"", "buy_discipline":"", "risks":[""]
  }],
  "chain_risk": "single common risk the whole chain rides on",
  "sources": [{"label":"", "url":""}]
}
```
Code only renders. ALL research, scoring, and judgment are done by the calling
LLM following this file. (Mirrors the financial-report-* skills: code is dumb,
the model fills the schema.)

## The four iron laws (carry these through every run)
1. Revenue size ≠ value capture (profit map ≠ revenue map).
2. Run S4 (foresight) before S5 (picking companies): trailing winner ≠ forward winner.
3. In migration, buy the IP owner, not the product form.
4. Ask of every fat margin: moat or shortage? Shortage reverts.

## Reference files
- `reference/scorecard_rubric.md` — 1–5 anchors per question, Q3 dual-value, Q4
  moat spectrum, short-board veto, aggregation weighting.
- `reference/archetype_lenses.md` — industry archetype → where value sits → which
  lenses / which question dominates.
- `reference/search_strategy.md` — evidence tiers, confidence, what to search per
  question.
