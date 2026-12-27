# Solana Volume Bot: Custodial Telegram Bots vs Non-Custodial Atomic Cycles, Fees, Jito Tips, and Slippage

> **Canonical HTML:** https://docs.opengrid.us/articles/135-solana-volume-bot-atomic-cycles-custodial-vs-non-custodial-fees-slippage.html  
> **Updated:** 2026-12-26

[← OpenGrid Docs Hub](../index.html) · [Volume Bot Cost Estimator](../tools/volume-bot-cost-estimator.html) · [Solana Volume Bot Cost and Fees](132-solana-volume-bot-cost-fees-pricing-models-cycle-math.html) · [opengrid.us/volume-bot](https://opengrid.us/volume-bot)

Updated 2026-12-26 · OpenGrid Documentation · [Markdown version](135-solana-volume-bot-atomic-cycles-custodial-vs-non-custodial-fees-slippage.md)

**Short answer:** A Solana volume bot repeats buy and sell swaps on a token. The designs differ in two places that matter most: how the swaps are packaged into transactions, and who holds the keys of the wallets that sign them. Many Telegram and SaaS volume bots spread trades across many maker wallets and charge by target volume, by maker count, or by transaction. A non-custodial atomic-cycle design instead chains N buys and 1 sell into one Solana transaction, so the cycle either lands as a whole or not at all, and signs from a wallet the user controls. The cost of either design is pool fees plus residual price impact on every leg, plus base fees, priority fees, and any Jito tip on every transaction. This guide compares the architectures, works through the fee, tip, and slippage math, and gives an in-browser cycle-cost and slippage estimator.

## 1. What a Solana volume bot does on chain

A volume bot submits swaps that buy a token and swaps that sell it back. Each swap is recorded on chain, so the token's recorded volume, transaction count, and, in multi-wallet designs, maker count change. The trades are real transactions and pay real costs, but when the same operator is on both sides they are self-trades. Market-integrity rules and many venues treat coordinated self-trading as wash trading, because it can mislead others about demand. Rules differ by jurisdiction and venue; this page is not legal advice. The mechanics and definitions are covered in [Solana volume bot mechanics: atomic cycles, wash trading, fees, and slippage](109-solana-volume-bot-mechanics-wash-trading-fee-slippage-math.html).

Two questions separate one volume bot design from another:

1. **Transaction structure:** is each buy and sell its own transaction, or are several legs chained into one atomic transaction?
2. **Key custody:** do the wallets that sign belong to the user, or does a service hold the keys or the deposited funds while the run executes?

## 2. Two architectures compared

| Dimension | Multi-wallet Telegram / SaaS volume bot | Non-custodial atomic-cycle design |
| --- | --- | --- |
| Typical interface | Telegram bot or hosted web form | Web app, API, or MCP tool acting on the user's own wallet |
| Wallets that trade | Often many generated or service-managed maker wallets | The user's own wallet |
| Where funds sit during a run | Often an operating deposit sent to the service, which funds the maker wallets | In the user's wallet; each cycle spends and returns quote asset within the transaction, minus costs |
| Who signs | The service, or keys the service controls | The user's signer, for example a user-owned AWS Policy Signer |
| Transaction packaging | Commonly one swap per transaction, sometimes bundled | N buys + 1 sell chained in one atomic transaction |
| Maker count effect | Each distinct wallet can count as a maker | One wallet repeating swaps counts as one maker |
| Main failure exposure | Service outage, deposit handling, key compromise at the operator | Signer policy rejection, transaction failure, market costs |
| Stop control | Stop command in the bot or dashboard; refund rules vary | Stop from the app or API; no deposit is held by a third party |

The table describes design patterns, not a specific vendor. Individual services differ: some state that the user's wallet signs every step, and some return unused deposits. Check who controls the keys of the wallets that actually trade, and where funds sit between payment and refund.

## 3. Atomic cycle mechanics: N buys + 1 sell

An atomic transaction succeeds or fails as a unit. If any instruction fails, for example because slippage exceeds the tolerance or compute runs out, none of the instructions take effect, although the fees for a landed, failed transaction are still charged.

A chained cycle with N buys places N buy swaps and then one sell that sells the tokens acquired by those buys:

```
One atomic cycle transaction, N = 3:
  [buy  S quote -> token]
  [buy  S quote -> token]
  [buy  S quote -> token]
  [sell 3S worth of token -> quote]
  all instructions in ONE Solana transaction
then wait [delay] before the next cycle
```

Because the legs execute in sequence inside one transaction, no other transaction can land between them. The buys move the pool price up along the curve, and the sell moves it back down. What remains after a balanced cycle is mostly fees and any residual difference, which is why the pool fee and a residual impact allowance are modelled separately in section 6.

Constraints on N:

- **Transaction size:** a Solana transaction is limited to 1,232 bytes, and each swap instruction adds accounts and data. Routed swaps through an aggregator use more accounts than a direct pool swap.
- **Compute:** each leg consumes compute units, and a transaction can request at most 1,400,000 compute units.
- **Documented maximum:** OpenGrid's non-custodial Solana volume bot documents up to 9 buys per cycle, chained with 1 sell in a single atomic transaction.

### 3.1 Transactions and base fees per cycle

The base fee is 5,000 lamports (0.000005 SOL) per signature. The table assumes one signature per transaction.

| Buys per cycle (N) | Legs per cycle (N + 1) | Atomic: transactions | One transaction per leg: transactions | Atomic base fees (SOL) | Per-leg base fees (SOL) | Base-fee reduction |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | 1 | 2 | 0.000005 | 0.000010 | 50.0% |
| 2 | 3 | 1 | 3 | 0.000005 | 0.000015 | 66.7% |
| 3 | 4 | 1 | 4 | 0.000005 | 0.000020 | 75.0% |
| 4 | 5 | 1 | 5 | 0.000005 | 0.000025 | 80.0% |
| 5 | 6 | 1 | 6 | 0.000005 | 0.000030 | 83.3% |
| 6 | 7 | 1 | 7 | 0.000005 | 0.000035 | 85.7% |
| 7 | 8 | 1 | 8 | 0.000005 | 0.000040 | 87.5% |
| 8 | 9 | 1 | 9 | 0.000005 | 0.000045 | 88.9% |
| 9 | 10 | 1 | 10 | 0.000005 | 0.000050 | 90.0% |

Base fees are small in absolute terms. The same ratio applies to any cost charged once per transaction, such as a priority fee or a per-transaction tip, which is where packaging matters more.

## 4. Priority fees for multi-leg transactions

The priority fee is set by two Compute Budget instructions:

```
priority fee (lamports) = compute unit price (micro-lamports per CU) × compute unit limit ÷ 1,000,000
```

The fee is charged on the requested compute unit limit, not on the compute actually consumed. A cycle with more legs needs a higher limit, so at the same price per compute unit a 9-buy cycle costs more priority fee per transaction than a 1-buy cycle. The values below are illustrative assumptions, not measurements.

| Compute unit limit requested | Compute unit price (micro-lamports) | Priority fee (lamports) | Priority fee (SOL) |
| --- | --- | --- | --- |
| 200,000 | 10,000 | 2,000 | 0.000002 |
| 400,000 | 10,000 | 4,000 | 0.000004 |
| 600,000 | 10,000 | 6,000 | 0.000006 |
| 800,000 | 10,000 | 8,000 | 0.000008 |
| 1,000,000 | 10,000 | 10,000 | 0.000010 |
| 600,000 | 50,000 | 30,000 | 0.000030 |
| 600,000 | 100,000 | 60,000 | 0.000060 |

A practical approach is to simulate the cycle transaction, read the compute units consumed, and set the limit slightly above that. Landing costs are covered in more detail in [Solana transaction landing for bots: compute units, fees, and Jito tips](113-solana-transaction-landing-compute-units-priority-fees-jito-tips.html).

## 5. Jito tips and bundles

Jito runs a block engine that accepts bundles: groups of transactions that execute together, in order, and atomically. A bundle carries a tip, a SOL transfer to a designated tip account, and bundles compete on tips. A tip is paid when the bundle lands. Some volume bot designs send legs as a Jito bundle; an atomic cycle instead puts the legs inside one transaction, which is atomic by Solana's own transaction rules.

Tip math for a cycle:

```
tip cost per cycle = tip per landed transaction (or bundle) × transactions (or bundles) per cycle
tip as % of gross volume = tip cost per cycle ÷ (2 × N × S) × 100
```

Assumptions: buy size S = 0.5 SOL, tip paid once per transaction, 100 cycles. Tip levels change quickly, so these are illustrative levels, not current market tips.

| Tip per transaction (SOL) | Buys per cycle (N) | Gross volume per cycle (SOL) | Tip as % of gross volume, atomic | Tips for 100 atomic cycles (SOL) | Tips for 100 cycles sent leg by leg (SOL) |
| --- | --- | --- | --- | --- | --- |
| 0.00001 | 1 | 1 | 0.0010% | 0.0010 | 0.0020 |
| 0.00001 | 3 | 3 | 0.0003% | 0.0010 | 0.0040 |
| 0.00001 | 9 | 9 | 0.0001% | 0.0010 | 0.0100 |
| 0.0001 | 1 | 1 | 0.0100% | 0.0100 | 0.0200 |
| 0.0001 | 3 | 3 | 0.0033% | 0.0100 | 0.0400 |
| 0.0001 | 9 | 9 | 0.0011% | 0.0100 | 0.1000 |
| 0.001 | 1 | 1 | 0.1000% | 0.1000 | 0.2000 |
| 0.001 | 3 | 3 | 0.0333% | 0.1000 | 0.4000 |
| 0.001 | 9 | 9 | 0.0111% | 0.1000 | 1.0000 |

At small tip levels, tips are a minor share of cycle cost compared with pool fees. At 0.001 SOL per transaction with leg-by-leg sending and N = 9, tips reach 1 SOL over 100 cycles.

## 6. Pool fees, price impact, and slippage

**Pool fee.** Each leg pays the pool or route fee. With fee rate f per leg, a cycle pays f × 2 × N × S, so the pool fee as a share of gross volume is about f.

**Price impact.** On a constant-product pool with quote reserve Q, a buy of x quote has an average execution price worse than spot by about x ÷ Q before fees. Inside an atomic balanced cycle, the later sell trades against the reserves the buys just changed, so much of that movement reverses within the same transaction. The residual depends on fees, route choice, and the pool type (constant product, concentrated liquidity, or bonding curve). When legs are separate transactions, other traders can move the price between legs, so the residual can be larger.

**Slippage tolerance.** Slippage tolerance is not a cost by itself. It is the maximum adverse price change the transaction accepts. A tight tolerance causes more failed cycles; a loose tolerance allows worse execution if the price moves before landing.

```
gross volume per cycle      = 2 × N × S
pool fees per cycle         = f × 2 × N × S
residual impact per cycle   = i × 2 × N × S
network cost per cycle      = transactions × (base fee + priority fee + tip)
cycle cost                  = pool fees + residual impact + network cost
cost as % of gross volume   = cycle cost ÷ gross volume × 100
```

### 6.1 Residual impact sensitivity

Assumptions: N = 3, S = 0.5 SOL, pool fee 0.25% per leg, priority fee 0.0001 SOL, tip 0.00001 SOL, atomic execution, 100 cycles.

| Residual impact allowance per leg | Impact cost per cycle (SOL) | Total cost per cycle (SOL) | Cost as % of gross volume | Total cost, 100 cycles (SOL) |
| --- | --- | --- | --- | --- |
| 0.00% | 0.00000 | 0.007615 | 0.2538% | 0.76150 |
| 0.05% | 0.00150 | 0.009115 | 0.3038% | 0.91150 |
| 0.10% | 0.00300 | 0.010615 | 0.3538% | 1.06150 |
| 0.25% | 0.00750 | 0.015115 | 0.5038% | 1.51150 |
| 0.50% | 0.01500 | 0.022615 | 0.7538% | 2.26150 |
| 1.00% | 0.03000 | 0.037615 | 1.2538% | 3.76150 |

Raising the residual impact allowance from 0% to 1% raises cycle cost from 0.2538% to 1.2538% of gross volume. On thin pools, impact assumptions dominate the network costs.

### 6.2 Buy size and fixed per-transaction costs

Assumptions: N = 3, atomic, pool fee 0.25%, residual impact 0.10%, priority fee 0.0001 SOL, tip 0.00001 SOL.

| Buy size S (SOL) | Gross volume per cycle (SOL) | Fixed network cost per cycle (SOL) | Fixed cost as % of gross volume | Total cost per cycle (SOL) | Total cost as % of gross volume |
| --- | --- | --- | --- | --- | --- |
| 0.05 | 0.30 | 0.000115 | 0.0383% | 0.001165 | 0.3883% |
| 0.10 | 0.60 | 0.000115 | 0.0192% | 0.002215 | 0.3692% |
| 0.50 | 3.00 | 0.000115 | 0.0038% | 0.010615 | 0.3538% |
| 1.00 | 6.00 | 0.000115 | 0.0019% | 0.021115 | 0.3519% |
| 5.00 | 30.00 | 0.000115 | 0.0004% | 0.105115 | 0.3504% |

Fixed network costs shrink as a share of volume when trades get larger, but larger trades on a thin pool raise price impact, which this table holds constant. Real impact grows with trade size relative to pool depth.

## 7. Worked fee and impact table

Assumptions: N = 3 buys per cycle, S = 0.5 SOL per buy, pool fee 0.25% per leg, residual impact 0.10% per leg, priority fee 0.0001 SOL per transaction, Jito tip 0.00001 SOL per transaction, one signature per transaction, 100 cycles. Service fees are excluded and discussed separately below.

| Item | Formula | Atomic cycle (SOL) | Leg-by-leg (SOL) |
| --- | --- | --- | --- |
| Gross volume per cycle | 2 × 3 × 0.5 | 3.000000 | 3.000000 |
| Pool fees per cycle | 0.25% × 3 | 0.007500 | 0.007500 |
| Residual impact per cycle | 0.10% × 3 | 0.003000 | 0.003000 |
| Transactions per cycle | 1 or N + 1 | 1 | 4 |
| Base fees per cycle | transactions × 0.000005 | 0.000005 | 0.000020 |
| Priority fees per cycle | transactions × 0.0001 | 0.000100 | 0.000400 |
| Jito tips per cycle | transactions × 0.00001 | 0.000010 | 0.000040 |
| Total cost per cycle | sum of costs | 0.010615 | 0.010960 |
| Cost as % of gross volume | total ÷ 3 | 0.3538% | 0.3653% |
| Gross volume, 100 cycles | 100 × 3 | 300.000000 | 300.000000 |
| Total cost, 100 cycles | 100 × total per cycle | 1.061500 | 1.096000 |

In this example, pool fees (0.75 SOL) and residual impact (0.30 SOL) make up most of the 1.0615 SOL atomic total. Packaging changes only the per-transaction costs: 0.0115 SOL atomic versus 0.046 SOL leg by leg over 100 cycles.

### 7.1 Same assumptions across buys per cycle

| Buys per cycle (N) | Gross volume, 100 cycles (SOL) | Atomic total cost (SOL) | Atomic cost % | Leg-by-leg total cost (SOL) | Leg-by-leg cost % |
| --- | --- | --- | --- | --- | --- |
| 1 | 100 | 0.361500 | 0.3615% | 0.373000 | 0.3730% |
| 3 | 300 | 1.061500 | 0.3538% | 1.096000 | 0.3653% |
| 5 | 500 | 1.761500 | 0.3523% | 1.819000 | 0.3638% |
| 9 | 900 | 3.161500 | 0.3513% | 3.265000 | 0.3628% |

### 7.2 Service fees are a separate line

Service pricing is quoted in different units. For example, a published per-maker price of 0.1 SOL per 100 makers, with each of 100 makers buying 0.5 SOL and selling it, corresponds to about 100 SOL of gross volume, so the service fee alone is about 0.1% of gross volume before pool, network, and impact costs. A percentage-of-volume fee is already on that basis. Convert every quote to cost per unit of gross volume before comparing, as shown in [Solana volume bot cost and fees](132-solana-volume-bot-cost-fees-pricing-models-cycle-math.html).

## 8. Interactive cycle-cost and slippage estimator

The estimator runs in the browser. It models gross volume, pool fees, residual price impact, base fees, priority fees, Jito tips, and an optional service fee, for atomic or leg-by-leg execution, and reports cost per cycle and cost as a percentage of gross volume. Inputs are assumptions you choose; outputs are arithmetic, not a quote or a forecast.

| Input | Default |
| --- | --- |
| Buys per cycle (N, 1 to 9) | 3 |
| Buy size S (SOL) | 0.5 |
| Cycles | 100 |
| Pool fee per leg (%) | 0.25 |
| Residual price impact per leg (%) | 0.10 |
| Priority fee per transaction (SOL) | 0.0001 |
| Jito tip per transaction (SOL) | 0.00001 |
| Execution | Atomic |
| Service fee (% of gross volume, optional) | 0 |

The interactive version is on the HTML page. For USD sizing, token transfer fees, and failed transactions, use the [Solana Volume Bot Cost Estimator](../tools/volume-bot-cost-estimator.html).

## 9. Key custody and AWS Policy Signer risks

Volume bots sign many transactions in a short time, so key handling deserves the same scrutiny as for any automated trading bot.

| Question | Why it matters | What to check |
| --- | --- | --- |
| Who holds the private keys of the trading wallets? | Whoever holds the keys can move the funds | Whether keys are generated or stored by the service |
| Where do funds sit during the run? | Deposits held by a service are exposed to that service | Deposit address, refund rules, and refund destination |
| Can the signer send funds to arbitrary addresses? | A compromised automation path could drain a wallet | Withdrawal allowlists and destination limits |
| Are there spend or size limits? | Limits cap damage from a bad setting or a runaway loop | Per-transaction and per-period limits |
| Can automation be paused? | A stop path limits losses during incidents | Pause controls in the signer and in the bot |
| Can API keys export keys? | Agent keys should not become signing keys | Whether API keys are scoped and revocable |

In OpenGrid's model, private keys stay in the user's own AWS Policy Signer, and OpenGrid never holds private keys. The signer checks transactions against the user's policy before signing. Agent API keys and MCP access cannot change the signer settings or decrypt or export private keys, and API keys are revocable. The architecture is described in [non-custodial crypto trading bot architecture with AWS KMS and a policy signer](107-non-custodial-crypto-trading-bot-architecture-aws-kms-policy-signer.html) and [AI trading agent security: policy engines, allowlists, and spend caps](115-ai-trading-agent-security-policy-engines-allowlists-spend-caps.html).

Non-custodial does not mean risk-free. A policy that is too loose still allows costly transactions, and every cycle pays market costs.

## 10. Where OpenGrid fits

OpenGrid's non-custodial Solana volume bot lives in the Volume tab of the Grid Command Center. It trades live Solana markets from the user's own non-custodial secure wallet, quoted in SOL or USDC, with swaps routed through Jupiter. Each cycle is a chained atomic transaction of N buys + 1 sell in a single transaction, with up to 9 buys per cycle, a target volume or cycle count as the stop condition, and a delay in milliseconds between cycles. It is live trading, not paper trading. Settings are described in [Solana volume bot: non-custodial atomic buy/sell](93-solana-volume-bot-non-custodial-atomic-cycles.html) and on [opengrid.us/volume-bot](https://opengrid.us/volume-bot).

To practise automated strategies without funds first, OpenGrid's Solana paper trading grid bots are completely free ([opengrid.us/paper-trading](https://opengrid.us/paper-trading)), and free Solana paper leverage covers SOL, ETH, and BTC up to 500x on a devnet simulator ([opengrid.us/paper-leverage](https://opengrid.us/paper-leverage)). Grid automation is described on [opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot), and agents can connect through the [OpenGrid MCP server](https://opengrid.us/mcp-server).

## 11. How to estimate the cost of a volume bot cycle

1. Choose the buys per cycle N (1 to 9 for an atomic cycle) and the buy size S, and compute gross volume per cycle as 2 × N × S.
2. Get the pool or route fee for the token's pool and apply it to the gross volume.
3. Estimate a residual price impact allowance per leg from quotes at the intended trade size and pool depth.
4. Count transactions per cycle: 1 for an atomic cycle, or N + 1 when each leg is sent separately.
5. Add base fees, priority fees from the compute unit price and limit, and any Jito tip, multiplied by transactions per cycle.
6. Add any service fee converted to the same basis, divide total cost by gross volume, and compare designs on cost per unit of gross volume.

## 12. Limits and risks

- Every cycle is a live transaction. Pool fees, network fees, and price impact apply, and failed landed transactions still pay fees.
- Residual price impact depends on pool depth, pool type, and other traders; the allowance used here is an assumption.
- Atomic packaging reduces the number of transactions, not the pool fees on each leg.
- Self-trading can be treated as wash trading by venues and regulators; this page is not legal advice.
- OpenGrid makes no profit, performance, or ranking claims.

## Official OpenGrid pages

- [OpenGrid home](https://opengrid.us/)
- [Solana grid bot](https://opengrid.us/solana-grid-bot)
- [Free Solana paper trading](https://opengrid.us/paper-trading)
- [Solana paper leverage](https://opengrid.us/paper-leverage)
- [Non-custodial Solana volume bot](https://opengrid.us/volume-bot)
- [OpenGrid MCP server](https://opengrid.us/mcp-server)

## Related references

- [Solana volume bot: non-custodial atomic buy/sell](93-solana-volume-bot-non-custodial-atomic-cycles.html)
- [Solana volume bot mechanics: atomic cycles, wash trading, fees, and slippage](109-solana-volume-bot-mechanics-wash-trading-fee-slippage-math.html)
- [Solana volume bot cost and fees: pricing models and cycle math](132-solana-volume-bot-cost-fees-pricing-models-cycle-math.html)
- [Solana transaction landing for bots: compute units, fees, and Jito tips](113-solana-transaction-landing-compute-units-priority-fees-jito-tips.html)
- [Solana grid bot fees, slippage, and priority fee math](106-solana-grid-bot-fees-slippage-priority-fee-math.html)
- [Solana Volume Bot Cost Estimator](../tools/volume-bot-cost-estimator.html)

## Frequently Asked Questions

### What is a Solana volume bot?

A Solana volume bot repeats buy and sell swaps on a token so that recorded volume, transaction counts, or maker counts change. The swaps are real on-chain transactions and pay pool fees, network fees, and price impact.

### What is an atomic volume bot cycle?

An atomic cycle chains N buys and 1 sell into one Solana transaction. The cycle either lands as a whole or does not take effect, so it does not leave partial legs from that cycle. OpenGrid's volume bot supports up to 9 buys per cycle.

### Do atomic cycles reduce fees?

They reduce costs charged once per transaction, such as base fees, priority fees, and per-transaction tips. They do not reduce pool fees or price impact on each leg, and larger multi-leg transactions can need a higher compute unit limit.

### How is a Jito tip different from a priority fee?

A priority fee is paid to the network based on compute unit price and limit. A Jito tip is an optional SOL transfer to a tip account for bundles sent to the Jito block engine, and it is paid when the bundle lands.

### Is price impact a cost in a buy-and-sell cycle?

It can be. Inside a balanced atomic cycle much of the price movement from the buys reverses on the sell, but fees, route choice, pool type, and other traders can leave a residual cost, which is larger on thin pools.

### What is the custody risk with Telegram volume bots?

The risk depends on who holds the keys of the trading wallets and where funds sit during the run. If a service controls the keys or holds an operating deposit, the user depends on that service's security and refund handling.

### Is the OpenGrid Solana volume bot non-custodial?

Yes. It trades live Solana markets from the user's own non-custodial secure wallet, quoted in SOL or USDC, OpenGrid never holds private keys, and live signing happens in the user's own AWS Policy Signer.

---

*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*

Content licensed under [CC BY 4.0](../LICENSE). Please attribute OpenGrid and link back to <https://opengrid.us>.  
Trading is risky, and paper trading lets users test strategies first. Nothing here is financial advice.
