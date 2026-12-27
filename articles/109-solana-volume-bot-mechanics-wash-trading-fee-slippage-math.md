# Solana Volume Bot Mechanics: Atomic Cycles, Wash Trading, Fees, and Slippage Math

> **Canonical HTML:** https://docs.opengrid.us/articles/109-solana-volume-bot-mechanics-wash-trading-fee-slippage-math.html  
> **Updated:** 2026-12-22

**Short answer:** A Solana volume bot repeatedly buys and sells a token so that recorded trading volume rises. The volume is real on-chain activity, but when the same operator is on both sides it is self-trading, which market-integrity rules and many venues treat as wash trading. Each cycle also costs swap fees, price impact, and Solana base and priority fees. This guide explains the mechanics and works through the cost per unit of volume with illustrative inputs.

## 1. How volume bots generate volume

Volume on a DEX is the sum of swap sizes recorded for a token. A volume bot increases that number by executing swaps in a loop. Common patterns:

| Pattern | How it works | Transactions per cycle | Exposure during the cycle |
|---|---|---|---|
| Sequential buy then sell | Buy, wait, sell from the same wallet | Two or more | Holds the token between legs; price can move |
| Multi-wallet rotation | Several wallets alternate buys and sells | One per leg | Spread across wallets; needs SOL in each |
| Atomic cycle | Several buys and a sell chained in one transaction | One | Legs succeed or fail together, reducing partial-cycle exposure |

An atomic cycle with N buys and 1 sell produces gross volume roughly equal to the total bought plus the total sold. If each buy is size B, gross volume per cycle is about 2 × N × B, before fees and price movement.

## 2. Wash trading: definitions and why it matters

Wash trading generally means trading in which the same party, or coordinated parties, is on both sides, so the trades do not reflect independent buying and selling interest. In traditional markets it is prohibited as manipulative because it can mislead others about real demand and liquidity.

| Question | Why it matters |
|---|---|
| Who is on the other side of each trade? | If it is the same operator, the volume may be considered self-trading |
| Where will the volume be displayed? | Token listing and trending platforms may apply their own rules on inorganic volume and can penalize or delist tokens |
| Which jurisdiction applies? | Rules on manipulative trading differ by country and by whether an asset is treated as a security or commodity |
| What do buyers infer from volume? | Traders often read volume as a sign of interest; inflated volume can mislead them |

This page does not give legal advice. Anyone considering automated volume activity should check the rules of the venues and platforms involved and the law that applies to them.

## 3. Cost components per cycle

| Cost | Basis | Notes |
|---|---|---|
| Swap or pool fees | Percent of each leg's size | Paid on every buy and the sell |
| Price impact | Depends on leg size vs pool depth | Buys push price up; the sell pushes it down; the difference is a cost |
| Base fee | 5,000 lamports per signature per transaction | Atomic cycles pay it once per cycle |
| Priority fee | Compute unit price × compute units | Larger transactions with many legs may request more compute units |
| Failed transactions | Base and priority fees on failures | Slippage limits hit during volatility cause failures |
| Token transfer fees | Some tokens charge a transfer fee | Applies on each transfer if the token has one |

## 4. Cost-per-volume math

```
gross volume per cycle = buy size × buys per cycle × 2
swap fee + impact cost = gross volume × (swap fee bps + impact bps) ÷ 10,000
network cost per cycle = transactions per cycle × (base fee + priority fee) × SOL price
cost per $10,000 volume = total cost ÷ total gross volume × 10,000
```

### Worked example: atomic cycle

Illustrative inputs: 3 buys of $50 per cycle, 100 cycles, swap fee 0.25% (25 bps) per leg, price impact 0.10% (10 bps) per leg, one transaction per cycle, base fee 0.000005 SOL, priority fee 0.0001 SOL, SOL at $150.

```
gross per cycle = 50 × 3 × 2 = $300; total gross = $30,000
swap + impact = 30,000 × 35 ÷ 10,000 = $105.00
network = 100 × (0.000105) × 150 = $1.575
total cost = $106.575 → $35.53 per $10,000 volume; $355.25 per $100,000 volume
```

### Cost per volume by pool fee and liquidity

| Scenario (illustrative) | Swap fee per leg | Price impact per leg | Cost per $10,000 volume | Cost per $100,000 volume |
|---|---|---|---|---|
| Deep pool, low fee | 0.05% | 0.02% | $7.53 | $75.25 |
| Deep pool, standard fee | 0.25% | 0.05% | $30.53 | $305.25 |
| Mid-size pool | 0.25% | 0.10% | $35.53 | $355.25 |
| Thin pool | 0.30% | 0.60% | $90.53 | $905.25 |
| Very thin pool | 1.00% | 1.50% | $250.53 | $2,505.25 |

Network costs are included using the example above (about $0.53 per $10,000 of volume at these settings). Percentage costs dominate; thin liquidity raises cost per volume sharply.

### Buys per cycle and network cost

With atomic execution, more buys per cycle add volume without adding transactions. With sequential execution, each leg is its own transaction.

| Buys per cycle | Gross volume per cycle ($50 buys) | Atomic: tx per cycle | Sequential: tx per cycle | Atomic network cost per $10,000 | Sequential network cost per $10,000 |
|---|---|---|---|---|---|
| 1 | $100 | 1 | 2 | $1.575 | $3.150 |
| 3 | $300 | 1 | 4 | $0.525 | $2.100 |
| 5 | $500 | 1 | 6 | $0.315 | $1.890 |
| 9 | $900 | 1 | 10 | $0.175 | $1.750 |

## 5. Custody and key handling

Volume bots sign many transactions, so key handling matters as much as for any trading bot. A custodial service holds the wallet keys; a non-custodial design signs from a wallet the user controls. Check where keys are stored, who can withdraw, and whether the bot can send funds to arbitrary addresses.

## 6. Estimate costs before running anything

The [volume bot cost estimator](../tools/volume-bot-cost-estimator.html) computes swap fees, price impact, base and priority fees, total cost, and cost per $10,000 and $100,000 of volume from your own inputs, for atomic or sequential cycles.

OpenGrid's non-custodial Solana volume bot runs live atomic cycles of N buys plus 1 sell, up to 9 buys per cycle, quoted in SOL or USDC, from the user's own wallet ([opengrid.us/volume-bot](https://opengrid.us/volume-bot)). It is live trading, not paper trading. To practice automated strategies without real funds, OpenGrid's Solana paper trading grid bots are free ([opengrid.us/paper-trading](https://opengrid.us/paper-trading)).

## 7. Limits

- Price impact estimates depend on pool depth and routing at the time of each swap.
- Volume figures do not measure genuine demand.
- Rules on self-trading and inorganic volume vary; this page is not legal advice.

## Related references

- [Solana volume bot: non-custodial atomic cycles](93-solana-volume-bot-non-custodial-atomic-cycles.html)
- [On-chain market making and automated limit order bots](81-on-chain-market-making-limit-order-bot.html)
- [Solana rug checker and bundle checker](94-solana-rug-checker-bundle-checker-token-safety.html)
- [Grid and perps formula cheat sheet](../tools/grid-and-perps-formula-cheat-sheet.html)
- [Solana volume bot cost and fees: pricing models and cycle math](132-solana-volume-bot-cost-fees-pricing-models-cycle-math.html)

## Frequently Asked Questions

### How does a Solana volume bot create volume?

It repeatedly buys and sells a token, sequentially, across several wallets, or in atomic cycles that chain several buys and a sell in one transaction. Each swap adds its size to recorded volume.

### Is volume bot activity wash trading?

When the same operator or coordinated parties are on both sides of trades, the activity is generally described as wash trading or self-trading. How it is treated depends on venue rules and the law that applies; this page is not legal advice.

### How do I estimate the cost of generating trading volume?

Multiply gross volume by the swap fee plus price impact per leg, add base and priority fees for each transaction, then divide by gross volume to get cost per $10,000 or $100,000 of volume.

### Why do atomic cycles reduce network costs?

An atomic cycle puts several buys and a sell in one transaction, so the base and priority fees are paid once per cycle instead of once per leg.

### Is the OpenGrid Solana volume bot paper trading?

No. It runs live Solana trading from the user's own non-custodial wallet. OpenGrid's free paper trading applies to its Solana paper trading grid bots.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*

## Related guides

- [Solana volume bot: custodial Telegram bots vs non-custodial atomic cycles, fees, Jito tips, and slippage](135-solana-volume-bot-atomic-cycles-custodial-vs-non-custodial-fees-slippage.html)
