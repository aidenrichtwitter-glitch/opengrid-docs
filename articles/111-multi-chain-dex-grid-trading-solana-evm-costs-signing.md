# Multi-Chain DEX Grid Trading Across Solana and EVM

> **Canonical HTML:** https://docs.opengrid.us/articles/111-multi-chain-dex-grid-trading-solana-evm-costs-signing.html  
> **Updated:** 2026-12-22

**Short answer:** A DEX grid bot works the same way on every chain: buy one grid step lower, sell one step higher, repeat. What changes between Solana and EVM chains is the cost structure and the transaction model. Solana fees are mostly fixed per signature plus an optional priority fee, while EVM fees depend on gas used and a variable gas price, and EVM token sales usually need a token approval first. Those differences change the break-even grid step, especially for small fills.

## 1. What stays the same across chains

- Grid levels, spacing (arithmetic or geometric), and range selection are chain-independent math.
- Every completed round trip pays costs on two swaps: fees, slippage or price impact, and network fees.
- Inventory shift still decides how the grid compares with holding when price trends out of range.

## 2. What changes between Solana and EVM chains

| Aspect | Solana DEX grid | EVM DEX grid (Ethereum, L2s, BSC, Polygon) |
|---|---|---|
| Routing | Often through an aggregator such as Jupiter across multiple pools | DEX routers or aggregators; liquidity split across pools and fee tiers |
| Network fee model | Base fee of 5,000 lamports per signature plus optional priority fee (compute unit price × compute units) | Gas used × gas price; Ethereum mainnet adds a variable base fee, rollups add an L1 data cost |
| Fee variability | Mostly fixed unless priority fee bids rise | Can change sharply with congestion, especially on Ethereum mainnet |
| Token permissions | No separate approval for ordinary swaps; token accounts may need creation (rent deposit) | ERC-20 tokens usually require an approval (or Permit) before a router can spend them |
| Signature scheme | Ed25519 | secp256k1 |
| Failed transactions | Fees are charged for landed failed transactions | Gas is charged for reverted transactions |
| Transaction ordering | Priority fees and stake-weighted ordering affect inclusion | Public mempools on many chains expose swaps to sandwiching |

## 3. Break-even step with chain-specific network costs

```
break-even step (%) = 2 × swap fee (%) + 2 × slippage (%) + 2 × network cost per swap ÷ value per fill × 100
```

The network term is where chains differ. Illustrative inputs: swap fee 0.10% per side, slippage 0.05% per side, $50 per fill.

| Execution environment (illustrative network cost per swap) | Network cost per swap | Network cost as % of $50 fill | Break-even step | Break-even step at $10 fill |
|---|---|---|---|---|
| Solana, base + 0.0001 SOL priority, SOL at $150 | $0.01575 | 0.0315% | 0.363% | 0.615% |
| Low-cost EVM rollup or sidechain | $0.02 | 0.040% | 0.380% | 0.700% |
| EVM L2, moderate fees | $0.15 | 0.300% | 0.900% | 3.300% |
| Ethereum mainnet, moderate gas | $3.00 | 6.000% | 12.300% | 60.300% |

The network costs above are placeholders to show the arithmetic, not current gas quotes. The pattern is the point: when network cost per swap is large relative to fill size, the grid step must be much wider, and small fills on expensive chains rarely clear costs.

## 4. Approvals on EVM chains

Before an EVM router can swap an ERC-20 token you hold, the token contract usually needs an allowance. Choices and trade-offs:

| Approval approach | Transactions | Risk |
|---|---|---|
| Exact approval per swap | Extra approval transaction each time | Lowest exposure, highest cost |
| Unlimited approval once | One approval, then swaps | If the spender is compromised, the full balance can be taken |
| Capped approval | Occasional approvals | Limits exposure to the cap |
| Permit signature | No separate approval transaction if the token supports it | Signed permits must be checked for spender and amount |

A signing policy can restrict approvals: for example, deny unlimited approvals or allow approvals only to known routers.

## 5. Signing and custody across chains

Multi-chain bots need a signing design for each signature scheme. The non-custodial policy signer pattern still applies: the bot builds unsigned transactions, and a signer in the user's own environment checks policy before signing.

| Check | Solana signer | EVM signer |
|---|---|---|
| Program or contract allowlist | Allowed Solana programs | Allowed router and token contracts |
| Approvals | Flag delegate or approval-type instructions | Restrict ERC-20 approvals and permits |
| Destinations | Outbound transfers only to approved addresses | Recipient and transfer checks on token movements |
| Amount caps | Per-transaction and rolling caps | Per-transaction and rolling caps, plus native gas limits |
| Simulation | Simulate before signing | Simulate before signing (for example eth_call) |

## 6. Failure modes specific to multi-chain grids

- **Gas spikes** on Ethereum mainnet can turn a profitable step into a loss for fills already planned.
- **Missing gas token**: an EVM wallet without native ETH, BNB, or POL cannot pay for swaps.
- **Approval missing or revoked**: sells fail until a new approval is signed.
- **Bridged token variants**: the same ticker can be different contracts on different chains.
- **Decimals differ** between tokens and chains; sizing errors can be off by orders of magnitude.
- **Sandwiching** on public mempools increases realized slippage for larger swaps.

## 7. Decision framework

1. Estimate network cost per swap on the target chain at typical and stressed conditions.
2. Choose fill size so network cost is a small fraction of fill value.
3. Compute the break-even step and set spacing wider than it, including the smallest step in arithmetic grids.
4. On EVM chains, plan approvals and decide whether a policy should restrict them.
5. Confirm the signing design keeps keys under the user's control on every chain.
6. Paper test the grid logic before live execution.

## 8. Multi-chain status and paper testing

OpenGrid is built for non-custodial automated grid trading across chains. Solana execution is live via Jupiter. EVM DEX execution is gated on the user's own AWS EVM signer, and stocks grid trading is an added capability. Private keys stay in the user's own AWS Policy Signer, and free Solana paper trading grid bots let users test spacing and range choices first ([opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot), [opengrid.us/compare](https://opengrid.us/compare)). The [multi-chain grid trading hub](../chains.html) links per-chain guides.

## Related references

- [Automated DeFi grid trading: multi-chain architecture](59-automated-defi-grid-trading-multi-chain-architecture.html)
- [ETH grid trading bot guide](36-eth-grid-trading-bot-non-custodial-guide.html)
- [Base grid trading bot guide](40-base-grid-trading-bot-non-custodial.html)
- [Solana grid bot fees, slippage, and priority fee math](106-solana-grid-bot-fees-slippage-priority-fee-math.html)
- [Grid fee break-even calculator](../tools/grid-fee-breakeven-calculator.html)

## Frequently Asked Questions

### How do grid bot costs differ between Solana and EVM chains?

Solana network fees are mostly a fixed base fee per signature plus an optional priority fee. EVM fees equal gas used times gas price and can vary sharply with congestion, and EVM token swaps often need a separate approval transaction.

### Why do small grid fills struggle on expensive chains?

Network cost per swap is largely independent of fill size, so as a percentage of a small fill it becomes large. The break-even grid step then has to be much wider for round trips to clear costs.

### Do EVM DEX grid bots need token approvals?

Usually yes for ERC-20 tokens: the router needs an allowance before it can spend the token. Exact, capped, or unlimited approvals and permit signatures each trade off cost and exposure.

### Can one non-custodial signer design work across chains?

The pattern can: the bot builds unsigned transactions and a signer controlled by the user checks policy before signing. The signature scheme differs, Ed25519 on Solana and secp256k1 on EVM chains, so each chain needs its own signer support.

### Does OpenGrid run EVM DEX grids today?

OpenGrid's Solana execution is live via Jupiter. EVM DEX execution is gated on the user's own AWS EVM signer. Free paper trading grid bots are available on Solana.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
