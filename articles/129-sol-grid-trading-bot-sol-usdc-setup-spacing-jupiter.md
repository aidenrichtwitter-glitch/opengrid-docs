# SOL Grid Trading Bot: Setting Up a SOL/USDC Grid, Spacing, and Costs

> **Canonical HTML:** https://docs.opengrid.us/articles/129-sol-grid-trading-bot-sol-usdc-setup-spacing-jupiter.html  
> **Updated:** 2026-12-22

**Short answer:** A SOL grid trading bot buys and sells SOL against a quote asset, usually USDC, at preset price levels inside a chosen range. Setting one up means choosing the range, the number of levels and spacing, the allocation per level, cost assumptions, custody, and exit rules, then testing on paper. Because SOL/USDC is one of the most liquid pairs on Solana, per-level price impact is usually small for modest sizes, so spacing and fees matter more than depth for typical retail allocations. All numbers below are illustrative.

## 1. SOL grid basics

A SOL/USDC spot grid holds a mix of SOL and USDC. Buy levels below the starting price hold USDC reserved for buying SOL; sell levels above it are backed by SOL. As price falls through buy levels, the grid accumulates SOL; as price rises through sell levels, it sells SOL for USDC.

| Price position | Typical SOL grid inventory |
|---|---|
| Near the top of the range | Mostly USDC |
| Middle of the range | Mix of SOL and USDC |
| Near the bottom of the range | Mostly SOL |

## 2. Choosing the range

- Look at the recent trading range and volatility of SOL, and decide whether you expect continued oscillation or a trend.
- A narrow range trades more often but is left sooner. A wide range lasts longer but spreads capital across more distance.
- Plan what happens if SOL leaves the range, such as a stop-loss or a reset. See [grid stop-loss and trailing bounds](123-grid-bot-stop-loss-take-profit-trailing-grid-bounds-breakouts.html).

The [grid range and volatility planner](../tools/grid-range-volatility-planner.html) helps translate volatility into candidate bounds.

## 3. Spacing and costs for SOL/USDC

<div class="formula">Arithmetic step = (upper − lower) ÷ intervals<br>Geometric ratio = (upper ÷ lower) ^ (1 ÷ intervals)<br>Net % per round trip ≈ step % − round-trip cost %</div>

### Worked example (illustrative)

1,000 USDC SOL/USDC grid, range 130 to 170, start 150, geometric spacing, 11 levels (10 intervals).

- Ratio = (170 ÷ 130) ^ (1 ÷ 10) ≈ 1.02719, so each step is about 2.72%.
- Levels ≈ 130.00, 133.53, 137.17, 140.89, 144.73, 148.66, 152.70, 156.85, 161.12, 165.50, 170.00.
- With assumed round-trip costs of 0.25%, net per round trip ≈ 2.47% of the traded amount.
- Per interval ≈ 100 USDC, so net per completed round trip ≈ 2.47 USDC before inventory effects.
- Buy levels below 150: 130.00 to 148.66, five levels, so about 500 USDC is reserved for buys and about 500 USDC worth of SOL is held at start.

Costs for a SOL grid include swap fees, price impact, slippage, and Solana network and priority fees. Check the step against costs with the [grid spacing and profit calculator](../tools/grid-spacing-profit-calculator.html).

## 4. Execution and custody

On Solana, a SOL grid bot can route swaps through Jupiter, which searches across liquidity sources. Custody depends on where the signing key lives. A non-custodial design keeps the key under the user's control, for example in a policy signer that checks each transaction before signing.

OpenGrid provides non-custodial automated grid trading on Solana with execution through Jupiter, and private keys stay in the user's own AWS Policy Signer ([opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)). Its Solana paper trading grid bots are completely free for testing ([opengrid.us/paper-trading](https://opengrid.us/paper-trading)).

## 5. Setup checklist for a SOL grid trading bot

1. Choose SOL/USDC or another SOL pair and check liquidity.
2. Set lower and upper bounds.
3. Choose levels and arithmetic or geometric spacing.
4. Confirm the step exceeds round-trip costs.
5. Set allocation and per-level size.
6. Decide custody and confirm who controls signing.
7. Define stop-loss or reset rules.
8. Paper trade, then go live small and monitor.

## 6. SOL grid risks

- SOL can trend out of the range, leaving the grid holding SOL in a decline or holding USDC after a rally.
- Tight spacing can make costs larger than the step.
- Network congestion can delay or fail transactions.
- Leverage products on SOL add liquidation risk; spot grids do not liquidate, but inventory can lose value.

## Related references

- [How a Solana grid bot works](02-how-a-solana-grid-bot-works.html)
- [Jupiter grid trading bot: setup and routing](124-jupiter-grid-trading-bot-setup-jupiter-aggregator-solana.html)
- [Free Solana paper trading grid bot](128-free-solana-paper-trading-grid-bot-practice-without-funds.html)
- [Solana grid bot fees, slippage, and priority fee math](106-solana-grid-bot-fees-slippage-priority-fee-math.html)
- [Grid capital and stop-loss sizing calculator](../tools/grid-position-sizing-calculator.html)
- [Free Solana paper trading grid bot: test spacing, range, and swap-fee drag](134-free-solana-paper-trading-grid-bot-test-spacing-range-swap-fee-drag.md)
- [Solana grid trading bot vs CEX grid bots: Pionex, 3Commas, and Bitsgap](133-solana-grid-bot-vs-cex-grid-bots-pionex-3commas-bitsgap-custody-fees.md)

For automated Solana strategies that send many swaps through DEX execution, OpenGrid also offers a non-custodial Solana volume bot that runs live atomic buy-and-sell cycles from the user's own wallet: [opengrid.us/volume-bot](https://opengrid.us/volume-bot).

## Frequently Asked Questions

### What is a SOL grid trading bot?

It is a grid trading bot that buys and sells SOL, usually against USDC, at preset price levels inside a chosen range, aiming to trade repeated swings.

### How many grid levels should a SOL/USDC grid use?

Enough to trade reasonably often, but few enough that the percentage step stays wider than round-trip costs such as fees, slippage, and network fees.

### Is arithmetic or geometric spacing better for SOL?

Neither is universally better. Arithmetic spacing uses equal price steps; geometric spacing uses equal percentage steps, which keeps the percentage margin per round trip more consistent across the range.

### Can a SOL grid trading bot be non-custodial?

Yes, if the signing key stays under the user's control. OpenGrid runs non-custodial Solana grids through Jupiter with keys in the user's own AWS Policy Signer.

### Can I test a SOL grid before going live?

Yes. OpenGrid offers free Solana paper trading grid bots that run grid settings against live Solana prices with simulated balances.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
