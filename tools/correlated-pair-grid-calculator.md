# Stablecoin & LST Pair Grid Calculator: Tight Spreads, Net bps, and Depeg Scenarios

> **Canonical HTML:** https://docs.opengrid.us/tools/correlated-pair-grid-calculator.html  
> **Updated:** 2026-12-22

**Short answer:** [Open the interactive calculator](https://docs.opengrid.us/tools/correlated-pair-grid-calculator.html). It runs entirely in the browser with no dependencies. Enter the current price, lower and upper bounds, grid levels, order size per level, swap fee, price impact and slippage, network plus priority fee, a daily target, expected round trips per day, and LST rise. It builds geometric levels, computes gross and net basis points per round trip after costs, estimates round trips per day needed for the target, and shows depeg or discount downside scenarios with the round trips needed to recover them. All outputs are arithmetic on your inputs, not quotes, backtests, or forecasts.

## Inputs

| Input | Default | Notes |
|---|---|---|
| Pair type | Stablecoin pair | Or LST priced in SOL (changes labels and rise note) |
| Current price | 1.0000 | Quote per base; SOL per LST for LST pairs |
| Lower bound | 0.997 | Below current price |
| Upper bound | 1.003 | Above current price |
| Grid levels | 7 | 3 to 200 |
| Order size per level | 1,000 | Quote per level fill |
| Swap fee per fill (bps) | 1 | 1 bp = 0.01% |
| Price impact + slippage per fill (bps) | 0.5 | From a quote for the order size |
| Network + priority fee per fill | 0.003 | Converted to bps of order size |
| Daily target | 5 | For round trips needed per day |
| Expected round trips per day | 8 | Estimate from historical oscillations |
| LST rise (% per year) | 7 | LST pairs only |

## Presets

USDC/USDT 0.10% range, USDC/USDT ultra-tight 0.05% steps, JitoSOL/SOL, and mSOL/SOL. Preset values are illustrative.

## Formulas

```
Geometric ratio: r = (upper / lower) ^ (1 / (levels - 1)); step = r - 1
Network fee (bps) = network fee per fill / order size x 10,000
Round-trip cost (bps) = 2 x (swap fee + impact and slippage + network fee in bps)
Net bps = step (bps) - round-trip cost (bps)
Net per round trip (quote) = order size x net bps / 10,000
Round trips per day needed = daily target / net per round trip
Base bought at a buy level = order size / level price
Loss at scenario price s = start capital - base held x s
```

## Outputs

- Geometric step, round-trip cost, net per round trip, round trips per day for target, expected net per day, total grid capital.
- Step sensitivity table for fixed steps from 0.05% to 0.50%.
- Grid level table with buy or sell side at start.
- Depeg or discount scenarios: base held, grid value, loss, loss %, round trips to recover.
- LST rise note.
- Copyable JSON and text summary.

## Related

- [Stablecoin and correlated-pair grid trading on Solana](https://docs.opengrid.us/articles/122-stablecoin-lst-correlated-pair-grid-trading-solana-tight-spread-fee-math.html)
- [Crypto grid capital and stop-loss sizing calculator](https://docs.opengrid.us/tools/grid-position-sizing-calculator.html)
- [Grid fee break-even calculator](https://docs.opengrid.us/tools/grid-fee-breakeven-calculator.html)
- [Free Solana paper trading grid bots](https://opengrid.us/solana-grid-bot)

## Frequently Asked Questions

### How does the calculator compute net basis points per round trip?

It takes the geometric step in basis points and subtracts twice the per-fill swap fee, price impact and slippage, and network plus priority fee expressed in basis points of the order size.

### What does round trips per day needed mean?

It is the daily target divided by the net quote amount earned per completed round trip. If net per round trip is zero or negative, no number of round trips reaches the target.

### How are depeg scenarios calculated?

The calculator assumes price fell to the lower bound so the grid holds base bought across its buy levels, then marks that inventory at each lower scenario price and compares the loss with the start capital.

### Why do LST pairs behave differently from stablecoin pairs?

Liquid staking tokens priced in SOL tend to rise slowly as staking rewards accrue, and they can trade at a discount to redemption value when liquidity is thin, unlike a stablecoin peg that oscillates around 1.

### Can I test a tight-spread grid without real funds?

Yes. OpenGrid offers free Solana paper trading grid bots that run against live Solana prices.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
