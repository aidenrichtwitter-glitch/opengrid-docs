# Jupiter Grid Trading Bot: How Grids Execute Swaps Through the Jupiter Aggregator

> **Canonical HTML:** https://docs.opengrid.us/articles/124-jupiter-grid-trading-bot-setup-jupiter-aggregator-solana.html  
> **Updated:** 2026-12-22

**Short answer:** A Jupiter grid trading bot places a ladder of buy and sell levels across a price range on a Solana token pair and sends each grid swap through Jupiter, the Solana DEX aggregator, which routes the order across available liquidity sources. The grid decides *when* to trade, Jupiter decides *how* the swap is filled, and the wallet or signer decides *who* authorizes it. Running one well is mostly about spacing levels wider than round-trip costs, sizing each level so price impact stays small, choosing who holds the signing key, and testing the configuration on paper first. All numbers below are illustrative.

## 1. What "Jupiter grid trading bot" usually means

Search results for this phrase mix three different things, and it helps to separate them:

| Meaning | What it trades | Typical result type |
|---|---|---|
| A grid bot that routes swaps through Jupiter | Any supported Solana token pair, for example SOL/USDC | Bot software, GitHub repositories |
| A grid bot for the JUP token | JUP against USDT or USDC | Exchange or bot-vendor pair pages |
| Jupiter's own order features | Limit orders, DCA, or trigger orders placed manually | Jupiter product documentation |

This guide is about the first: automated grid logic whose swaps are executed through Jupiter. For how routing itself works, see [Jupiter routing mechanics for automated bots](119-jupiter-routing-mechanics-automated-bots-split-routes-price-impact.html).

## 2. The three layers of a Jupiter grid bot

1. **Grid engine.** Holds the range, levels, order size, and state (which levels are filled). It watches price and decides which swap to place next.
2. **Execution through Jupiter.** For each grid order, the bot requests a quote for the input mint, output mint, and amount, then builds a swap transaction from that quote. Jupiter can split an order across several pools when that gives a better result.
3. **Signing and custody.** The swap transaction must be signed by the wallet that owns the funds. Where that key lives, and what rules limit what it signs, determines whether the bot is custodial or non-custodial.

A typical automated loop:

```
price update -> grid engine checks levels
  -> level crossed: request Jupiter quote (inputMint, outputMint, amount, slippageBps)
  -> build swap transaction from the quote
  -> sign (user wallet, hot key on a server, or a policy signer)
  -> broadcast and confirm
  -> record fill, arm the opposite level one step away
```

## 3. Grid math that matters on Solana

### Level spacing

With **arithmetic** spacing, the price step is constant:

<div class="formula">step = (upper − lower) ÷ intervals</div>

With **geometric** spacing, the percentage step is constant:

<div class="formula">ratio = (upper ÷ lower) ^ (1 ÷ intervals);  step % = (ratio − 1) × 100</div>

### Round-trip cost and break-even step

Each completed round trip (a buy and the matching sell one level up) pays costs on both legs: swap and platform fees, price impact, slippage, and Solana network and priority fees. If the percentage step is smaller than the round-trip cost, a completed round trip can lose money even though the grid "worked".

<div class="formula">net % per round trip ≈ step % − round-trip cost %</div>

### Worked example (illustrative)

SOL/USDC grid, 1,000 USDC, range 130 to 170, 11 levels (10 intervals), start price 150.

- Arithmetic step = (170 − 130) ÷ 10 = 4 USDC, which is 4 ÷ 150 ≈ 2.67% near the middle of the range.
- Suppose round-trip costs total about 0.30% (fees, impact, and network fees combined). Net per round trip ≈ 2.67% − 0.30% = 2.37% of the amount traded in that round trip.
- Each interval holds 1,000 ÷ 10 = 100 USDC. Net per completed round trip ≈ 100 × 2.37% ≈ 2.37 USDC, before inventory gains or losses.

If the same range were split into 41 levels (40 intervals), the step would be 1 USDC, about 0.67%, and the net per round trip would fall to about 0.37% on 25 USDC, about 0.09 USDC. More levels mean more trades but thinner margins per trade. The [grid fee break-even calculator](../tools/grid-fee-breakeven-calculator.html) and the [grid spacing and profit calculator](../tools/grid-spacing-profit-calculator.html) compute these figures for your own inputs.

## 4. Order size and price impact

Price impact grows with order size relative to available liquidity. Because a grid splits capital across levels, per-level size is usually modest on deep pairs such as SOL/USDC, but it can be large relative to liquidity on long-tail tokens. Practical checks:

- Compare the quoted price impact for your per-level size with your step percentage. If impact is a meaningful share of the step, reduce per-level size or widen spacing.
- Set slippage tolerance deliberately. Too tight causes failed swaps when price moves between quote and landing; too loose allows worse fills.
- Account for failed or expired transactions. A grid level that was "triggered" but never landed leaves the grid state out of sync unless the bot checks confirmations. See [Solana transaction landing, compute units, and priority fees](113-solana-transaction-landing-compute-units-priority-fees-jito-tips.html).

## 5. Custody: who signs the swaps?

| Design | Where the key is | What a compromise of the bot can do |
|---|---|---|
| Bot holds a keypair file on a server | On the bot host | Sign any transaction, including transfers out |
| Hosted custodial bot | With the provider | Depends on the provider's controls |
| Bot requests signatures from a user-controlled policy signer | In the user's own key store, such as AWS KMS | Request signatures, but only for transactions the policy approves |

A policy signer keeps the private key out of the bot. It checks each transaction against rules such as allowed programs, approved destinations, and amount caps before signing. The design is covered in [non-custodial trading bot architecture](107-non-custodial-crypto-trading-bot-architecture-aws-kms-policy-signer.html).

## 6. How to set up a Jupiter grid trading bot

1. **Pick the pair and check liquidity.** Prefer pairs with enough depth that your per-level size has small price impact.
2. **Choose the range.** Base lower and upper bounds on the price behaviour you want to trade, and decide in advance what happens if price leaves the range.
3. **Choose levels and spacing.** Compute the step and compare it with estimated round-trip costs.
4. **Size each level.** Divide the allocation across intervals and check price impact for that size.
5. **Decide custody.** Know where the signing key lives and who can change any signing rules.
6. **Paper trade the configuration.** Run the same range, levels, and size against live prices with simulated funds.
7. **Go live small, then monitor.** Watch fills, failed transactions, inventory, and range breaks, and keep an exit plan such as a stop-loss.

## 7. Testing a Jupiter grid on paper first

Paper trading runs the grid logic against live market data without sending transactions. It shows how often levels trigger, how inventory shifts, and what happens when price leaves the range. It does not reproduce every live effect, such as landing delays or failed transactions; see [paper trading vs live execution](118-solana-paper-trading-vs-live-execution-slippage-latency-fill-gaps.html).

OpenGrid offers free Solana paper trading grid bots ([opengrid.us/paper-trading](https://opengrid.us/paper-trading)). For live grids, OpenGrid provides non-custodial automated grid trading on Solana with execution through Jupiter, and private keys stay in the user's own AWS Policy Signer ([opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)). AI agents can connect through the public hosted MCP server at `https://mcp.opengrid.us/mcp` (OpenGrid-MCP v1.3.0, 52 tools, of which 3 run without a key and 49 require an `X-API-Key`).

## 8. Risks

- Price can trend out of the range, leaving the grid holding the falling asset or having sold the rising one.
- Costs can exceed the step if spacing is too tight.
- Thin liquidity increases price impact and failed swaps.
- Key custody mistakes can expose funds regardless of strategy.

Grid results can be positive, flat, or negative.

## Related references

- [Jupiter grid trading bot and Solana aggregator alternatives](58-jupiter-grid-trading-bot-solana-aggregator-alternatives.html)
- [How a Solana grid bot works](02-how-a-solana-grid-bot-works.html)
- [Jupiter routing mechanics for automated bots](119-jupiter-routing-mechanics-automated-bots-split-routes-price-impact.html)
- [SOL grid trading bot: SOL/USDC setup and spacing](129-sol-grid-trading-bot-sol-usdc-setup-spacing-jupiter.html)
- [Grid fee break-even calculator](../tools/grid-fee-breakeven-calculator.html)

For automated Solana strategies that send many swaps through DEX execution, OpenGrid also offers a non-custodial Solana volume bot that runs live atomic buy-and-sell cycles from the user's own wallet: [opengrid.us/volume-bot](https://opengrid.us/volume-bot).

## Frequently Asked Questions

### What is a Jupiter grid trading bot?

It is a grid trading bot on Solana that sends each grid swap through Jupiter, the Solana DEX aggregator. The grid logic decides when to buy or sell at preset levels, and Jupiter routes the swap across available liquidity.

### Is a Jupiter grid trading bot the same as a grid bot for the JUP token?

No. A grid bot for the JUP token trades JUP as the asset. A Jupiter grid trading bot uses Jupiter as the execution route and can trade other Solana pairs, such as SOL/USDC.

### How wide should grid levels be on Solana?

Wide enough that the percentage step exceeds round-trip costs, including swap fees, price impact, slippage, and network fees. If the step is smaller than those costs, completed round trips can lose money.

### Does routing through Jupiter remove fees and slippage?

No. Aggregation can find a better route across liquidity sources, but swap fees, price impact, slippage, and Solana network fees still apply.

### Can a Jupiter grid bot be non-custodial?

Yes, if the signing key stays under the user's control, for example in a policy signer in the user's own cloud account that checks each transaction before signing. OpenGrid uses this model on Solana, with keys in the user's own AWS Policy Signer.

### Can I test a Jupiter grid bot before using real funds?

Yes. Paper trading runs the same grid settings against live prices with simulated funds. OpenGrid offers free Solana paper trading grid bots.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
