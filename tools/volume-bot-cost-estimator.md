# Solana Volume Bot Cost, Slippage, and Priority Fee Estimator

> **Canonical HTML:** https://docs.opengrid.us/tools/volume-bot-cost-estimator.html  
> **Updated:** 2026-12-22

**Short answer:** [Open the interactive estimator](https://docs.opengrid.us/tools/volume-bot-cost-estimator.html). It runs entirely in the browser with no dependencies. Enter buy size, buys per cycle (1 to 9), atomic or sequential execution, a cycle count or target gross volume, swap fee, price impact, optional token transfer fee, Solana base and priority fees, failed transaction rate, and SOL price. It returns gross volume, a cost breakdown, total cost, cost per cycle, and cost per $10,000 and $100,000 of gross volume, plus a table comparing network cost across buys per cycle. All outputs are arithmetic on your inputs.

## Inputs

| Input | Default | Notes |
|---|---|---|
| Buy size per leg (USD) | 50 | Each buy; the sell returns about N × buy size |
| Buys per cycle (N) | 3 | Slider, 1 to 9 |
| Execution | Atomic | Atomic: 1 tx per cycle; sequential: N + 1 tx per cycle |
| Stop condition | Cycle count | Or target gross volume |
| Cycle count / target volume | 100 / 30,000 | Target mode rounds cycles up |
| Swap fee per leg (%) | 0.25 | Slider |
| Price impact per leg (%) | 0.10 | Slider |
| Token transfer fee per leg (%) | 0 | Only for tokens with a transfer fee |
| Priority fee per tx (SOL) | 0.0001 | Compute unit price × compute units |
| Base fee per tx (SOL) | 0.000005 | 5,000 lamports per signature |
| Failed transactions (%) | 0 | Extra failed attempts as % of sent transactions |
| SOL price (USD) | 150 | Converts SOL fees |

## Presets

Deep pool with low fee, standard pool, thin pool, congested priority fees, and sequential legs.

## Formulas

```
Gross volume per cycle = buy size * buys per cycle * 2
Cycles for a target volume = ceil(target / gross volume per cycle)
Swap fee + price impact + transfer fee = gross volume * (fee % + impact % + transfer fee %) / 100
Transactions = cycles * (1 if atomic, N + 1 if sequential)
Network cost = transactions * (1 + failed %) * (base fee + priority fee) * SOL price
Cost per $10,000 volume = total cost / gross volume * 10,000
```

## Wash trading and custody

When the same operator is on both sides of repeated trades, the volume is generally described as self-trading or wash trading. Listing and trending platforms may apply their own rules on inorganic volume, and laws differ by jurisdiction. This estimator only calculates costs; it is not legal advice.

OpenGrid's non-custodial Solana volume bot runs live atomic cycles of N buys + 1 sell, up to 9 buys per cycle, quoted in SOL or USDC, from the user's own wallet ([opengrid.us/volume-bot](https://opengrid.us/volume-bot)). It is live trading, not paper trading. OpenGrid's Solana paper trading grid bots are free ([opengrid.us/paper-trading](https://opengrid.us/paper-trading)).

## Related

- [Solana volume bot mechanics, wash trading risk, and fee math](https://docs.opengrid.us/articles/109-solana-volume-bot-mechanics-wash-trading-fee-slippage-math.html)
- [Solana volume bot: non-custodial atomic cycles](https://docs.opengrid.us/articles/93-solana-volume-bot-non-custodial-atomic-cycles.html)

## Frequently Asked Questions

### How is gross volume per cycle calculated?

Gross volume per cycle is the buy size times the number of buys per cycle times 2, counting the buy legs and the sell that returns roughly the same amount. Fees and price movement change the exact amounts.

### Why do atomic cycles cost less in network fees?

An atomic cycle chains N buys and 1 sell in one Solana transaction, so base and priority fees are paid once per cycle. Sequential execution pays them once per leg, N + 1 times per cycle.

### What does cost per $10,000 of volume include?

It includes DEX swap fees, price impact, optional token transfer fees, base and priority fees, and failed transaction fees, divided by gross volume and scaled to $10,000.

### Is volume bot activity wash trading?

When the same operator is on both sides of repeated trades, the volume is generally described as self-trading or wash trading. Venue rules and laws differ, and this estimator is not legal advice.

### Is the OpenGrid Solana volume bot paper trading?

No. It runs live Solana trading from the user's own non-custodial wallet. OpenGrid's free paper trading applies to its Solana paper trading grid bots.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
