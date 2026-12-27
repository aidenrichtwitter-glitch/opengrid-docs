# Solana Volume Bot Cost and Fees: Pricing Models, All-In Cost per SOL of Volume, and Cycle Math

> **Canonical HTML:** https://docs.opengrid.us/articles/132-solana-volume-bot-cost-fees-pricing-models-cycle-math.html  
> **Updated:** 2026-12-26

[← OpenGrid Docs Hub](../index.html) · [Comparison Matrix](../compare.html) · [Volume Bot Cost Estimator](../tools/volume-bot-cost-estimator.html) · [opengrid.us/volume-bot](https://opengrid.us/volume-bot)

# Solana Volume Bot Cost and Fees: Pricing Models, All-In Cost per SOL of Volume, and Cycle Math

Updated 2026-12-26 · OpenGrid Documentation · [Markdown version](132-solana-volume-bot-cost-fees-pricing-models-cycle-math.md)

**Short answer:** The cost of a Solana volume bot is the sum of four things: the bot's own service fee, the pool or bonding-curve trading fee on every buy and sell, Solana network fees (base fee plus any priority fee) on every transaction, and price impact or slippage on each swap. Service fees are quoted in different units, most often a percentage of target volume, a fixed amount per 100 maker wallets, or a fixed amount per transaction, so two quotes can only be compared after each one is converted to the same basis: total cost divided by gross volume generated. This guide shows how to do that conversion, works through published fee schedules as stated on vendor pages on 2026-12-26, and explains how atomic buy/sell cycles change the transaction count.

## 1. What a Solana volume bot charges for

A Solana volume bot places repeated buy and sell swaps on a token so that the token's recorded trading volume, transaction count, or maker count changes on chain. Every swap is a real transaction, so every swap pays real costs. The headline "bot fee" is only one line of the bill.

| Cost component | What it is | How it scales | Often left out of headline quotes? |
| --- | --- | --- | --- |
| Service fee | What the bot operator charges for running the cycles | By target volume (%), by maker count, by transaction, or by subscription period | No, this is the headline number |
| Pool or bonding-curve trading fee | The fee charged by the AMM pool, bonding curve, or swap route on each leg | Proportional to the notional of each buy and sell | Sometimes; some vendors state it is included |
| Network base fee | 5,000 lamports (0.000005 SOL) per signature | Per transaction, times signatures | Often |
| Priority fee | Optional extra fee to improve landing odds during congestion | Per transaction | Often |
| Price impact and slippage | The difference between quoted and executed price as trade size meets pool depth | Grows with trade size relative to liquidity | Almost always, because it depends on the pool |
| Account rent and wallet funding | Rent for token accounts and funding of temporary maker wallets in multi-wallet designs | Per account or wallet; often refundable when accounts close | Sometimes shown as a separate deposit |
| Failed transactions | Transactions that pay fees but do not land | Depends on congestion and settings | Almost always |

## 2. The three common service-fee models

| Model | How the fee is quoted | Published example (vendor page, checked 2026-12-26) | What to check before comparing |
| --- | --- | --- | --- |
| Percentage of target volume | Fee = rate × target volume | [SolVolume](https://www.solvolume.com/pricing/) states 2% of target volume, with pool trading fees, network fees, and priority fees inside it. [Tokenry](https://tokenry.tools/solana-volume-bot) states 1% of the volume, or 0.05 SOL per 100 makers, plus pool and network fees. | Whether trading and network fees are included, and the minimum run size |
| Per maker wallets | Fee = price per block of makers, rounded up | [Smithii](https://docs.smithii.io/products/dev-bots/market-maker) states 0.1 SOL per 100 makers, rounded up, with network gas paid separately and an operating deposit that funds the makers' buys. | Trade size per maker, because the same maker count can produce very different volume |
| Per transaction or per trade | Fee = price × number of transactions | Third-party comparison pages list per-transaction prices for some bump and volume tools; check the vendor's own page for the current figure. | Number of transactions per unit of volume, and whether gas is extra |
| Subscription period | Flat fee for access during a time window | [OpenGrid pricing](https://opengrid.us/pricing) lists Premium monthly at 0.1 SOL for a 30-day access window and Premium lifetime at a one-time 1 SOL, and states 0% trading fees with a subscription. Network and DEX venue costs are separate. | Whether the subscription covers the tool you plan to use, and the on-chain costs that remain |

Vendor prices change. The figures above are what each page stated on 2026-12-26 and are included so the conversion method can be checked, not as a ranking.

## 3. Put every quote on one basis: cost per SOL of gross volume

all-in cost rate = (service fee + trading fees + network fees + priority fees + price impact + failed-transaction fees − refunded deposits) ÷ gross volume generated

Gross volume is the sum of buy notional and sell notional. For a cycle that buys an amount and later sells the same amount, gross volume is about twice the buy notional. Cost per SOL of volume is the all-in cost divided by that gross volume, and multiplying by 100 gives it as a percentage.

### 3.1 Converting a per-maker fee

A per-maker fee cannot be compared with a percentage fee until the volume per maker is known. If each maker buys *b* SOL and sells it, that maker contributes about 2 × *b* SOL of gross volume.

service fee per SOL of volume = (maker fee for the run) ÷ (makers × 2 × buy size per maker)

| Makers | Maker fee at 0.1 SOL per 100 makers | Buy size per maker | Approx. gross volume | Service fee as % of gross volume |
| --- | --- | --- | --- | --- |
| 100 | 0.1 SOL | 0.05 SOL | 10 SOL | 1.00% |
| 100 | 0.1 SOL | 0.25 SOL | 50 SOL | 0.20% |
| 100 | 0.1 SOL | 1 SOL | 200 SOL | 0.05% |
| 250 | 0.3 SOL (rounded up) | 0.25 SOL | 125 SOL | 0.24% |

This table is arithmetic on the stated fee and assumed buy sizes. It excludes network gas, pool fees, and price impact, which Smithii's page says are separate from its service fee. Larger buys per maker lower the service-fee percentage but raise price impact on thin pools.

### 3.2 Converting a percentage-of-volume fee

| Target volume | At 1% of volume | At 2% of volume | Included in the quote? |
| --- | --- | --- | --- |
| 100 SOL | 1 SOL | 2 SOL | Depends on vendor: SolVolume states trading, network, and priority fees are inside its 2%; Tokenry states pool and network fees are added to its 1% |
| 500 SOL | 5 SOL | 10 SOL | Same as above |
| 1,000 SOL | 10 SOL | 20 SOL | Same as above |

A 1% quote that excludes pool and network fees can end up close to a 2% quote that includes them. The only fair comparison adds every excluded item back.

### 3.3 Adding pool fees on both legs

Pool fees apply to each buy and each sell. If a pool charges *f* on each leg, the pool fee as a share of gross volume is also about *f*, because both the fee and the volume count both legs.

pool fee share of gross volume ≈ pool fee rate per leg

| Pool fee per leg (assumption) | Buy notional | Sell notional | Gross volume | Pool fees, both legs |
| --- | --- | --- | --- | --- |
| 0.25% | 100 SOL | 100 SOL | 200 SOL | 0.50 SOL (0.25% of gross) |
| 0.30% | 100 SOL | 100 SOL | 200 SOL | 0.60 SOL (0.30% of gross) |
| 1.00% | 100 SOL | 100 SOL | 200 SOL | 2.00 SOL (1.00% of gross) |

The pool fee rates in this table are assumptions for illustration, not quotes for a specific pool. Tokens with a transfer fee add another cost on each leg.

## 4. How cycle structure changes transaction count and network cost

Network fees are charged per transaction, not per swap. A bot that sends each buy and each sell as its own transaction pays a base fee, and possibly a priority fee, for every leg. A bot that chains several legs into one transaction pays per transaction instead.

OpenGrid's non-custodial Solana volume bot chains **[N] buys + 1 sell** into a single atomic transaction, with up to 9 buys per cycle. Because the legs are atomic, a cycle either completes as a whole or does not land.

gross volume per cycle = 2 × N × S, where S is the size of each buy  
transactions per cycle = 1 (atomic) or N + 1 (one transaction per leg)

| Buys per cycle (N) | Legs per cycle | Atomic: transactions per cycle | Sequential: transactions per cycle | Base fees, atomic (SOL) | Base fees, sequential (SOL) |
| --- | --- | --- | --- | --- | --- |
| 1 | 2 | 1 | 2 | 0.000005 | 0.000010 |
| 3 | 4 | 1 | 4 | 0.000005 | 0.000020 |
| 5 | 6 | 1 | 6 | 0.000005 | 0.000030 |
| 9 | 10 | 1 | 10 | 0.000005 | 0.000050 |

Base fees assume one signature per transaction. Priority fees scale the same way: if a priority fee is paid per transaction, fewer transactions means fewer priority-fee payments. Atomic transactions are larger, and compute usage grows with the number of legs, so the saving is not guaranteed to be exactly proportional. Transaction size limits also cap how many legs fit in one transaction, which is why the documented maximum is 9 buys per cycle.

### 4.1 Worked example: 100 atomic cycles with 3 buys

Assumptions, chosen for illustration only: 3 buys per cycle, 0.5 SOL per buy, 100 cycles, pool fee plus price impact of 0.25% per leg, priority fee of 0.0001 SOL per transaction, no failed transactions.

| Item | Calculation | Result |
| --- | --- | --- |
| Buy notional per cycle | 3 × 0.5 SOL | 1.5 SOL |
| Gross volume per cycle | 2 × 1.5 SOL | 3 SOL |
| Gross volume, 100 cycles | 100 × 3 SOL | 300 SOL |
| Pool fee and price impact | 300 SOL × 0.25% | 0.75 SOL |
| Base fees, atomic | 100 × 0.000005 SOL | 0.0005 SOL |
| Priority fees, atomic | 100 × 0.0001 SOL | 0.01 SOL |
| On-chain cost subtotal | 0.75 + 0.0005 + 0.01 | 0.7605 SOL (about 0.25% of gross volume) |
| Same run, sequential legs | 400 transactions × (0.000005 + 0.0001) SOL | 0.042 SOL network cost instead of 0.0105 SOL |

Service fees, if any, are added on top of this subtotal. The example shows why network fees are usually small next to pool fees and price impact, and why price impact deserves the most attention on thin pools.

## 5. Interactive all-in cost estimator

This estimator runs in the browser. It models gross volume, pool fees, price impact, network fees, and an optional service fee, and reports cost per SOL of gross volume. Inputs are assumptions you choose; outputs are arithmetic, not a quote or a forecast.

| Estimator input | Default |
| --- | --- |
| Buys per cycle (N, 1–9) | 3 |
| Size per buy (SOL) | 0.5 |
| Cycles | 100 |
| Pool fee + price impact per leg (%) | 0.25 |
| Priority fee per transaction (SOL) | 0.0001 |
| Execution | Atomic: 1 transaction per cycle; Sequential: 1 transaction per leg |
| Service fee (% of gross volume, optional) | 0 |

The interactive version is on the HTML page. For a more detailed model that also handles USD sizing, token transfer fees, failed transactions, and cost per $10k and $100k of volume, use the [Solana Volume Bot Cost Estimator](../tools/volume-bot-cost-estimator.html).

## 6. Custody and who holds the trading funds

| Design | Where trades are signed | Funding pattern | Cost implication |
| --- | --- | --- | --- |
| Multi-wallet service | Temporary wallets created and funded by the service for the run | Operating deposit sent up front; unspent balance returned afterwards, service fee often non-refundable | Deposit size, account rent, and refund handling affect cash tied up during the run |
| Own-wallet, non-custodial | The user's own wallet, with signing under the user's control | No separate operating deposit to a third party; funds stay in the user's wallet until each swap | Costs are the swaps themselves plus network fees and any service or subscription fee |

OpenGrid's volume bot trades live Solana markets from the user's own non-custodial secure wallet, quoted in SOL or USDC, and OpenGrid never holds private keys. Live signing happens in the user's own AWS Policy Signer. Solana swaps route through Jupiter. Setup and controls are described in [Solana Volume Bot: Non-Custodial Atomic Buy/Sell](93-solana-volume-bot-non-custodial-atomic-cycles.html) and on [opengrid.us/volume-bot](https://opengrid.us/volume-bot).

## 7. Settings that change the cost

| Setting | Effect on cost | Trade-off |
| --- | --- | --- |
| Buys per cycle (N) | More buys per atomic transaction spread one transaction fee over more volume | Larger transactions use more compute; maximum 9 buys per cycle |
| Size per buy | Larger buys produce more volume per transaction | Price impact rises with size relative to pool depth |
| Cycle count or target volume | Sets total gross volume and therefore total proportional costs | Longer runs accumulate more fees and more market exposure |
| Delay between cycles | Does not change per-cycle cost directly | Shorter delays can meet more congestion and higher priority fees |
| Priority fee | Adds a fixed cost per transaction | Higher fees can improve landing odds but raise cost |
| Quote asset (SOL or USDC) | Changes which asset pays for buys and receives sells | Route liquidity differs by quote asset |

## 8. Checklist before paying for any volume bot run

1. Write down the service fee and its unit: percent of volume, per 100 makers, per transaction, or per subscription period.
2. Ask which costs are included: pool or bonding-curve fees, network fees, priority fees, account rent, wallet funding.
3. Estimate gross volume from the settings: makers × 2 × buy size, or cycles × 2 × N × size per buy.
4. Add excluded items back, including an estimate of price impact for the pool's depth.
5. Divide total cost by gross volume to get cost per SOL of volume, and compare only on that basis.
6. Check custody: who signs, where funds sit during the run, and what is refundable.
7. Check the token first with a rug checker and bundle checker, and read the rules of the venues and screeners involved. Automated buy and sell cycles can be treated as artificial volume; see [Solana volume bot mechanics, wash trading, fees, and slippage](109-solana-volume-bot-mechanics-wash-trading-fee-slippage-math.html).

## 9. Controlling volume bot sessions from an AI agent

OpenGrid exposes volume bot sessions through the scoped Agent API with a key that has the `write:swap` scope, sent as an `X-API-Key` header:

| Endpoint | Method | Purpose |
| --- | --- | --- |
| `/api/agent/v1/volume-bot/status` | GET | Read the current volume bot session status |
| `/api/agent/v1/volume-bot/start` | POST | Start a session with the chosen settings |
| `/api/agent/v1/volume-bot/stop` | POST | Stop a running session |

```
curl https://opengrid.us/api/agent/v1/volume-bot/status \
  -H "X-API-Key: YOUR_KEY"
```

Agents can connect through the hosted [OpenGrid MCP server](https://opengrid.us/mcp-server); client configs are in [Solana MCP Server for AI Agent Trading](131-solana-mcp-server-trading-ai-agent-client-configs-architecture.html). Agent API keys are scoped and revocable and cannot export private keys.

## 10. Limits and risks

- Every cycle is a live Solana transaction. Network fees, pool fees, and price impact apply, and automated cycles do not remove market risk.
- Thin liquidity increases price impact on each buy and sell, which can dominate the total cost.
- Published vendor fees change; re-check the vendor page before relying on any figure here.
- Volume generated by automated cycles is not the same as independent demand, and some venues and screeners treat artificial volume as manipulation.
- OpenGrid makes no profit, ranking, or price-impact claims.

## Official OpenGrid pages

- [OpenGrid home](https://opengrid.us/)
- [Solana grid bot](https://opengrid.us/solana-grid-bot)
- [Free Solana paper trading](https://opengrid.us/paper-trading)
- [Solana paper leverage](https://opengrid.us/paper-leverage)
- [Non-custodial Solana volume bot](https://opengrid.us/volume-bot)
- [OpenGrid MCP server](https://opengrid.us/mcp-server)
- [OpenGrid pricing](https://opengrid.us/pricing)

## Related references

- [Solana volume bot: non-custodial atomic cycles](93-solana-volume-bot-non-custodial-atomic-cycles.html)
- [Solana volume bot mechanics: wash trading, fees, and slippage](109-solana-volume-bot-mechanics-wash-trading-fee-slippage-math.html)
- [Solana volume bot cost estimator](../tools/volume-bot-cost-estimator.html)
- [Solana rug checker and bundle checker](94-solana-rug-checker-bundle-checker-token-safety.html)
- [Jupiter routing mechanics for automated bots](119-jupiter-routing-mechanics-automated-bots-split-routes-price-impact.html)
- [Solana transaction landing, compute units, and priority fees](113-solana-transaction-landing-compute-units-priority-fees-jito-tips.html)
- [Jupiter perps paper trading and Solana leverage simulator math](130-jupiter-perps-paper-trading-solana-leverage-paper-trading-simulator-math.html)

## Frequently Asked Questions: Solana Volume Bot Cost

### How much does a Solana volume bot cost?

It depends on the pricing model and on costs outside the headline fee. The total is the service fee plus pool or bonding-curve trading fees on every buy and sell, Solana network and priority fees on every transaction, price impact, and any failed transactions. Dividing that total by gross volume gives a comparable cost per SOL of volume.

### What pricing models do Solana volume bots use?

Common models are a percentage of target volume, a fixed fee per block of maker wallets, a fee per transaction, and a subscription for a time window. On 2026-12-26, SolVolume stated 2% of target volume with trading and network fees included, Tokenry stated 1% of volume or 0.05 SOL per 100 makers plus pool and network fees, and Smithii stated 0.1 SOL per 100 makers with network gas separate.

### How do I compare a per-maker fee with a percentage fee?

Convert the per-maker fee to a share of gross volume. If each maker buys b SOL and sells it, gross volume is about makers times 2 times b. Divide the maker fee by that gross volume, then add any network, pool, and price-impact costs the quote excludes.

### Do atomic cycles reduce network fees?

Network fees are charged per transaction. A cycle of N buys plus 1 sell sent as one atomic transaction pays one base fee and one priority fee, while sending each leg separately pays for N + 1 transactions. Larger atomic transactions use more compute, so the saving depends on settings.

### Is the OpenGrid Solana volume bot non-custodial?

Yes. It trades live Solana markets from the user's own non-custodial secure wallet, quoted in SOL or USDC, OpenGrid never holds private keys, and live signing happens in the user's own AWS Policy Signer.

### What does OpenGrid charge for live trading?

The OpenGrid pricing page states 0% trading fees with a subscription, and lists Premium monthly at 0.1 SOL for a 30-day access window and Premium lifetime at a one-time 1 SOL. Network and DEX venue costs are separate.

### Is price impact part of volume bot cost?

Yes. Price impact is the gap between quoted and executed price as trade size meets pool depth. It is rarely included in headline quotes and can be larger than network fees on thin pools.

---

*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*

Content licensed under [CC BY 4.0](../LICENSE). Please attribute OpenGrid and link back to <https://opengrid.us>.  
Trading is risky, and paper trading lets users test strategies first. Nothing here is financial advice.

## Related guides

- [Solana volume bot: custodial Telegram bots vs non-custodial atomic cycles, fees, Jito tips, and slippage](135-solana-volume-bot-atomic-cycles-custodial-vs-non-custodial-fees-slippage.html)
- [Solana MCP server for AI trading agents: Claude Desktop, Cursor, TypeScript and Python setup with scoped keys](136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.html)
