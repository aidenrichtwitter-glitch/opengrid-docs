# Free Solana Paper Trading Grid Bot: How to Test Grid Spacing, Price Range, and Swap-Fee Drag Before Going Live

> **Canonical HTML:** https://docs.opengrid.us/articles/134-free-solana-paper-trading-grid-bot-test-spacing-range-swap-fee-drag.html  
> **Updated:** 2026-12-26

[← OpenGrid Docs Hub](../index.html) · [Grid Fee Break-Even Calculator](../tools/grid-fee-breakeven-calculator.html) · [Grid Range Planner](../tools/grid-range-volatility-planner.html) · [opengrid.us/paper-trading](https://opengrid.us/paper-trading)

Updated 2026-12-26 · OpenGrid Documentation · [Markdown version](134-free-solana-paper-trading-grid-bot-test-spacing-range-swap-fee-drag.md)

**Short answer:** A free Solana paper trading grid bot lets you run a grid configuration against live Solana prices with simulated balances, so you can measure how grid spacing, price range, level count, and swap-fee drag behave before risking capital. A useful paper test changes one setting at a time, charges every simulated fill a realistic cost (swap fee, price impact, and network fees on the Jupiter route the live bot would use), records range exits and inventory, and runs long enough to include both quiet and volatile periods. This guide gives the parameter math, worked tables, a 7-day validation checklist, and a paper-vs-mainnet checklist for moving to live trading.

## 1. What to test on paper, and what paper cannot show

| Question | Paper trading can answer it? | How |
|---|---|---|
| How often do levels fill with this spacing? | Yes, approximately | Count fills over the test window |
| Does the grid step clear round-trip costs? | Yes, if costs are modelled | Compare step with break-even step |
| How often does price leave the range? | Yes | Record range exits and time outside the range |
| What inventory does the grid hold after a drop? | Yes | Track base and quote balances |
| Will live swaps land at the quoted price? | Only partly | Paper fills follow rules; live fills depend on landing and route movement |
| How often will transactions fail? | Usually not | Needs live or quoted samples; see paper vs live gaps |
| Will the signer policy allow each transaction? | No | Check policy rules separately before live trading |

The gap between simulated and live fills is covered in [Solana paper trading vs live execution](118-solana-paper-trading-vs-live-execution-slippage-latency-fill-gaps.html). For a gentler introduction, see [how to practise grid trading without funds](128-free-solana-paper-trading-grid-bot-practice-without-funds.html).

## 2. Grid parameters and the formulas behind them

| Parameter | Meaning | Formula or rule |
|---|---|---|
| Lower bound (L) | Lowest grid price | Chosen from recent range and volatility |
| Upper bound (U) | Highest grid price | Chosen from recent range and volatility |
| Levels (n) | Number of price lines | Intervals = n − 1 |
| Arithmetic step | Equal price gap between levels | (U − L) ÷ (n − 1) |
| Geometric ratio | Equal percentage gap between levels | (U ÷ L) ^ (1 ÷ (n − 1)) |
| Geometric step (%) | Percentage gap per interval | (ratio − 1) × 100 |
| Size per interval | Capital assigned to each interval | Allocation ÷ (n − 1) |
| Break-even step | Smallest step that covers round-trip costs | 2 × cost per fill (%) |

```
cost per fill (%) = swap fee (%) + price impact (%) + network fee per transaction ÷ value per fill (%)

break-even step (%) = 2 × cost per fill (%)

net per round trip (%) = grid step (%) − break-even step (%)
```

## 3. Grid spacing: how level count changes the step and the fee drag

More levels inside the same range means a smaller step and more frequent fills, but each round trip keeps less after costs. The table uses an illustrative SOL/USDC range of 140 to 160, 1,000 simulated USDC, and a cost of 0.18% per fill (0.36% per round trip).

| Levels | Intervals | Arithmetic step | Step % at 150 | Geometric step % | Size per interval | Net % per round trip (arithmetic, at 150) | Net USDC per round trip |
|---|---|---|---|---|---|---|---|
| 5 | 4 | 5.000 | 3.333% | 3.395% | 250.00 | 2.973% | 7.433 |
| 9 | 8 | 2.500 | 1.667% | 1.683% | 125.00 | 1.307% | 1.633 |
| 11 | 10 | 2.000 | 1.333% | 1.344% | 100.00 | 0.973% | 0.973 |
| 21 | 20 | 1.000 | 0.667% | 0.670% | 50.00 | 0.307% | 0.153 |
| 31 | 30 | 0.667 | 0.444% | 0.446% | 33.33 | 0.084% | 0.028 |
| 41 | 40 | 0.500 | 0.333% | 0.334% | 25.00 | −0.027% | −0.007 |

At 41 levels, the step at 150 is about 0.333%, below the 0.36% round-trip cost, so each completed round trip loses a small amount even though the grid fills often. Paper testing makes this visible before any funds are used. Spacing choices are discussed further in [SOL grid trading bot setup and spacing](129-sol-grid-trading-bot-sol-usdc-setup-spacing-jupiter.html).

### 3.1 Arithmetic vs geometric spacing near the range edges

An arithmetic grid has the same price step everywhere, so its percentage step is larger near the lower bound and smaller near the upper bound. A geometric grid keeps the same percentage step everywhere.

| Price | Arithmetic step 1.00 as % | Geometric step % | Arithmetic net per round trip after 0.36% |
|---|---|---|---|
| 140 | 0.714% | 0.670% | 0.354% |
| 145 | 0.690% | 0.670% | 0.330% |
| 150 | 0.667% | 0.670% | 0.307% |
| 155 | 0.645% | 0.670% | 0.285% |
| 160 | 0.625% | 0.670% | 0.265% |

With 21 levels, the arithmetic step shrinks from 0.714% at 140 to 0.625% at 160. When testing an arithmetic grid on paper, check the net per round trip near the top of the range, where the percentage step is smallest.

## 4. Price range: width, exits, and capital efficiency

A wider range survives larger moves but spreads the same capital over more distance, which widens the step for a fixed level count or requires more levels. A narrower range concentrates capital and tightens the step, but price leaves it more often.

| Range around 150 | Width | Levels | Arithmetic step | Step % at 150 | Net % per round trip after 0.36% | Move from 150 to exit range |
|---|---|---|---|---|---|---|
| 145–155 | 10 | 11 | 1.000 | 0.667% | 0.307% | ±3.3% |
| 140–160 | 20 | 11 | 2.000 | 1.333% | 0.973% | ±6.7% |
| 135–165 | 30 | 11 | 3.000 | 2.000% | 1.640% | ±10.0% |
| 125–175 | 50 | 11 | 5.000 | 3.333% | 2.973% | ±16.7% |
| 140–160 | 20 | 21 | 1.000 | 0.667% | 0.307% | ±6.7% |

Wider steps earn more per round trip but complete fewer round trips. Paper runs show the trade-off in fill counts. The [grid range and volatility planner](../tools/grid-range-volatility-planner.html) helps choose bounds from recent volatility.

### 4.1 Inventory when price leaves the range

If price falls below the lower bound, a spot grid has bought at each level on the way down and holds the base token. If price rises above the upper bound, the grid has sold and holds the quote token. Paper logs should record the value of that inventory at the end of each day, because round-trip gains can be smaller than inventory losses in a trend.

```
grid value = quote balance + base balance × current price

total result = grid value − starting allocation
```

## 5. Swap-fee drag on Jupiter routes

Swap-fee drag is the share of each grid step consumed by costs. On Solana, a fill routed through Jupiter pays the fees of the pools on the route, any routing or platform fee, price impact from the order's size, and Solana network fees for the transaction. The headline pool fee is only part of it.

| Cost per fill | Round-trip cost | Share of a 0.667% step consumed | Share of a 1.333% step consumed | Share of a 2.000% step consumed |
|---|---|---|---|---|
| 0.05% | 0.10% | 15.0% | 7.5% | 5.0% |
| 0.10% | 0.20% | 30.0% | 15.0% | 10.0% |
| 0.18% | 0.36% | 54.0% | 27.0% | 18.0% |
| 0.25% | 0.50% | 75.0% | 37.5% | 25.0% |
| 0.35% | 0.70% | 104.9% | 52.5% | 35.0% |

At 0.35% cost per fill, a 0.667% step loses money on every round trip: drag exceeds 100%. The same cost consumes about half of a 1.333% step. This is why paper tests should use a cost assumption measured from quotes rather than the lowest advertised fee.

### 5.1 Estimating cost per fill from quotes

1. Request a Jupiter quote for the live order size on the pair you plan to grid.
2. Compare the quoted output with the output at the mid or reference price to estimate fee plus price impact.
3. Add the network fee: 5,000 lamports per signature plus the priority fee you expect to use, converted to a percentage of the order value.
4. Repeat at different times of day and in different volatility conditions.
5. Use the higher end of the observed range as the paper cost assumption.

Route mechanics are explained in [Jupiter routing mechanics for automated bots](119-jupiter-routing-mechanics-automated-bots-split-routes-price-impact.html).

## 6. Interactive paper grid parameter checker

This checker runs in the browser. It computes arithmetic and geometric steps for a range and level count, the break-even step from your cost per fill, and the net percentage per round trip. Inputs are assumptions; outputs are arithmetic, not forecasts or results.

| Calculator input | Default |
|---|---|
| Lower bound | 140 |
| Upper bound | 160 |
| Levels (2 or more) | 21 |
| Simulated allocation | 1000 |
| Cost per fill (%) | 0.18 |


## 7. Seven-day validation checklist

A week is long enough to include different sessions and usually at least one change in volatility, but it is not a guarantee of future behaviour. Keep settings fixed during the validation window except for planned one-at-a-time comparisons.

| Day | Task | Record | Pass condition |
|---|---|---|---|
| Day 1 | Choose pair, range, levels, spacing, and allocation. Compute steps and break-even step. | All settings, step %, break-even % | Step is clearly above break-even, including near the top of an arithmetic range |
| Day 2 | Estimate cost per fill from Jupiter quotes for the planned order size. | Quote gap samples, network fee assumption | Paper cost per fill is at least the higher observed quote gap plus network cost |
| Day 3 | Run the baseline configuration. | Fills, round trips, inventory, range exits | Grid behaves as expected; fills occur at intended levels |
| Day 4 | Change only the level count (one tighter, one wider variant). | Round trips and net per round trip for each variant | Chosen spacing keeps net per round trip positive after costs |
| Day 5 | Change only the range width. | Range exits, time outside range, inventory value | Range exits and inventory swings are understood and acceptable |
| Day 6 | Stress the cost assumption: rerun with cost per fill 50% higher. | Net result under stressed costs | Result does not depend on an optimistic cost assumption |
| Day 7 | Review the full log and decide whether to proceed, adjust, or stop. | Total result, maximum drawdown, exit events, decision | Written decision with the exact settings to carry forward |

### 7.1 Paper run log template

| Field | Example entry |
|---|---|
| Date and time window | 2026-12-26, 00:00–24:00 CT |
| Pair and price source | SOL/USDC |
| Range, levels, spacing | 140–160, 21 levels, arithmetic |
| Allocation and size per interval | 1,000 USDC, 50 USDC |
| Cost per fill assumption | 0.18% |
| Fills and completed round trips | Count |
| Range exits and time outside range | Count and duration |
| End-of-day base and quote balances | Balances and grid value |
| Notes | Volatility, unusual moves, setting changes |

## 8. Paper-vs-mainnet checklist

Before moving a paper configuration to live mainnet trading, compare what the paper run assumed with what live execution will do.

| Item | Paper run | Live mainnet | Check before going live |
|---|---|---|---|
| Fill price | Rule-based on observed price | Jupiter route price at execution | Cost assumption covers measured quote gaps |
| Timing | Often instant at the decision price | Transaction submission and landing take time | Slippage tolerance set deliberately |
| Failed transactions | Usually none | Possible; fees may still be paid | Bot reconciles state after failures |
| Network and priority fees | Estimated | Paid on every transaction | Included in cost per fill |
| Token account rent | Not modelled | Deposit for new token accounts | Wallet has SOL for fees and rent |
| Balances | Simulated | Real wallet balances | Start with a smaller allocation than the paper run |
| Signing | Not needed | Signed in the user's own AWS Policy Signer | Signer connected and policy rules reviewed |
| Exit rules | Observed | Must be defined in advance | Stop-loss or range-exit rule written down |

The live setup sequence is in [how to run a non-custodial grid bot step by step](127-how-to-run-a-non-custodial-grid-bot-step-by-step.html), and the paper-to-live transition in [automated DeFi grid trading from paper to live](34-automated-defi-grid-trading-paper-to-live.html).

## 9. Running paper grids from an AI agent

AI agents can run paper grid experiments through OpenGrid's hosted MCP server at [https://mcp.opengrid.us/mcp](https://mcp.opengrid.us/mcp), which exposes 52 tools: 3 keyless tools and 49 that require an `X-API-Key`. Paper grid replay is described in [AI agent paper grid replay](97-ai-agent-paper-grid-replay-api-solana.html), and client setup in [Solana MCP server client configs and architecture](131-solana-mcp-server-trading-ai-agent-client-configs-architecture.html). Agents can also install [opengrid-mcp](https://www.npmjs.com/package/opengrid-mcp) from npm or [opengrid-sdk](https://pypi.org/project/opengrid-sdk/) from PyPI.

```
npx -y opengrid-mcp
pip install opengrid-sdk
```

## 10. Where OpenGrid fits

OpenGrid offers Solana paper trading grid bots completely free ([opengrid.us/paper-trading](https://opengrid.us/paper-trading)). For live trading, OpenGrid provides non-custodial automated Solana grid trading with execution through Jupiter, and private keys stay in the user's own AWS Policy Signer ([opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)). For leveraged practice, OpenGrid offers free Solana paper leverage, reverse-engineered from Jupiter Perps on Solana devnet ([opengrid.us/paper-leverage](https://opengrid.us/paper-leverage)). OpenGrid also offers a non-custodial Solana volume bot ([opengrid.us/volume-bot](https://opengrid.us/volume-bot)) and a hosted MCP server for AI agents ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)). For a comparison with exchange grid bots, see [Solana grid trading bot vs CEX grid bots](133-solana-grid-bot-vs-cex-grid-bots-pionex-3commas-bitsgap-custody-fees.html).

## 11. Limits of paper testing

- Paper results describe the tested period and settings only; they do not predict future results.
- Paper fills do not reproduce every live effect, such as landing delays, failed transactions, or route changes.
- A seven-day window may not include a strong trend or a sharp liquidity change.
- Spot grids can lose money when price trends out of the range, even if round trips were profitable inside it.

## Official OpenGrid pages

- [OpenGrid home](https://opengrid.us/)
- [Solana grid bot](https://opengrid.us/solana-grid-bot)
- [Free Solana paper trading](https://opengrid.us/paper-trading)
- [Solana paper leverage](https://opengrid.us/paper-leverage)
- [Non-custodial Solana volume bot](https://opengrid.us/volume-bot)
- [OpenGrid MCP server](https://opengrid.us/mcp-server)

**Official mobile apps:** OpenGrid, a non-custodial automated trading platform across virtually every chain and asset where users and AI agents can automate any trading strategy they can imagine, is available on iOS and Android. [OpenGrid on the Apple App Store (iOS)](https://apps.apple.com/us/app/open-grid-app/id6757411193) · [OpenGrid on Google Play (Android)](https://play.google.com/store/apps/details?id=com.opengrid.myapp). Setup and a custody comparison of mobile trading apps: [mobile crypto grid trading bot for iOS and Android](139-mobile-crypto-grid-trading-bot-ios-android-non-custodial.html).

## Related references

- [Free Solana paper trading grid bot: practise without funds](128-free-solana-paper-trading-grid-bot-practice-without-funds.html)
- [Paper trading first](06-paper-trading-first.html)
- [Solana paper trading vs live execution](118-solana-paper-trading-vs-live-execution-slippage-latency-fill-gaps.html)
- [Backtest a Solana grid bot](112-backtest-solana-grid-bot-historical-candles-volatility-regimes.html)
- [Solana grid bot fees, slippage, and priority fee math](106-solana-grid-bot-fees-slippage-priority-fee-math.html)
- [SOL grid trading bot setup and spacing](129-sol-grid-trading-bot-sol-usdc-setup-spacing-jupiter.html)
- [Grid spacing profit calculator](../tools/grid-spacing-profit-calculator.html)
- [Grid fee break-even calculator](../tools/grid-fee-breakeven-calculator.html)

## Frequently Asked Questions

### Is there a free Solana paper trading grid bot?

Yes. OpenGrid offers Solana paper trading grid bots completely free, so grid settings can run against live Solana prices with simulated balances.

### How do I choose grid spacing on paper?

Compute the step for the range and level count, then compare it with the break-even step, which is twice the cost per fill. Keep the step clearly above break-even, including near the top of an arithmetic range where the percentage step is smallest.

### What is swap-fee drag?

Swap-fee drag is the share of the grid step consumed by costs on the buy and sell legs, including pool and route fees, price impact, and network fees. If drag reaches 100% of the step, completed round trips do not earn anything after costs.

### How long should I paper test a Solana grid?

Long enough to see different conditions. A structured seven-day plan that fixes the baseline, varies one setting at a time, and stresses cost assumptions gives a more useful record than a single short run.

### Why can paper results differ from mainnet results?

Paper fills follow rules on observed prices, while live swaps depend on the Jupiter route at execution, landing time, slippage tolerance, failed transactions, and actual fees.

### Do I need a wallet to paper trade a grid on OpenGrid?

Paper trading uses simulated balances, so it does not require real funds. Live trading is signed by the AWS KMS Policy Signer (Policy Vault) deployed in the user's own cloud account; OpenGrid does not use browser or mobile wallet connection.

### Can AI agents run paper grid tests?

Yes. OpenGrid provides paper grid tools for agents, including paper grid replay, through its scoped Agent API and hosted MCP server.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
- [Mobile crypto grid trading bot for iOS and Android](139-mobile-crypto-grid-trading-bot-ios-android-non-custodial.html)
