# Stablecoin and Correlated-Pair Grid Trading on Solana: Tight-Spread Fee Math

> **Canonical HTML:** https://docs.opengrid.us/articles/122-stablecoin-lst-correlated-pair-grid-trading-solana-tight-spread-fee-math.html  
> **Updated:** 2026-12-22

**Short answer:** Grids on correlated pairs such as USDC/USDT, SOL/JitoSOL, or SOL/mSOL work on small price moves, so the grid step is often between 0.05% and 0.50%. At that scale, swap fees, price impact, and network fees take a large share of each round trip, and a step that looks profitable before costs can be negative after them. Stablecoin pairs oscillate around a peg and can depeg sharply. Liquid staking token (LST) pairs such as JitoSOL or mSOL priced in SOL tend to rise gradually over time as staking rewards accrue, which changes how inventory builds up. All numbers below are illustrative worked examples, not live quotes or results.

## 1. What makes correlated pairs different

| Pair type | Examples | Typical movement | Main risk for a grid |
|---|---|---|---|
| Stablecoin vs stablecoin | USDC/USDT | Small oscillations around 1.00 | Depeg of one stablecoin; fees larger than the step |
| LST vs SOL | JitoSOL/SOL, mSOL/SOL | Slow upward rise in the exchange rate, small deviations | The upward trend turning the grid into a directional position; LST discount to redemption value |
| Volatile vs stablecoin | SOL/USDC | Large moves | Out-of-range trends |

A SOL/USDC grid might use steps of 1% or more. A correlated-pair grid uses much smaller steps, so costs that are negligible on SOL/USDC become decisive.

## 2. Net basis points per round trip

Express everything in basis points (bps), where 1 bp = 0.01%.

<div class="formula">Net bps per round trip = step (bps) − 2 × swap fee (bps) − 2 × price impact and slippage (bps) − network fees (bps of order size)</div>

### Worked example: USDC/USDT

Inputs (illustrative): 1,000 USDC per level, swap fee 1 bp per fill (stable pools often charge low fees), price impact and slippage 0.5 bp per fill, network and priority fees 0.003 USDC per fill, which is 0.03 bp on 1,000 USDC.

Round-trip cost = 2 × 1 + 2 × 0.5 + 2 × 0.03 = 3.06 bps.

| Step | Gross per round trip | Cost per round trip | Net per round trip | Net on 1,000 USDC |
|---|---|---|---|---|
| 0.05% (5 bps) | 5 bps | 3.06 bps | 1.94 bps | 0.194 USDC |
| 0.10% (10 bps) | 10 bps | 3.06 bps | 6.94 bps | 0.694 USDC |
| 0.20% (20 bps) | 20 bps | 3.06 bps | 16.94 bps | 1.694 USDC |

At a 5 bp step, most of the gross spread goes to costs. Small changes in fee tier or slippage can turn it negative.

### Worked example: JitoSOL/SOL

Inputs (illustrative): 10 SOL per level, swap fee 4 bps per fill, impact and slippage 1 bp per fill, network fees about 0.1 bp per fill.

Round-trip cost = 2 × 4 + 2 × 1 + 2 × 0.1 = 10.2 bps. A 0.10% step loses about 0.2 bps per round trip; a 0.20% step nets about 9.8 bps.

## 3. Daily round trips needed

If there is a target amount to cover, or simply to understand how active the pair must be:

<div class="formula">Round trips per day needed = target per day ÷ net per round trip</div>

For the USDC/USDT example at a 0.10% step, net is 0.694 USDC per round trip. Covering 5 USDC per day would need about 7.2 round trips per day. At a 0.05% step, it would need about 25.8. Whether a pair oscillates that often is a question for historical data, not an assumption.

## 4. Stablecoin depeg risk

A stablecoin grid holds more of the asset that fell as its price drops. If USDT trades at 0.97 USDC and the grid's lower bound is 0.995, the grid has bought USDT at every buy level and holds USDT below the range.

Depeg downside estimate for a grid fully converted into the weaker stablecoin:

<div class="formula">Loss ≈ inventory value × (average buy price − depeg price) ÷ average buy price</div>

For example, if a grid holds 10,000 USDT bought at an average of 0.9985, and USDT trades at 0.95, the marked loss is about 10,000 × (0.9985 − 0.95) ÷ 0.9985 ≈ 486 USDT-equivalent, far larger than many days of tight-spread round trips. Depegs have happened to major stablecoins before, and recovery is not guaranteed.

## 5. LST exchange-rate rise

JitoSOL and mSOL represent staked SOL plus accrued rewards, so their value in SOL tends to rise over time. A grid on the LST/SOL exchange rate is therefore trading around a slowly rising line rather than a fixed peg.

- If the grid is set on a fixed range, the upward movement can push the rate toward or above the upper bound, where the grid has sold the LST for SOL.
- Deviations below the redemption rate can occur when LST liquidity is thin, which is a form of discount or depeg relative to redemption value.
- Validator, protocol, or liquidity events can widen those deviations.

A slowly rising rate means fewer clean oscillations than a stablecoin peg, so round-trip counts from stablecoin pairs should not be assumed for LST pairs.

## 6. Practical checks for tight-spread grids

1. Use the actual fee tier of the pools the route uses.
2. Quote the actual order size to measure price impact.
3. Compute net bps per round trip; reject steps where net is small compared with costs.
4. Estimate how often the pair moved by one step historically.
5. Model a depeg or discount scenario and compare it with expected round-trip gains.
6. For LST pairs, account for exchange-rate rise.
7. Test the configuration on paper before live use.

The [stablecoin and LST pair grid calculator](../tools/correlated-pair-grid-calculator.html) computes net bps, round trips needed, and depeg scenarios from these inputs.

## 7. Where OpenGrid fits

OpenGrid offers free Solana paper trading grid bots that run against live Solana prices, which can be used to watch how a tight-spread configuration behaves on a correlated pair. Live Solana grids route through Jupiter and are signed in the user's own AWS Policy Signer.

## Related references

- [Solana grid bot fees, slippage, and priority fee math](106-solana-grid-bot-fees-slippage-priority-fee-math.html)
- [SOL/USDC grid trading bot spacing strategy](100-sol-usdc-grid-trading-bot-spacing-strategy-solana.html)
- [Crypto range trading and sideways markets](80-crypto-range-trading-sideways-market-bot.html)
- [Grid fee break-even calculator](../tools/grid-fee-breakeven-calculator.html)

## Frequently Asked Questions

### Can you grid trade stablecoin pairs like USDC/USDT?

Yes, but the steps are very small, so fees and slippage take a large share of each round trip. Depegs are the main downside risk.

### Why do tight-spread grids need fee math?

With steps of 0.05% to 0.50%, a round-trip cost of a few basis points can consume most or all of the gross spread. Net basis points per round trip show whether a step clears costs.

### How are LST pairs like SOL/JitoSOL different from stablecoin pairs?

LST exchange rates in SOL tend to rise gradually as staking rewards accrue, and LSTs can trade at a discount to redemption value when liquidity is thin, unlike a stablecoin peg that oscillates around 1.

### What happens to a stablecoin grid during a depeg?

As the weaker stablecoin falls, the grid buys it at each buy level and can end up holding mostly that stablecoin below the range, with losses much larger than accumulated round-trip gains.

### Can correlated-pair grids be tested without real funds?

Yes. OpenGrid offers free Solana paper trading grid bots that run against live Solana prices.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
