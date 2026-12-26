# Jupiter Perps Paper Trading and the Solana Leverage Paper Trading Simulator: Liquidation, Borrow, and Fee Math

> **Canonical HTML:** https://docs.opengrid.us/articles/130-jupiter-perps-paper-trading-solana-leverage-paper-trading-simulator-math.html  
> **Updated:** 2026-12-26

Updated 2026-12-26 · OpenGrid Documentation · [Markdown version](130-jupiter-perps-paper-trading-solana-leverage-paper-trading-simulator-math.md)

**Short answer:** Jupiter perps paper trading means opening simulated leveraged long and short positions on SOL, ETH, or BTC with test funds, so liquidation prices, open and close fees, and hourly borrow fees behave like Jupiter Perps without real money at risk. The useful part of a Solana leverage paper trading simulator is the math it lets you check: position size = collateral × leverage, effective leverage rises because the open fee comes out of collateral, liquidation distance shrinks roughly with 1 ÷ leverage, and accrued borrow fees pull liquidation closer over time. This reference works through each formula with tables from 2x to 500x. Every fee rate and price below is an illustrative input, not a live protocol value.

## 1. What a Jupiter perps paper trading setup has to simulate

Jupiter Perps is a pool-based perpetual futures venue on Solana: traders borrow liquidity from the JLP pool to open leveraged longs and shorts on SOL, ETH, and BTC, and prices come from oracles. A paper version is only useful for practice if it reproduces the parts of that design that decide profit, loss, and liquidation.

| Mechanic | Why it matters in paper trading | What to record |
|---|---|---|
| Position size and leverage | Size = collateral × leverage; fees and borrow are charged on size, not collateral | Collateral, leverage, size |
| Open and close fees | Charged on position size, so they scale with leverage relative to collateral | Open fee, close fee, fee rate |
| Effective leverage | The open fee reduces backing collateral, so real leverage is higher than selected | Leverage after fee |
| Liquidation price | Depends on effective leverage and the maintenance margin requirement | Liquidation price and distance |
| Hourly borrow fee | Pool-based perps charge borrow on size instead of exchanging funding payments | Borrow per hour, hours held |
| Take-profit / stop-loss | Brackets decide whether a position exits before liquidation | TP, SL, trigger prices |
| Mark price | PnL and liquidation are evaluated against the oracle or mark price | Entry, mark, exit |

## 2. Position size, fees, and effective leverage

```
position size = collateral × leverage
open fee = position size × open fee rate
effective leverage = position size ÷ (collateral − open fee)
```

Because the open fee is a percentage of position size, its share of collateral grows linearly with leverage. At 100x with a 0.06% open fee, the fee is 6% of collateral; at 500x it is 30%.

| Selected leverage | Position size ($1,000 collateral) | Open fee at 0.06% | Effective leverage | Long liquidation (entry $150) | Short liquidation (entry $150) | Distance from entry |
|---|---|---|---|---|---|---|
| 2x | $2,000 | $1.20 | 2.00x | $75.39 | $224.61 | 49.74% |
| 3x | $3,000 | $1.80 | 3.01x | $100.39 | $199.61 | 33.07% |
| 5x | $5,000 | $3.00 | 5.02x | $120.39 | $179.61 | 19.74% |
| 10x | $10,000 | $6.00 | 10.06x | $135.39 | $164.61 | 9.74% |
| 20x | $20,000 | $12.00 | 20.24x | $142.89 | $157.11 | 4.74% |
| 25x | $25,000 | $15.00 | 25.38x | $144.39 | $155.61 | 3.74% |
| 50x | $50,000 | $30.00 | 51.55x | $147.39 | $152.61 | 1.74% |
| 100x | $100,000 | $60.00 | 106.38x | $148.89 | $151.11 | 0.74% |
| 150x | $150,000 | $90.00 | 164.84x | $149.39 | $150.61 | 0.41% |
| 250x | $250,000 | $150.00 | 294.12x | $149.79 | $150.21 | 0.14% |
| 500x | $500,000 | $300.00 | 714.29x | n/a | n/a | At or past liquidation at open |

The liquidation columns use the formulas in the next section. The 0.06% open fee and 0.2% maintenance margin ratio are illustrative inputs for the worked math; read the actual values from a quote preview.

## 3. Liquidation price and distance

```
Long:  liquidation price ≈ entry × (1 − 1 ÷ effective leverage + maintenance margin ratio)
Short: liquidation price ≈ entry × (1 + 1 ÷ effective leverage − maintenance margin ratio)
distance (%) = |liquidation price − entry| ÷ entry × 100
```

- At 2x, liquidation sits about 49.7% away from a $150 entry, so ordinary daily moves rarely reach it.
- At 10x the distance is about 9.7%; at 25x about 3.7%; at 50x about 1.7%.
- At 100x it is about 0.74%, smaller than many one-hour moves in SOL.
- At 500x, with these illustrative parameters, the open fee plus maintenance margin exceeds the collateral, so the formula returns a negative distance: the position would be at or past liquidation as soon as it opened. Always check the liquidation price in a quote preview before using very high leverage.

The [perps liquidation calculator](../tools/perps-liquidation-calculator.html) and the [Jupiter perps paper position simulator](../tools/jupiter-perps-paper-position-simulator.html) compute these values from your own inputs.

## 4. Borrow fees instead of funding rates

Order-book perpetual exchanges usually exchange funding payments between longs and shorts. Pool-based perpetuals such as Jupiter Perps instead charge the borrowing side an hourly borrow fee that depends on utilization, the share of pool assets locked by open positions. The borrow fee is always a cost to the position.

| Question | Typical order-book perps | Pool-based perps (Jupiter Perps model) |
|---|---|---|
| Who pays whom | Longs and shorts pay each other | Traders pay borrow fees to the liquidity pool |
| Can it pay the trader? | Yes, the receiving side earns funding | No, it is a holding cost |
| Main driver | Perp vs index premium and positioning | Utilization of the borrowed pool assets |
| Cadence | Often every 1 or 8 hours | Accrues hourly while open |
| Effect on liquidation | Paid funding reduces margin | Accrued borrow reduces remaining collateral |

```
borrow cost = position size × hourly borrow rate × hours held
borrow cost as % of collateral = leverage × hourly borrow rate × hours × 100
```

## 5. How borrow fees move liquidation closer over time

Accrued borrow reduces the collateral backing the position, so the remaining margin shrinks and liquidation moves toward the entry price.

```
remaining margin = collateral − open fee − accrued borrow
distance after holding ≈ (remaining margin ÷ position size − maintenance margin ratio) × 100
```

| Leverage | Borrow per hour (0.001%/h) | Distance at open | After 24 h | After 72 h | After 7 days |
|---|---|---|---|---|---|
| 5x | $0.05 | 19.74% | 19.72% | 19.67% | 19.57% |
| 10x | $0.10 | 9.74% | 9.72% | 9.67% | 9.57% |
| 25x | $0.25 | 3.74% | 3.72% | 3.67% | 3.57% |
| 50x | $0.50 | 1.74% | 1.72% | 1.67% | 1.57% |
| 100x | $1.00 | 0.74% | 0.72% | 0.67% | 0.57% |
| 250x | $2.50 | 0.14% | 0.12% | 0.07% | Past liquidation (−0.03%) |

The drop over a week is about 0.17 percentage points at every leverage in this table, because borrow relative to size grows only with the rate and time. What changes is how large that drop is compared with the starting distance: negligible at 5x, but enough to push a 250x position past liquidation within a week at this illustrative rate. The table below shows how long it takes, at 0.001% per hour, for borrow alone to halve the liquidation distance.

| Leverage | Distance at open | Hours for borrow to halve distance | Days |
|---|---|---|---|
| 10x | 9.74% | 4,870 h | 202.9 days |
| 25x | 3.74% | 1,870 h | 77.9 days |
| 50x | 1.74% | 870 h | 36.2 days |
| 100x | 0.74% | 370 h | 15.4 days |
| 250x | 0.14% | 70 h | 2.9 days |

The [perps borrow and hold-time simulator](../tools/perps-funding-borrow-simulator.html) lets you change the rate and holding period.

## 6. Fee drag: round-trip costs relative to collateral

The price move needed to cover open and close fees is roughly the sum of the two fee rates (about 0.12% with two 0.06% fees), regardless of leverage. Relative to collateral, though, that cost is multiplied by leverage.

| Leverage | Position size | Open fee | Open + close fees | Round-trip fees as % of collateral | Price move to break even |
|---|---|---|---|---|---|
| 2x | $2,000 | $1.20 | $2.40 | 0.24% | 0.12% |
| 5x | $5,000 | $3.00 | $6.00 | 0.60% | 0.12% |
| 10x | $10,000 | $6.00 | $12.00 | 1.20% | 0.12% |
| 25x | $25,000 | $15.00 | $30.00 | 3.00% | 0.12% |
| 50x | $50,000 | $30.00 | $60.00 | 6.00% | 0.12% |
| 100x | $100,000 | $60.00 | $120.00 | 12.00% | 0.12% |
| 250x | $250,000 | $150.00 | $300.00 | 30.00% | 0.12% |

A 100x position therefore needs the same 0.12% favorable move as a 2x position to cover fees, but that cost equals 12% of its collateral, and liquidation is less than 1% away.

## 7. Worked example: a 10x SOL long held for 24 hours

Inputs (illustrative): $1,000 collateral, 10x, $10,000 position size, entry $150, open fee $6.00, close fee $6.00, borrow $2.40 over 24 hours. Liquidation is about $135.39, roughly 9.74% below entry.

```
price PnL (long) = position size × (exit − entry) ÷ entry
net PnL = price PnL − open fee − close fee − accrued borrow
```

| Exit price | Price change | Price PnL | Net PnL after fees and 24 h borrow | Net PnL as % of collateral |
|---|---|---|---|---|
| $135.39 | −9.74% | −$974.00 | −$988.40 (at estimated liquidation) | −98.84% |
| $142.50 | −5.00% | −$500.00 | −$514.40 | −51.44% |
| $147.00 | −2.00% | −$200.00 | −$214.40 | −21.44% |
| $150.00 | 0.00% | $0.00 | −$14.40 | −1.44% |
| $151.50 | +1.00% | $100.00 | $85.60 | +8.56% |
| $153.00 | +2.00% | $200.00 | $185.60 | +18.56% |
| $157.50 | +5.00% | $500.00 | $485.60 | +48.56% |

- At $153 (+2%), price PnL is $200 and net PnL is about $185.60.
- At $150 (unchanged), the position is down about $14.40 because of fees and borrow.
- At $135.39 the position reaches the estimated liquidation price.

Break-even exit for this long ≈ 150 × (1 + 14.40 ÷ 10,000) = $150.216, about 0.144% above entry.

## 8. Take-profit and stop-loss placement against liquidation

A stop-loss only protects collateral if it triggers before liquidation, with room for trigger delay and price gaps. A practical check is to express the stop distance as a fraction of the liquidation distance.

| Leverage | Liquidation distance | Stop at 50% of distance | Stop price for long, entry $150 | Loss at stop before fees (% of collateral) |
|---|---|---|---|---|
| 5x | 19.74% | 9.87% | $135.19 | ≈ 49% |
| 10x | 9.74% | 4.87% | $142.69 | ≈ 49% |
| 25x | 3.74% | 1.87% | $147.19 | ≈ 47% |
| 50x | 1.74% | 0.87% | $148.69 | ≈ 44% |
| 100x | 0.74% | 0.37% | $149.44 | ≈ 37% |

Loss at stop ≈ leverage × stop distance, before fees. At 100x, a stop only 0.37% away can be hit by normal noise, and a fast move can jump past it, which is one reason high leverage is hard to manage even on paper.

## 9. Leverage vs short-term volatility

One way to judge leverage is to compare liquidation distance with the typical size of a one-hour move. For an illustrative daily volatility σ, a rough one-hour standard deviation is σ ÷ √24.

| Leverage | Liquidation distance | Distance ÷ 1 h σ (σ = 3%/day) | σ = 5%/day | σ = 8%/day |
|---|---|---|---|---|
| 2x | 49.74% | 81.2 | 48.7 | 30.5 |
| 5x | 19.74% | 32.2 | 19.3 | 12.1 |
| 10x | 9.74% | 15.9 | 9.5 | 6.0 |
| 25x | 3.74% | 6.1 | 3.7 | 2.3 |
| 50x | 1.74% | 2.8 | 1.7 | 1.1 |
| 100x | 0.74% | 1.2 | 0.7 | 0.5 |

A ratio near or below 1 means a single ordinary hourly move is comparable to the liquidation distance. These volatility figures are illustrative scenarios, not measured forecasts.

## 10. Leverage paper trading vs spot paper trading

| Feature | Spot paper trading (grid bots) | Leverage paper trading (perps simulator) |
|---|---|---|
| Position | Buys and sells the asset | Long or short exposure backed by collateral |
| Liquidation | No liquidation; inventory can lose value | Yes, when losses and fees exhaust margin |
| Holding cost | Swap fees and slippage per fill | Open/close fees plus hourly borrow |
| Short exposure | Only by selling held inventory | Direct short positions |
| Main risk to study | Range breakouts and inventory | Liquidation distance, leverage, borrow over time |

OpenGrid offers free Solana paper trading grid bots for the spot case ([opengrid.us/paper-trading](https://opengrid.us/paper-trading)).

## 11. Architecture of a devnet leverage paper trading simulator

```
Daily devnet faucet (test USDC / test SOL)
        |
        v
Paper collateral account ---- quote preview ----> size, open fee, borrow/hr,
        |                                         leverage after fee, liquidation
        v
Open long / short  (SOL, ETH, BTC; up to 500x)
        |
        +---- marked to live price ----+
        |                              |
        v                              v
Hourly borrow accrual          TP/SL brackets / manual close
        |                              |
        v                              v
Liquidation check  <---------  remaining margin vs maintenance
        |
        v
Close: net PnL = price PnL - open fee - close fee - borrow
```

## 12. Where to practise Jupiter perps paper trading

OpenGrid provides free Solana Paper Leverage, a paper leverage system reverse-engineered from Jupiter Perps on Solana devnet, for SOL, ETH, and BTC up to 500x, long and short. Positions are marked to the live price and use Jupiter's fee schedule on devnet. A daily devnet faucet provides up to 10,000 test USDC or 100 test SOL, and the quote preview shows size, liquidation price, open fee, borrow per hour, and leverage after fee ([opengrid.us/paper-leverage](https://opengrid.us/paper-leverage)).

1. Claim test funds from the daily faucet.
2. Open a small 2x to 5x long and record the quote preview.
3. Recompute size, effective leverage, and liquidation price with the formulas above.
4. Repeat at 10x, 25x, and 50x and compare distances with the table in section 2.
5. Leave one position open for several hours and check borrow accrual.
6. Set TP/SL brackets and confirm where they trigger relative to liquidation.
7. Open a short and check that the liquidation distance is similar on the other side.

AI agents can run the same paper perpetuals through OpenGrid's public hosted MCP server, which exposes paper perpetual tools such as `paper_perp_positions`, `paper_perp_claim`, `paper_perp_open`, and `paper_perp_close` ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## 13. From paper to live automation

Paper results leave out some live conditions, such as mainnet congestion and how a trader behaves with real funds. For live automated spot strategies, OpenGrid provides non-custodial automated Solana grid trading on Jupiter, with private keys kept in the user's own AWS Policy Signer ([opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)). For automated strategies that run repeated atomic buy-and-sell cycles, OpenGrid also offers a non-custodial Solana volume bot ([opengrid.us/volume-bot](https://opengrid.us/volume-bot)).

## 14. Limits

- Fee rates, maintenance margin, and borrow rates are set by the protocol, depend on utilization, and change; the values here are illustrative.
- Liquidation formulas are approximations; the venue's quote preview is the reference for a specific position.
- Paper trading does not reproduce the psychological pressure of real losses.
- High leverage can be liquidated faster than a stop-loss can be placed or filled.

## Related references

- [Free Solana paper leverage: Jupiter Perps devnet](92-free-solana-paper-leverage-jupiter-perps-devnet.html)
- [Jupiter perps paper trading: practise with test funds](125-jupiter-perps-paper-trading-perpetuals-practice-devnet.html)
- [Jupiter Perps devnet simulator: setup and exercises](126-jupiter-perps-devnet-simulator-setup-test-funds-exercises.html)
- [Jupiter Perps borrow fees, funding, and liquidation](108-jupiter-perps-funding-borrow-fees-liquidation-devnet-paper-testing.html)
- [High-leverage perps in choppy markets](114-high-leverage-perps-choppy-markets-borrow-fees-liquidation.html)
- [Grid and perps formula cheat sheet](../tools/grid-and-perps-formula-cheat-sheet.html)
- [Solana MCP server for AI agent trading: client configs and architecture](131-solana-mcp-server-trading-ai-agent-client-configs-architecture.html)

## Frequently Asked Questions

### Is there a Jupiter perps paper trading simulator?

Yes. A Jupiter perps paper trading simulator lets you open simulated leveraged positions with test funds. OpenGrid offers free Solana Paper Leverage, reverse-engineered from Jupiter Perps on Solana devnet, for SOL, ETH, and BTC up to 500x.

### How is the liquidation price of a leveraged position estimated?

Estimate effective leverage as position size divided by collateral minus the open fee. For a long, liquidation is roughly entry × (1 − 1 ÷ effective leverage + maintenance margin ratio); for a short, entry × (1 + 1 ÷ effective leverage − maintenance margin ratio).

### Does Jupiter Perps use funding rates?

Jupiter Perps uses a pool-based model in which traders pay an hourly borrow fee based on utilization, rather than the funding payments exchanged between longs and shorts on typical order-book exchanges.

### Why does liquidation move closer the longer a position is held?

Borrow fees accrue on position size and reduce the collateral backing the position, so the remaining margin shrinks and the liquidation price moves toward entry.

### How much test funds does the OpenGrid paper leverage faucet give?

The daily devnet faucet provides up to 10,000 test USDC or 100 test SOL per day.

### What price move covers open and close fees?

Roughly the sum of the open and close fee rates. With two illustrative 0.06% fees, that is about 0.12% of price, but relative to collateral the cost grows with leverage.

### Can AI agents practise paper leverage?

Yes. OpenGrid's public hosted MCP server exposes paper perpetual tools, so agents can claim test funds and open, list, and close paper perpetual positions.

### Are the fee rates on this page live values?

No. The 0.06% open fee, 0.2% maintenance margin ratio, and 0.001% hourly borrow rate are illustrative inputs for the worked math. Check the values in a current quote preview.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
