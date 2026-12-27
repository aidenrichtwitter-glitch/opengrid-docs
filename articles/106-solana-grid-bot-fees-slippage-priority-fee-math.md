# Solana Grid Bot Fees, Slippage, and Priority Fee Math

> **Canonical HTML:** https://docs.opengrid.us/articles/106-solana-grid-bot-fees-slippage-priority-fee-math.html  
> **Updated:** 2026-12-22

**Short answer:** A Solana grid bot earns the gap between a buy fill and the next sell fill, and that gap has to cover every cost on both sides: the swap fee, slippage or price impact, and the Solana base plus priority fee on each transaction. The break-even step is roughly `2 × swap fee + 2 × slippage + 2 × network fee ÷ value per fill`. Below that step, completed round trips lose money even when the grid fills often. All numbers on this page are worked examples on illustrative inputs, not results.

## 1. What a grid round trip actually costs

A spot grid places buy orders below the current price and sell orders above it. When a buy fills and price later rises one step, the matching sell fills, and that pair is one completed round trip. Each round trip pays costs on two transactions:

| Cost | Where it comes from | How it scales | Typical way to express it |
|---|---|---|---|
| Swap or route fee | The DEX pool fee and any routing or platform fee charged on the swap | Proportional to trade value | Percent or basis points (bps) per side |
| Slippage and price impact | Price movement between quote and execution, plus the curve impact of your own order size | Grows with order size relative to pool depth; larger on thin tokens | Percent per side |
| Base transaction fee | Solana charges 5,000 lamports (0.000005 SOL) per signature | Fixed per transaction | SOL, converted to USD |
| Priority fee | Optional fee to raise inclusion priority: compute unit price × compute units requested | Fixed per transaction, but rises when you bid more during congestion | SOL or lamports per transaction |
| Account rent (one-off) | Creating a token account that does not exist yet requires a rent deposit | One-time per new token account, not per fill | SOL |

The percentage costs (swap fee, slippage) hurt every fill the same way regardless of size. The fixed costs (base and priority fees) hurt small fills much more than large ones, because they are spread over less value.

## 2. Break-even grid step formula

```
network_usd per tx = (base_fee_SOL + priority_fee_SOL) × SOL_price_USD
network_pct per side = network_usd per tx ÷ value_per_fill_USD × 100

break-even step (%) = 2 × swap_fee (%) + 2 × slippage (%) + 2 × network_pct per side
```

A step wider than the break-even step leaves a positive net amount per completed round trip. A step at or below it does not.

### Worked example

Illustrative inputs: swap fee 0.10% per side, slippage 0.05% per side, base fee 0.000005 SOL, priority fee 0.0001 SOL per transaction, SOL at $150, value per fill $50.

```
network_usd = (0.000005 + 0.0001) × 150 = $0.01575 per tx
network_pct = 0.01575 ÷ 50 × 100 = 0.0315% per side
break-even = 2 × 0.10 + 2 × 0.05 + 2 × 0.0315 = 0.363% per step
```

### How fill size changes the break-even step

Same fee inputs, different value per fill:

| Value per fill | Network cost per side | Swap fee + slippage per side | Break-even step | Net per round trip at a 1.00% step |
|---|---|---|---|---|
| $10 | 0.1575% | 0.15% | 0.615% | $0.0385 |
| $25 | 0.0630% | 0.15% | 0.426% | $0.1435 |
| $50 | 0.0315% | 0.15% | 0.363% | $0.3185 |
| $100 | 0.0158% | 0.15% | 0.3315% | $0.6685 |
| $250 | 0.0063% | 0.15% | 0.3126% | $1.7185 |
| $1,000 | 0.0016% | 0.15% | 0.3032% | $6.9685 |

At $10 per fill, fixed network costs add about 0.25 percentage points to the break-even step compared with a $1,000 fill. If you raise the priority fee to $0.001 SOL per transaction during congestion, the $10 fill's break-even step rises further, while the $1,000 fill barely moves.

## 3. Arithmetic vs geometric spacing and fees

Geometric grids keep the same percentage step between neighbouring levels, so every round trip clears the same percentage after costs. Arithmetic grids keep the same price step, so the percentage step shrinks as price rises.

```
Geometric: r = (upper ÷ lower) ^ (1 ÷ (levels − 1)); step % = (r − 1) × 100
Arithmetic: d = (upper − lower) ÷ (levels − 1); step % at level i = d ÷ P_i × 100
```

Example: range $120 to $180, 11 levels. The geometric step is 4.138% everywhere. The arithmetic step is $6.00, which is 5.000% at the bottom and falls to 3.448% between $174 and $180. With wide steps like these, both stay well above a 0.36% break-even. The difference matters when many levels are packed into a range.

| Range | Levels | Geometric step | Arithmetic step at top of range | Top arithmetic step vs 0.363% break-even |
|---|---|---|---|---|
| $120–$180 | 11 | 4.138% | 3.448% | Above |
| $120–$180 | 41 | 1.019% | 0.840% | Above |
| $120–$180 | 81 | 0.508% | 0.418% | Above, thin margin |
| $140–$160 | 41 | 0.334% | 0.313% | Below |
| $140–$160 | 21 | 0.670% | 0.629% | Above |

The $140–$160 range with 41 levels is the failure case: a 0.334% geometric step is below the 0.363% break-even, so every completed round trip loses a little. More fills do not fix that; they multiply the loss.

## 4. Slippage tolerance vs realized slippage

Slippage tolerance is the worst execution you allow; realized slippage is what actually happens. For grid math, use a realistic realized figure, then check the worst case:

- **Deep pairs** such as SOL/USDC usually have small price impact for modest order sizes, but tolerance still caps how far execution can move.
- **Thin tokens** can have price impact several times the pool fee. If realized slippage rises from 0.05% to 0.40% per side, the $50 example's break-even step jumps from 0.363% to 1.063%.
- **Failed transactions** still cost the base fee and any priority fee, and they add no fill. A grid that retries aggressively during congestion pays those costs repeatedly.
- **Tolerance set too tight** causes failed swaps; set too loose, it allows poor fills. Both show up as cost in the round-trip math.

## 5. Priority fees on Solana: what the grid pays

The priority fee equals the compute unit price (in micro-lamports per compute unit) multiplied by the compute units requested, divided by 1,000,000 to get lamports. A transaction requesting 200,000 compute units at 5,000 micro-lamports each pays 1,000,000 lamports, or 0.001 SOL. Because it is fixed per transaction, it belongs in the network term of the break-even formula, not in the percentage fee term.

| Priority fee per tx (SOL) | USD at $150/SOL | Break-even step, $25 fill | Break-even step, $100 fill |
|---|---|---|---|
| 0 | $0.00075 (base fee only) | 0.3060% | 0.3015% |
| 0.0001 | $0.01575 | 0.4260% | 0.3315% |
| 0.0005 | $0.07575 | 0.9060% | 0.4515% |
| 0.001 | $0.15075 | 1.5060% | 0.6015% |

Swap fee 0.10% and slippage 0.05% per side in every row. The table shows why priority fee settings that look tiny in SOL can dominate the economics of small grid fills.

## 6. Inventory shift: why beating fees is not the same as beating hold

A grid converts base into quote as price rises and quote into base as price falls. If price leaves the range upward, the grid has sold its base and misses further gains; if price leaves downward, it holds base bought at higher levels. Compare the grid with simply holding the starting inventory at the end price:

```
grid_value = base_end × end_price + quote_end
hold_value = base_start × end_price + quote_start
inventory effect = grid_value − hold_value
```

Round-trip profits can be positive while the inventory effect is negative. That is why a useful check is the minimum number of completed round trips whose net profit covers the inventory gap against hold, plus any costs.

## 7. A checklist before running a grid

1. Estimate realized swap fee and slippage per side for the pair and order size.
2. Add base and priority fees per transaction, converted to a percentage of the value per fill.
3. Compute the break-even step and confirm the smallest step in your grid (top of the range for arithmetic) is comfortably wider.
4. Check what happens if slippage or priority fees double.
5. Decide what happens if price leaves the range, and compare against hold.
6. Run the configuration on paper with live prices before signing live transactions.

## 8. Try the math and test on paper

The [grid fee break-even calculator](../tools/grid-fee-breakeven-calculator.html) computes arithmetic and geometric levels, break-even step, net profit per round trip, and a grid-vs-hold comparison from your own inputs. For formulas in one place, see the [grid and perps formula cheat sheet](../tools/grid-and-perps-formula-cheat-sheet.html).

To see how a spacing choice behaves against live Solana prices without risking funds, OpenGrid offers free Solana paper trading grid bots that route through Jupiter when run live, with private keys kept in the user's own AWS Policy Signer ([opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)).

## 9. Limits of this math

- It assumes fills happen at grid levels; real execution can fill at slightly different prices.
- It does not predict how often price oscillates, which determines how many round trips occur.
- Fee schedules and priority fee markets change; re-check inputs before relying on them.
- It ignores taxes and any one-off account rent deposits.

## Related references

- [How a Solana grid bot works](02-how-a-solana-grid-bot-works.html)
- [Grid spacing, rungs, and batch settlement on Solana](13-grid-spacing-rungs-and-batch-settlement-on-solana.html)
- [SOL/USDC grid trading bot spacing guide](100-sol-usdc-grid-trading-bot-spacing-strategy-solana.html)
- [Grid spacing and profit simulator](../tools/grid-spacing-profit-calculator.html)

For automated Solana strategies that send many swaps through DEX execution, OpenGrid also offers a non-custodial Solana volume bot that runs live atomic buy-and-sell cycles from the user's own wallet: [opengrid.us/volume-bot](https://opengrid.us/volume-bot).

## Frequently Asked Questions

### How do I calculate the break-even grid step on Solana?

Add the round-trip costs as a percentage of the value per fill: twice the swap fee, twice the expected slippage or price impact, and twice the base plus priority fee per transaction divided by the value per fill. A grid step wider than that total clears costs on a completed buy-and-sell round trip.

### Why do small grid fills lose more to priority fees?

Solana base and priority fees are fixed per transaction, so as a percentage of trade value they are much larger for a $10 fill than for a $1,000 fill. In the worked example, fixed network costs raise the break-even step by about 0.25 percentage points for a $10 fill compared with a $1,000 fill.

### Is geometric or arithmetic spacing better after fees?

Neither is always better. Geometric spacing keeps the percentage step constant, while arithmetic spacing has a smaller percentage step near the top of the range. Check the smallest percentage step in the grid against the break-even step.

### Can a grid be profitable per round trip but still trail buy-and-hold?

Yes. Round trips can clear costs while inventory shift works against the grid, for example when price leaves the range upward after the grid sold its base. Compare the grid value with the starting inventory held to the same end price.

### Are the numbers on this page trading results?

No. Every figure is formula-based worked math on illustrative inputs. It is not a backtest and does not predict fills, fees, or returns.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*

## Related guides

- [Solana volume bot: custodial Telegram bots vs non-custodial atomic cycles, fees, Jito tips, and slippage](135-solana-volume-bot-atomic-cycles-custodial-vs-non-custodial-fees-slippage.html)
