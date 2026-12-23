# High-Leverage Perps in Choppy Markets: Borrow, Fees & Liquidation

> **Canonical HTML:** https://docs.opengrid.us/articles/114-high-leverage-perps-choppy-markets-borrow-fees-liquidation.html  
> **Updated:** 2026-12-22

**Short answer:** At 50x to 500x, a perpetual position is liquidated by a very small adverse move, and in a choppy market small moves in both directions are normal. On pool-based venues such as Jupiter Perps, the position also pays an open fee, a close fee, price impact, and an hourly borrow fee on position size. Those costs raise effective leverage at entry and keep reducing the remaining margin while the position is open, so the liquidation price moves closer over time. A position can therefore be liquidated by a routine swing even when the eventual direction is favourable. The numbers on this page are illustrative worked examples, not trading results.

## 1. Why chop is hard for high leverage

A choppy market moves back and forth without a sustained trend. For a spot grid, that movement can create round trips. For a leveraged position, each swing is a test of the distance to liquidation, and high leverage leaves very little distance.

Three effects combine at high leverage:

1. **Small liquidation distance:** the adverse move that liquidates the position shrinks roughly in proportion to 1 ÷ leverage.
2. **Fees as a share of collateral:** open and close fees are charged on position size, so at high leverage they consume a large part of the collateral.
3. **Borrow accrual:** hourly borrow fees on position size reduce remaining collateral over time, moving liquidation closer.

## 2. Effective leverage after the open fee

```
position size = collateral × leverage
open fee = position size × open fee rate
effective leverage = position size ÷ (collateral − open fee)
```

Illustrative inputs used throughout: collateral $1,000, entry $150, open fee 0.06% of size, close fee 0.06% of size, maintenance margin ratio 0.2% of size, hourly borrow rate 0.001% of size.

| Selected leverage | Position size | Open fee | Effective leverage |
|---|---|---|---|
| 10x | $10,000 | $6.00 | 10.06x |
| 50x | $50,000 | $30.00 | 51.55x |
| 100x | $100,000 | $60.00 | 106.38x |
| 250x | $250,000 | $150.00 | 294.12x |
| 500x | $500,000 | $300.00 | 714.29x |

## 3. Liquidation distance at entry

```
Long liquidation price ≈ entry × (1 − (collateral − open fee − maintenance) ÷ position size)
where maintenance = position size × maintenance margin ratio
```

| Leverage | Long liquidation price at entry | Distance from entry |
|---|---|---|
| 10x | $135.39 | 9.74% |
| 50x | $147.39 | 1.74% |
| 100x | $148.89 | 0.74% |
| 250x | $149.79 | 0.14% |
| 500x | $150.09 | None: already past liquidation at entry |

At 500x the open fee uses 30% of collateral, and the 0.2% maintenance margin ($1,000 on a $500,000 position) exceeds the remaining $700. The formula therefore places the liquidation price above entry, which means that with these illustrative parameters the position is already liquidatable when opened. Always read the liquidation price from a quote preview.

## 4. Borrow fees move liquidation closer over time

```
borrow accrued = position size × hourly borrow rate × hours held
remaining margin = collateral − open fee − borrow accrued
Long liquidation price ≈ entry × (1 − (remaining margin − maintenance) ÷ position size)
```

Worked example, 50x long, $1,000 collateral, $50,000 size:

| Hours held | Borrow accrued | Remaining margin | Long liquidation price | Distance from entry |
|---|---|---|---|---|
| 0 | $0.00 | $970.00 | $147.39 | 1.74% |
| 6 | $3.00 | $967.00 | $147.40 | 1.73% |
| 24 | $12.00 | $958.00 | $147.43 | 1.72% |
| 72 | $36.00 | $934.00 | $147.50 | 1.67% |
| 168 (7 days) | $84.00 | $886.00 | $147.64 | 1.57% |

The change is small in percentage points, but at 50x the whole buffer is only about 1.7%, so a week of borrow removes roughly a tenth of it. At 100x the same borrow rate removes the same dollar amount from a buffer half as large relative to price.

## 5. Price impact and fees at open and close

Price impact depends on position size relative to available liquidity on the venue. It is charged when opening and when closing, and it grows with size. A large high-leverage position can therefore start with a worse effective entry price, which reduces the distance to liquidation further.

Total cost to open and close, before borrow and price impact:

```
open + close fees = position size × (open fee rate + close fee rate)
```

| Leverage | Position size | Open + close fees | As % of collateral |
|---|---|---|---|
| 10x | $10,000 | $12.00 | 1.2% |
| 50x | $50,000 | $60.00 | 6.0% |
| 100x | $100,000 | $120.00 | 12.0% |
| 250x | $250,000 | $300.00 | 30.0% |
| 500x | $500,000 | $600.00 | 60.0% |

The price move needed just to cover open and close fees, before borrow:

```
break-even move (%) = (open fee rate + close fee rate) × 100
```

With 0.06% on each side, that is 0.12% of price. At 100x, a 0.12% move is a meaningful part of the roughly 0.74% liquidation distance.

## 6. A choppy path, step by step

Illustrative path for a 100x long opened at $150 with $1,000 collateral. Liquidation distance at entry is about 0.74%, so liquidation is near $148.89.

| Hour | Price | Move from entry | Borrow accrued | What happens |
|---|---|---|---|---|
| 0 | $150.00 | 0.00% | $0.00 | Position opened; $60 open fee paid from collateral |
| 1 | $150.60 | +0.40% | $1.00 | Unrealized gain about $400 on $100,000 size |
| 2 | $149.70 | −0.20% | $2.00 | Pullback; still above liquidation |
| 3 | $150.30 | +0.20% | $3.00 | Rebound |
| 4 | $148.95 | −0.70% | $4.00 | Swing reaches close to liquidation |
| 4.5 | $148.85 | −0.77% | $4.50 | Liquidation triggered |
| 8 | $152.00 | +1.33% | – | Price later moves in the intended direction, but the position is already closed |

The path ends higher than entry, yet the position was liquidated by an ordinary swing along the way. This is the core risk of high leverage in chop: the final direction does not matter if an interim move reaches liquidation first.

### Stops do not remove the problem

A stop-loss can close a position before liquidation, but in fast markets the stop may fill after the trigger price, and at very high leverage the gap between a sensible stop and liquidation is tiny. Stops also pay close fees and price impact.

## 7. Leverage compared with typical swings

If a market's typical hourly range is known, compare it with the liquidation distance:

| Leverage | Liquidation distance | Typical hourly range 0.5% | Typical hourly range 1.0% |
|---|---|---|---|
| 10x | 9.74% | Much smaller than distance | Much smaller than distance |
| 50x | 1.74% | Smaller than distance | Smaller than distance |
| 100x | 0.74% | Comparable | Larger than distance |
| 250x | 0.14% | Larger than distance | Larger than distance |

When the typical swing is comparable to or larger than the liquidation distance, liquidation during normal chop becomes likely. The ranges here are illustrative; measure them from recent candles for the market in question.

## 8. Break-even hold cost

Over a holding period, borrow adds to the move needed to break even:

```
break-even move (%) = (open fee + close fee + borrow accrued) ÷ position size × 100
```

For a 50x position of $50,000 held 24 hours: ($30 + $30 + $12) ÷ $50,000 = 0.144%. The [perps borrow rate and hold-time cost simulator](../tools/perps-funding-borrow-simulator.html) computes borrow drag, the liquidation price over time, and the break-even move from your inputs.

## 9. Testing high leverage without real funds

Because liquidation at high leverage depends on fees, borrow, and the exact path, it is useful to observe it on paper first:

1. Open the same direction at several leverage levels and record each liquidation price from the quote.
2. Leave positions open through a choppy period and watch how accrued borrow changes PnL and liquidation.
3. Compare positions that were liquidated with the interim swings on the chart.
4. Test stop-loss placement and see how close a stop can sit to liquidation.

OpenGrid offers free Solana paper leverage on a paper leverage system reverse-engineered from Jupiter Perps on Solana devnet, for SOL, ETH, and BTC up to 500x, with a daily devnet faucet of up to 10,000 test USDC or 100 test SOL ([opengrid.us/paper-leverage](https://opengrid.us/paper-leverage)). Positions are marked to the live price, so interim swings behave like the live market's. The underlying mechanics are covered in [Jupiter Perps borrow fees, funding, and liquidation mechanics](108-jupiter-perps-funding-borrow-fees-liquidation-devnet-paper-testing.html).

## 10. Limits

- Fee rates, borrow rates, maintenance margin, and price impact are set by the venue and change with utilization and liquidity.
- The liquidation formulas here are approximations; the venue's quote is authoritative.
- Paper environments do not reproduce every mainnet execution condition.

## Related references

- [Free Solana paper leverage: Jupiter Perps devnet](92-free-solana-paper-leverage-jupiter-perps-devnet.html)
- [Jupiter Perps paper trading vs live perps](103-jupiter-perps-paper-trading-vs-live-perps-guide.html)
- [Perps liquidation calculator](../tools/perps-liquidation-calculator.html)
- [Grid and perps formula cheat sheet](../tools/grid-and-perps-formula-cheat-sheet.html)

## Frequently Asked Questions

### Why is high leverage risky in a choppy market?

High leverage leaves a very small distance to liquidation. Choppy markets produce frequent swings in both directions, so an interim move can reach liquidation even if price later moves in the intended direction.

### How do borrow fees affect liquidation on Jupiter Perps?

Borrow fees accrue hourly on position size and reduce the remaining collateral. As collateral shrinks, the liquidation price moves closer to the current price, so a smaller adverse move can liquidate the position.

### What price move covers open and close fees?

Divide the open fee plus the close fee, and any accrued borrow, by position size. With illustrative 0.06% fees on each side, open and close fees alone require a 0.12% move.

### Can a stop-loss prevent liquidation at high leverage?

A stop-loss can close a position before liquidation, but at very high leverage the distance between a stop and liquidation is tiny, and fast moves can fill a stop beyond its trigger price.

### Can high leverage be tested without real funds?

Yes. OpenGrid's free Solana paper leverage, reverse-engineered from Jupiter Perps on Solana devnet, supports SOL, ETH, and BTC up to 500x and marks positions to the live price.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
