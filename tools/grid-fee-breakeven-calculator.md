# Solana Grid Fee Break-Even Calculator: Spacing, Fee Drag, and Buy-and-Hold

> **Canonical HTML:** https://docs.opengrid.us/tools/grid-fee-breakeven-calculator.html  
> **Updated:** 2026-12-22

**Short answer:** [Open the interactive calculator](https://docs.opengrid.us/tools/grid-fee-breakeven-calculator.html). It runs entirely in the browser with no dependencies. Enter a grid range, level count, start price, capital, swap fee, slippage, Solana base and priority fees, and a low / high / end price path. It returns arithmetic and geometric grid levels, the break-even step, net profit and fee drag per round trip, a grid vs buy-and-hold comparison, and the number of repeat oscillations needed for the grid to catch up with hold. All outputs are deterministic math on your inputs, not a backtest or forecast.

## Inputs

| Input | Default | Notes |
|---|---|---|
| Lower / upper price | 120 / 180 | Grid range |
| Grid levels | 21 | 2 to 200 price lines |
| Start price | 150 | Must be inside the range |
| Total capital | 1,000 | Split equally across intervals |
| Swap fee per side (%) | 0.10 | Example value; use your route's fee |
| Slippage / price impact per side (%) | 0.05 | Realized slippage, not just tolerance |
| Priority fee per tx (SOL) | 0.0001 | Compute unit price × compute units |
| Base fee per tx (SOL) | 0.000005 | 5,000 lamports per signature |
| SOL price (USD) | 150 | Converts network fees |
| Path low / high / end | 126 / 174 / 150 | Replay path: start → low → high → end |

## Presets

SOL/USDC wide range, dense grid (fees exceed step), small fills ($10 each), thin token with high slippage, and congested priority fees.

## Formulas

```
Geometric ratio: r = (upper / lower) ^ (1 / (levels - 1))
Arithmetic step: d = (upper - lower) / (levels - 1)
Network cost per tx = (base fee + priority fee) * SOL price
Break-even step (%) = 2 * swap fee (%) + 2 * slippage (%) + 2 * network cost per tx / value per interval * 100
Net per round trip = value per interval * (step % - break-even step %) / 100
Fee drag (%) = break-even step / step * 100
```

## Outputs

- Break-even step, geometric step, arithmetic step range, value per interval, network cost per transaction.
- Arithmetic vs geometric table: smallest and largest step, comparison with break-even, net per round trip, fee drag.
- Grid vs buy-and-hold table: completed round trips, grid value, hold value, difference, oscillations needed.
- Level table with prices, step percentages, and buy/sell side at the start price.
- Copyable JSON and text summary.

## Related

- [Solana grid bot fees, slippage, and priority fee math](https://docs.opengrid.us/articles/106-solana-grid-bot-fees-slippage-priority-fee-math.html)
- [Grid and perps formula cheat sheet](https://docs.opengrid.us/tools/grid-and-perps-formula-cheat-sheet.html)
- [Grid spacing and profit simulator](https://docs.opengrid.us/tools/grid-spacing-profit-calculator.html)
- [Free Solana paper trading grid bots](https://opengrid.us/solana-grid-bot)

## Frequently Asked Questions

### How does the calculator compute the break-even grid step?

It adds twice the swap fee, twice the slippage or price impact, and twice the base plus priority fee per transaction divided by the value per interval, all as percentages. A grid step wider than this clears costs on a completed round trip.

### What is fee drag in a grid bot?

Fee drag is the share of a round trip's gross step profit consumed by costs. It equals the break-even step divided by the grid step. At 100% costs consume the whole step, and above 100% the round trip loses money.

### How is the grid compared with buy-and-hold?

The calculator replays a path from the start price to the path low, then the path high, then the end price, and values the grid at the end price. Buy-and-hold keeps the grid's starting inventory, quote for buy levels and base for sell levels, to the same end price.

### What does oscillations to beat hold mean?

If the grid ends behind hold, each extra low to high swing adds round trips without changing the end price. The figure is how many repeats of that swing would be needed for round-trip profit to close the gap, assuming the same swing repeats.

### Can I test a grid configuration without real funds?

Yes. OpenGrid offers free Solana paper trading grid bots that run against live Solana prices, so you can test a range and level count before live signing.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
