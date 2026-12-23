# Perps Borrow Rate & Hold-Time Cost Simulator: Carry, Liquidation Over Time, and Break-Even Move

> **Canonical HTML:** https://docs.opengrid.us/tools/perps-funding-borrow-simulator.html  
> **Updated:** 2026-12-22

**Short answer:** [Open the interactive simulator](https://docs.opengrid.us/tools/perps-funding-borrow-simulator.html). It runs entirely in the browser with no dependencies. Enter collateral, leverage (2x–500x), side, entry price, hourly borrow rate, open and close fees, maintenance margin, and holding time in hours or days. It returns cumulative borrow cost and borrow as a share of collateral, the estimated liquidation price at open and at the end of the hold, a timeline of borrow and liquidation over the holding period, the holding time at which borrow alone would reach liquidation if price stayed flat, and the price move needed just to cover open fee, close fee, and borrow. Defaults are illustrative inputs, not current protocol values.

## Inputs

| Input | Default | Notes |
|---|---|---|
| Collateral (USD) | 1,000 | Margin deposited |
| Leverage | 50 | 2x to 500x |
| Side | Long | Long or short |
| Entry price | 150 | Price at open |
| Hourly borrow rate (% of size) | 0.001 | Illustrative |
| Open fee (% of size) | 0.06 | Illustrative |
| Close fee (% of size) | 0.06 | Illustrative |
| Maintenance margin (% of size) | 0.2 | Illustrative |
| Hold duration | 72 | Hours or days |
| Duration unit | Hours | Days × 24 |

## Presets

10x long for 1 day, 50x long for 3 days, 100x short for 7 days, 50x long with a high borrow rate, and 500x long for 6 hours.

## Formulas

```
Position size = collateral × leverage
Open fee = position size × open fee rate
Borrow accrued = position size × hourly borrow rate × hours held
Remaining margin = collateral − open fee − borrow accrued
Maintenance = position size × maintenance margin ratio
Long liquidation ≈ entry × (1 − (remaining margin − maintenance) / position size)
Short liquidation ≈ entry × (1 + (remaining margin − maintenance) / position size)
Break-even move (%) = (open fee + close fee + borrow accrued) / position size × 100
Borrow-only liquidation hours = (collateral − open fee − maintenance) / (position size × hourly borrow rate)
```

## Outputs

- Position size and effective leverage after the open fee.
- Cumulative borrow and borrow as % of collateral.
- Liquidation price and distance from entry at open and at the end of the hold.
- Break-even price move and total carry.
- Borrow-only liquidation time.
- Cost breakdown and timeline tables.
- Copyable JSON and text summary.

## Related

- [Jupiter Perps borrow fees, funding, and liquidation mechanics](https://docs.opengrid.us/articles/108-jupiter-perps-funding-borrow-fees-liquidation-devnet-paper-testing.html)
- [High-leverage perps in choppy markets](https://docs.opengrid.us/articles/114-high-leverage-perps-choppy-markets-borrow-fees-liquidation.html)
- [Perps liquidation calculator](https://docs.opengrid.us/tools/perps-liquidation-calculator.html)
- [Free Solana paper leverage](https://opengrid.us/paper-leverage)

## Jupiter perps paper trading and liquidation price

Borrow cost is one part of planning a leveraged paper position. To estimate position size, effective leverage, liquidation price and distance, and scenario PnL together, use the [Jupiter perps paper position and liquidation price simulator](https://docs.opengrid.us/tools/jupiter-perps-paper-position-simulator.html). Guides: [Jupiter perps paper trading](https://docs.opengrid.us/articles/125-jupiter-perps-paper-trading-perpetuals-practice-devnet.html), [Jupiter perps devnet simulator](https://docs.opengrid.us/articles/126-jupiter-perps-devnet-simulator-setup-test-funds-exercises.html), and [Jupiter perps paper trading on a free devnet simulator](https://docs.opengrid.us/articles/92-free-solana-paper-leverage-jupiter-perps-devnet.html).

## Frequently Asked Questions

### How is cumulative borrow cost calculated?

Position size times the hourly borrow rate times the number of hours held. Because borrow is charged on position size, the same rate costs more relative to collateral at higher leverage.

### Why does the liquidation price move over time?

Accrued borrow fees reduce the remaining margin backing the position. With less margin, a smaller adverse move reaches the maintenance requirement, so the liquidation price moves closer to entry.

### What is the break-even price move?

It is the favourable price move, as a percentage of entry, needed for price PnL to cover the open fee, close fee, and accrued borrow. It equals those costs divided by position size.

### What does borrow-only liquidation time mean?

It is the holding time after which accrued borrow alone would reduce remaining margin to the maintenance requirement if price stayed at entry. Price moves can cause liquidation earlier.

### Can I test leveraged positions without real funds?

Yes. OpenGrid offers free Solana paper leverage reverse-engineered from Jupiter Perps on Solana devnet, for SOL, ETH, and BTC up to 500x, with a daily devnet faucet of test funds.

### How can I estimate the liquidation price of a Jupiter perps paper position?

A simplified estimate is entry times (1 minus 1 divided by effective leverage plus the maintenance margin rate) for a long, mirrored for a short. The Jupiter perps paper position and liquidation price simulator computes this along with fees, borrow, and scenario PnL.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
