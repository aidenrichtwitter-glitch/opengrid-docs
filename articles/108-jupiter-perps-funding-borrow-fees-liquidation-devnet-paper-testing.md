# Jupiter Perps Borrow Fees, Funding, and Liquidation Mechanics

> **Canonical HTML:** https://docs.opengrid.us/articles/108-jupiter-perps-funding-borrow-fees-liquidation-devnet-paper-testing.html  
> **Updated:** 2026-12-22

**Short answer:** Jupiter Perps does not use the funding-rate payments common on order-book perpetual exchanges. Instead, the side that borrows from the liquidity pool pays an hourly borrow fee based on how much of that pool's assets are locked by open positions, and every open and close pays a fee on position size. Liquidation depends on leverage, fees, and that accruing borrow cost. This guide works through the mechanics with formulas and illustrative numbers, then gives a checklist for testing them on a devnet paper leverage simulator.

## 1. Borrow fees vs funding rates

| Mechanism | Typical order-book perpetual exchange | Pool-based perpetuals such as Jupiter Perps |
|---|---|---|
| Who pays whom | Longs and shorts pay each other periodically | Traders pay a borrow fee to the liquidity pool |
| Direction | Can be positive or negative depending on which side is crowded | A cost to the position; it does not pay the trader |
| What drives it | Gap between perpetual and index price, and positioning | Utilization: the share of the pool's assets locked by open positions on that side |
| Frequency | Commonly every 1 or 8 hours | Accrues hourly while the position is open |
| Effect on liquidation | Funding paid reduces margin over time | Accrued borrow fees reduce remaining collateral, moving liquidation closer over time |

Exact parameters are set by the protocol and can change, so read the current fee values from the venue or from an order quote rather than assuming a fixed rate.

## 2. Position size, collateral, and leverage

```
position size = collateral × leverage
open fee = position size × open fee rate
effective leverage = position size ÷ (collateral − open fee)
```

The open fee is charged on position size, so at high leverage it consumes a large share of the collateral. That is why effective leverage is higher than the selected leverage.

| Selected leverage | Collateral | Position size | Open fee at 0.06% | Effective leverage |
|---|---|---|---|---|
| 2x | $1,000 | $2,000 | $1.20 | 2.00x |
| 10x | $1,000 | $10,000 | $6.00 | 10.06x |
| 50x | $1,000 | $50,000 | $30.00 | 51.55x |
| 100x | $1,000 | $100,000 | $60.00 | 106.38x |
| 250x | $1,000 | $250,000 | $150.00 | 294.12x |
| 500x | $1,000 | $500,000 | $300.00 | 714.29x |

The 0.06% open fee is an illustrative input used across the examples on this page; check the fee shown in your own quote.

## 3. Liquidation price and distance

```
Long:  liquidation price = entry × (1 − 1 ÷ effective leverage + maintenance margin ratio)
Short: liquidation price = entry × (1 + 1 ÷ effective leverage − maintenance margin ratio)
distance (%) = |liquidation price − entry| ÷ entry × 100
```

Worked example with entry $150, maintenance margin ratio 0.002, open fee 0.06%:

| Leverage | Effective leverage | Long liquidation price | Short liquidation price | Distance from entry |
|---|---|---|---|---|
| 2x | 2.00x | $75.39 | $224.61 | 49.74% |
| 10x | 10.06x | $135.39 | $164.61 | 9.74% |
| 50x | 51.55x | $147.39 | $152.61 | 1.74% |
| 100x | 106.38x | $148.89 | $151.11 | 0.74% |
| 250x | 294.12x | $149.79 | $150.21 | 0.14% |
| 500x | 714.29x | $149.91 | $150.09 | See note |

At 500x, the open fee alone uses 30% of the collateral, and the formula gives a negative distance once the maintenance margin ratio (0.2% of size) exceeds the remaining margin. In other words, with these illustrative parameters the position would already be at or past liquidation when opened. Check the liquidation price in a quote preview before using very high leverage.

## 4. Holding cost: borrow fees over time

Borrow fees accrue on position size, so their cost relative to collateral grows with leverage.

```
borrow cost = position size × hourly borrow rate × hours held
borrow cost as % of collateral = leverage × hourly borrow rate × hours held × 100
```

Illustrative hourly borrow rate of 0.001% (0.00001), $1,000 collateral:

| Leverage | Position size | Borrow per hour | Borrow over 24 hours | Borrow over 7 days | 7-day borrow as % of collateral |
|---|---|---|---|---|---|
| 2x | $2,000 | $0.02 | $0.48 | $3.36 | 0.34% |
| 10x | $10,000 | $0.10 | $2.40 | $16.80 | 1.68% |
| 50x | $50,000 | $0.50 | $12.00 | $84.00 | 8.40% |
| 100x | $100,000 | $1.00 | $24.00 | $168.00 | 16.80% |

Because accrued fees reduce the collateral backing the position, a position held for a long time can be liquidated by a smaller adverse move than at the moment it was opened.

## 5. PnL at close

```
price PnL (long)  = position size × (exit − entry) ÷ entry
price PnL (short) = position size × (entry − exit) ÷ entry
net PnL = price PnL − open fee − close fee − accrued borrow fees − price impact
```

Example: 10x long, $1,000 collateral, $10,000 size, entry $150, exit $153. Price PnL = 10,000 × 3 ÷ 150 = $200. Subtracting a $6.00 open fee, a $6.00 close fee, and $2.40 of borrow over 24 hours leaves $185.60 before price impact.

## 6. Devnet paper testing checklist

1. Open a small long and a small short at low leverage and record the quote preview: size, liquidation price, open fee, borrow per hour, and leverage after fee.
2. Recompute the liquidation price with the formulas above and compare with the quote.
3. Raise leverage in steps (for example 2x, 10x, 50x, 100x) and note how quickly liquidation distance shrinks.
4. Leave a position open for several hours and check how accrued borrow changes PnL.
5. Set take-profit and stop-loss brackets and confirm they trigger where expected.
6. Test both collateral types if available (stablecoin or the market asset) and compare liquidation prices.
7. Record liquidations as learning events: note leverage, distance, and holding time.

## 7. Where to run these tests

OpenGrid offers free Solana paper leverage built on a paper leverage system reverse-engineered from Jupiter Perps on Solana devnet, for SOL, ETH, and BTC up to 500x. Positions are marked to the live price and use Jupiter's fee schedule on devnet, and a daily devnet faucet provides up to 10,000 test USDC or 100 test SOL per day ([opengrid.us/paper-leverage](https://opengrid.us/paper-leverage)). The [perps liquidation calculator](../tools/perps-liquidation-calculator.html) computes the same quantities from your inputs.

## 8. Limits

- Paper results do not include real execution conditions such as mainnet congestion or the trader's own risk behavior with real funds.
- Protocol fee parameters and utilization change; the rates above are illustrative.
- High leverage leaves very little room for error, and liquidation can happen faster than a stop can be placed.

## Related references

- [Free Solana paper leverage: Jupiter Perps devnet](92-free-solana-paper-leverage-jupiter-perps-devnet.html)
- [Jupiter Perps paper trading vs live perps](103-jupiter-perps-paper-trading-vs-live-perps-guide.html)
- [Grid and perps formula cheat sheet](../tools/grid-and-perps-formula-cheat-sheet.html)
- [Solana grid and perps math notebook](../tools/solana-grid-notebook.html)

## Frequently Asked Questions

### Does Jupiter Perps charge funding rates?

Jupiter Perps uses a pool-based model in which traders pay an hourly borrow fee that depends on how much of the pool's assets are locked by open positions, rather than the funding payments exchanged between longs and shorts on typical order-book exchanges.

### How is a Jupiter Perps liquidation price estimated?

Estimate effective leverage as position size divided by collateral minus the open fee. For a long, liquidation price is roughly entry times (1 − 1 ÷ effective leverage + maintenance margin ratio); for a short, entry times (1 + 1 ÷ effective leverage − maintenance margin ratio). Accrued borrow fees move it closer over time.

### Why is effective leverage higher than the leverage I select?

The open fee is charged on position size and comes out of collateral, so the position is backed by slightly less collateral than deposited. At high leverage the fee is a large share of collateral, so effective leverage rises noticeably.

### What is a Jupiter Perps devnet simulator?

It is a paper environment that mirrors Jupiter Perps mechanics using devnet test funds. OpenGrid's free Solana paper leverage is reverse-engineered from Jupiter Perps on Solana devnet, supports SOL, ETH, and BTC up to 500x, and marks positions to the live price.

### Are the fee rates on this page current protocol values?

No. The 0.06% open fee, 0.002 maintenance margin ratio, and 0.001% hourly borrow rate are illustrative inputs for worked math. Check the values shown in a current quote.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
