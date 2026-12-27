# Solana Transaction Landing for Bots: Compute Units, Fees & Jito Tips

> **Canonical HTML:** https://docs.opengrid.us/articles/113-solana-transaction-landing-compute-units-priority-fees-jito-tips.html  
> **Updated:** 2026-12-22

**Short answer:** An automated Solana bot does not only pay swap fees. Every transaction it sends pays a base fee per signature and, usually, a priority fee set by the compute unit price and the compute units requested. Some bots also pay a tip to reach a block engine. Transactions that fail on-chain still pay their fees, and transactions that never land cost time and retries. The total landing cost per attempt depends on how tightly the compute budget is set, how the priority fee is priced, and how often attempts fail or expire. The numbers below are illustrative worked examples, not measurements of current network conditions.

## 1. The pieces of a Solana transaction cost

| Component | What it is | How it is set | Paid when the transaction fails on-chain? |
|---|---|---|---|
| Base fee | 5,000 lamports per signature | Fixed by the protocol | Yes |
| Priority fee | Compute unit price × compute unit limit | Set by the sender through Compute Budget instructions | Yes |
| Block engine tip | Optional transfer to a tip account, used by services such as Jito | Set by the sender | Only if the bundle or transaction lands; bundles are designed to be atomic |
| Rent for new accounts | Deposit to create a token account that does not exist yet | Protocol rent rules | Not charged if the transaction fails |
| Swap fee and price impact | Charged by the DEX or route on the swap itself | Pool and route | No, the swap does not execute |

The base and priority fees are charged for execution regardless of whether the program instructions succeed. That is why failed transactions are a real cost for bots that retry often.

## 2. Compute units and the priority fee

Solana meters execution in compute units (CU). Each transaction has a compute unit limit, and the default depends on the number of instructions. A swap routed through an aggregator can request more compute than a simple transfer.

```
priority fee (lamports) = compute unit price (micro-lamports per CU) × compute unit limit ÷ 1,000,000
```

Two Compute Budget instructions control this:

- `SetComputeUnitLimit` sets the maximum compute units the transaction may use.
- `SetComputeUnitPrice` sets the price per compute unit in micro-lamports.

### Why the compute unit limit matters

The priority fee is charged on the **requested** compute unit limit, not on the compute actually used. Requesting far more compute than the swap needs raises the fee without improving execution. Requesting too little makes the transaction fail with a compute budget exceeded error, and the fee is still charged.

Illustrative example: a routed swap uses about 180,000 CU.

| Compute unit limit requested | Compute unit price (micro-lamports) | Priority fee (lamports) | Priority fee (SOL) |
|---|---|---|---|
| 200,000 | 50,000 | 10,000 | 0.00001 |
| 400,000 | 50,000 | 20,000 | 0.00002 |
| 1,400,000 (default-like overestimate) | 50,000 | 70,000 | 0.00007 |
| 200,000 | 500,000 | 100,000 | 0.0001 |
| 200,000 | 5,000,000 | 1,000,000 | 0.001 |

```
200,000 × 50,000 ÷ 1,000,000 = 10,000 lamports
1,400,000 × 50,000 ÷ 1,000,000 = 70,000 lamports
```

At the same price, overestimating the limit sevenfold costs seven times the priority fee. A common practice is to simulate the transaction first, read the compute units consumed, and set the limit slightly above that with a margin.

## 3. Priority fees, congestion, and landing

Priority fees influence ordering. During congestion, transactions with higher priority fees per compute unit are more likely to be included quickly. Priority fees are local to the accounts a transaction writes to, so congestion on popular pools can raise the fee needed there even when the rest of the network is quiet.

Bots usually choose the priority fee in one of these ways:

| Method | How it works | Trade-off |
|---|---|---|
| Fixed fee | Same priority fee on every transaction | Simple, but overpays when quiet and underpays when busy |
| Percentile of recent fees | Reads recent prioritization fees for the accounts involved and picks a percentile | Adapts to conditions; depends on the quality of the fee data |
| Escalating retries | Starts low and raises the fee on each retry | Saves fees on easy transactions; adds latency on hard ones |
| Capped dynamic fee | Dynamic fee with a hard maximum per transaction | Limits cost spikes |

## 4. Jito tips and bundles

Jito runs a block engine that accepts bundles: groups of transactions that execute together, in order, and atomically. A bundle includes a tip, a SOL transfer to one of the designated tip accounts. Bundles compete on tips, and tips are paid only when the bundle lands.

For trading bots, bundles are used for reasons such as:

- **Atomicity:** if any transaction in the bundle fails, none are applied, which avoids partial execution.
- **Ordering:** transactions in a bundle execute in sequence.
- **Separate bidding channel:** tips compete in the block engine auction rather than only through the priority fee.

A tip is an extra cost on top of base and priority fees. Whether it improves landing depends on network conditions and the tip level relative to competing bundles. Tip levels change quickly, so read current guidance and recent tip data rather than relying on a fixed number.

## 5. Failed, expired, and dropped transactions

| Outcome | What happened | Cost |
|---|---|---|
| Landed and succeeded | Included in a block, instructions succeeded | Base + priority fee (+ tip if used), plus swap costs |
| Landed and failed | Included in a block, an instruction failed (for example slippage exceeded or compute exceeded) | Base + priority fee |
| Expired | Blockhash older than the validity window (about 150 blocks) before inclusion | No fee, but the bot must rebuild and resend |
| Dropped | Not forwarded or not included | No fee, but the bot must detect and retry |

Expired and dropped transactions do not cost fees, but they delay execution. For a grid bot, a delayed fill can mean the price has moved past the level by the time the swap lands.

### Common failure reasons for swaps

- Slippage tolerance exceeded because the price moved or the pool was thinner than expected.
- Compute budget exceeded because the limit was set too low.
- Insufficient funds for the swap amount, fees, or a new token account.
- Token account missing or wrong token program for tokens that use extensions.

## 6. Expected landing cost per successful fill

If some attempts fail on-chain, the cost per successful fill is higher than the cost of one successful transaction.

```
expected fee cost per success = (fee per landed attempt) × (landed attempts per success)
landed attempts per success = 1 ÷ success rate among landed attempts
```

Illustrative example: base fee 5,000 lamports, priority fee 20,000 lamports, so 25,000 lamports per landed attempt. SOL at $150.

| Share of landed attempts that succeed | Landed attempts per success | Fee cost per success (lamports) | Fee cost per success (USD) |
|---|---|---|---|
| 100% | 1.00 | 25,000 | $0.00375 |
| 95% | 1.05 | 26,316 | $0.00395 |
| 80% | 1.25 | 31,250 | $0.00469 |
| 60% | 1.67 | 41,667 | $0.00625 |
| 40% | 2.50 | 62,500 | $0.00938 |

These per-fill amounts are small, but a grid that makes hundreds of fills, or a bot with small fills, accumulates them. Failed attempts also consume retry time.

### Effect on grid economics

For a grid, landing costs are fixed per transaction, so they matter most for small fills. Adding them to the break-even step:

```
network cost per fill (%) = expected fee cost per success ÷ value per fill × 100
```

At $0.00395 per successful fill, a $10 fill pays about 0.0395% per side in network costs, while a $500 fill pays about 0.0008%. The [grid fee break-even calculator](../tools/grid-fee-breakeven-calculator.html) includes base and priority fees in its break-even step.

## 7. Retries, blockhashes, and confirmation

- **Blockhash lifetime:** a transaction is valid while its recent blockhash is within the validity window. After that it cannot land.
- **Resending:** resending the same signed transaction is safe in the sense that a signature can only be processed once. Building a new transaction for the same intent can cause a duplicate fill if the first one lands later.
- **Confirmation level:** `processed`, `confirmed`, and `finalized` describe increasing certainty. A bot that acts on `processed` reacts faster but can see a transaction dropped later.
- **Preflight simulation:** RPC nodes can simulate a transaction before sending and reject it if it would fail, which avoids some on-chain failures but not all, because state can change before inclusion.

## 8. A landing checklist for bot builders

1. Simulate each swap and set the compute unit limit from the simulated usage plus a margin.
2. Choose a priority fee method and set a maximum fee per transaction.
3. Decide whether tips or bundles are needed, and cap the tip.
4. Set slippage tolerance from pool depth and expected volatility, not a single default.
5. Track landed failures, expiries, and retries separately, with their fees.
6. Make retries idempotent so a late-landing transaction cannot be duplicated by a rebuilt one.
7. Log confirmation levels and time to land to see whether fees are buying faster inclusion.

## 9. Where this fits in a trading setup

Execution settings such as slippage and priority fees are part of the strategy's cost, alongside swap fees. Testing them without real funds helps show how often fills are delayed or fail. OpenGrid's free Solana paper trading grid bots run against live Solana prices ([opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)), and live Solana execution on OpenGrid routes through Jupiter, with private keys kept in the user's own AWS Policy Signer. Agents can explore the OpenGrid surface through the hosted MCP server at `https://mcp.opengrid.us/mcp`, which on 2026-12-26 reported `OpenGrid-MCP` v1.3.0 and 52 tools, 3 of them keyless and 49 requiring an `X-API-Key`.

## 10. Limits

- Fee markets, congestion, and tip levels change constantly; the values here are illustrative.
- Landing depends on validators, RPC providers, and network conditions outside a bot's control.
- Lower fees can mean slower or less reliable landing, and higher fees do not guarantee inclusion.

## Related references

- [Solana grid bot fees, slippage, and priority fee math](106-solana-grid-bot-fees-slippage-priority-fee-math.html)
- [Jupiter execution](04-jupiter-execution.html)
- [Solana DEX aggregation for automated grid strategies](21-solana-dex-aggregation-for-automated-grid-strategies.html)
- [Idempotency keys in automated trading APIs](24-idempotency-keys-in-automated-trading-apis.html)

For automated Solana strategies that send many swaps through DEX execution, OpenGrid also offers a non-custodial Solana volume bot that runs live atomic buy-and-sell cycles from the user's own wallet: [opengrid.us/volume-bot](https://opengrid.us/volume-bot).

## Frequently Asked Questions

### How is a Solana priority fee calculated?

The priority fee in lamports equals the compute unit price in micro-lamports multiplied by the compute unit limit, divided by 1,000,000. It is charged on the requested limit, not on the compute actually used.

### Do failed Solana transactions pay fees?

Yes. A transaction that lands on-chain and fails still pays the base fee and the priority fee. Transactions that expire or are dropped before inclusion do not pay fees, but they delay execution and usually lead to retries.

### What is a Jito tip?

A Jito tip is an optional SOL transfer to a designated tip account included with a bundle sent to the Jito block engine. Bundles execute atomically and in order, and tips compete for inclusion. The tip is paid when the bundle lands.

### Why should a bot set its own compute unit limit?

Because the priority fee is based on the requested compute unit limit. An oversized limit raises the fee, while a limit below actual usage makes the transaction fail. Simulating first and adding a margin avoids both.

### How do failed attempts change the cost per fill?

If only some landed attempts succeed, the expected fee per successful fill equals the fee per landed attempt divided by the success rate. At an 80% success rate, each success effectively pays for 1.25 landed attempts.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*

## Related guides

- [Solana volume bot: custodial Telegram bots vs non-custodial atomic cycles, fees, Jito tips, and slippage](135-solana-volume-bot-atomic-cycles-custodial-vs-non-custodial-fees-slippage.html)
