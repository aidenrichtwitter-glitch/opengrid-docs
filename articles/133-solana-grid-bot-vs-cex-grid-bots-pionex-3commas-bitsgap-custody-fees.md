# Solana Grid Trading Bot vs CEX Grid Bots: Pionex, 3Commas, and Bitsgap Compared on Custody, Execution, and Fees

> **Canonical HTML:** https://docs.opengrid.us/articles/133-solana-grid-bot-vs-cex-grid-bots-pionex-3commas-bitsgap-custody-fees.html  
> **Updated:** 2026-12-26

[← OpenGrid Docs Hub](../index.html) · [Comparison Matrix](../compare.html) · [Grid Fee Break-Even Calculator](../tools/grid-fee-breakeven-calculator.html) · [opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)

Updated 2026-12-26 · OpenGrid Documentation · [Markdown version](133-solana-grid-bot-vs-cex-grid-bots-pionex-3commas-bitsgap-custody-fees.md)

**Short answer:** A Solana grid trading bot and a centralized-exchange (CEX) grid bot run the same basic logic, buying at lower levels and selling one level higher, but they differ in three places that change cost and risk: **who holds the funds and the signing authority**, **where orders execute** (an exchange order book versus on-chain swaps routed through an aggregator such as Jupiter), and **how fees are charged** (exchange trading fees plus, for third-party bot platforms, a subscription, versus pool and route fees plus Solana network fees). Pionex is an exchange with built-in bots, so funds sit in the exchange account. 3Commas and Bitsgap are cloud bot platforms that trade on connected exchange accounts through API keys. A non-custodial Solana grid bot such as OpenGrid keeps assets under the user's control and signs live transactions in the AWS KMS Policy Signer (Policy Vault) deployed in the user's own cloud account, with no browser or mobile wallet connection. This guide compares the models, puts their costs on one basis, and lists when each model fits.

## 1. The four grid bot models at a glance

"CEX grid bot" covers two different products. Some exchanges run grid bots inside the exchange itself. Other companies sell bot software that connects to one or more exchanges. A Solana grid bot is a third design: it trades on-chain liquidity and never opens an exchange account. The table separates these models before comparing details.

**As of Dec 26, 2026.** Competitor custody, execution, and fee figures in the tables below are a dated snapshot and can change; check each vendor's own page before relying on them.

| Model | Examples | Where funds sit | What authorizes trades | Where orders execute |
|---|---|---|---|---|
| Exchange-native grid bot | Pionex; built-in grid bots on large exchanges | The user's account at that exchange | The exchange, under the account login | The exchange's own order book |
| Third-party cloud bot platform | 3Commas, Bitsgap | The user's account at each connected exchange | Exchange API keys the user creates and gives to the platform | The order book of the connected exchange |
| Non-custodial Solana grid bot | OpenGrid | The user's own Solana wallet | The user's own AWS Policy Signer, which approves or denies transactions under policy rules | On-chain Solana liquidity, routed through Jupiter |
| Self-hosted open-source bot | Community grid scripts and frameworks | Depends on setup; often a hot wallet key on the server | Whatever key the operator configures | Depends on the connector (exchange API or on-chain) |

Shorter product-by-product pages cover individual alternatives: [Pionex alternative](50-opengrid-vs-pionex-custodial-grid-bots.html), [3Commas and Bitsgap API-key bots](51-opengrid-vs-3commas-bitsgap-api-key-bots.html), and [exchange-native grid bots](57-opengrid-vs-binance-kucoin-okx-cex-grid-bots.html). This page focuses on the mechanics that decide cost and custody.

## 2. Custody: exchange balances and API keys vs a user-owned AWS Policy Signer

Custody answers one question: who can move the funds while the bot runs? A grid bot can run for weeks and can end up holding the base asset if price falls through the range, so the answer matters for the whole time the bot is active, not only when it trades.

| Custody question | Pionex (exchange-native) | 3Commas / Bitsgap (API-key platforms) | OpenGrid (non-custodial Solana) |
|---|---|---|---|
| Who holds the assets? | The exchange | The connected exchange | The user's own wallet |
| Does the bot service receive a secret that can trade? | Not applicable; the bot is part of the exchange | Yes, an exchange API key with trade permission | No private key and no exchange API key; OpenGrid builds unsigned transactions |
| Who decides whether a trade is signed? | The exchange | The platform, within the API key's permissions | The user's AWS Policy Signer, under rules the user controls |
| How is access revoked? | Account controls at the exchange | Delete or rotate the exchange API key | Change or disable the signer policy in the user's own cloud account |
| Main custody risk to manage | Exchange counterparty and withdrawal risk | Exchange counterparty risk plus API key leakage or over-broad permissions | Security of the user's own signer, policy rules, and wallet |
| Withdrawals | Through the exchange | Through the exchange | Assets never leave the user's wallet to trade |

Neither model removes risk. A non-custodial design moves responsibility for key security and policy configuration to the user. A custodial or API-key design moves responsibility for safeguarding funds to the exchange and, for API keys, to the bot platform's handling of those keys. For the key-management side, see [AWS KMS vs hot wallets for automated trading](20-aws-kms-vs-hot-wallets-for-automated-crypto-trading.html) and [custodial vs non-custodial grid bots](07-custodial-vs-non-custodial-grid-bots.html).

### 2.1 What an exchange API key can and cannot do

Exchange API keys carry permissions chosen when the key is created, commonly read and trade, and on some exchanges transfer or withdrawal. A bot platform needs trade permission to place grid orders. Good practice on API-key platforms is to disable withdrawal permission, restrict the key to known IP addresses where the exchange supports it, and rotate keys periodically. The platform's help pages list which permissions each exchange connection requires.

### 2.2 What the AWS Policy Signer model changes

In the OpenGrid model, the grid engine decides what to trade and builds an unsigned Solana transaction. The user's own AWS Policy Signer decides whether to sign it. OpenGrid never holds private keys. AI agents that use OpenGrid receive scoped, revocable API keys that cannot export private keys or change signer settings. The trade-off is setup: the user runs the signer in their own cloud account before live trading.

## 3. Execution: centralized order books vs on-chain Jupiter routing

The second difference is how a grid level turns into a fill.

| Execution detail | CEX grid bot (order book) | Solana grid bot (Jupiter routing) |
|---|---|---|
| Order placement | Limit orders rest on the book at each grid level | The bot watches price and submits a swap when price crosses a level |
| Fill price | The limit price, if the order fills; partial fills are possible | The route's quoted price at execution, bounded by a slippage tolerance |
| Maker vs taker | Resting orders usually pay maker fees; market exits pay taker fees | No maker/taker distinction; each swap pays pool and route costs |
| Failure mode | Order not filled, partially filled, or cancelled | Transaction fails or expires if price moves beyond tolerance or it does not land |
| Cost per attempt | Usually no fee for unfilled or cancelled orders | A failed transaction can still pay network and priority fees |
| Market coverage | Pairs listed on the exchange | Solana tokens with routable on-chain liquidity, including tokens not listed on exchanges |
| Price source | The exchange's own book | On-chain pool prices aggregated across venues |

Because a Solana grid bot swaps rather than resting orders, its fills depend on the route quoted at that moment. Route choice, split routes, and price impact are covered in [Jupiter routing mechanics for automated bots](119-jupiter-routing-mechanics-automated-bots-split-routes-price-impact.html), and landing behaviour in [Solana transaction landing and priority fees](113-solana-transaction-landing-compute-units-priority-fees-jito-tips.html).

## 4. Fee structures: what each model charges

Fees come in different units, so the comparison starts by listing each charge and its unit. Figures below are as published on the cited pages and can change; check the vendor page before relying on them.

| Charge | Pionex | 3Commas | Bitsgap | OpenGrid |
|---|---|---|---|---|
| Bot or platform fee | Grid bots have no separate usage fee; trading fees apply when orders fill (fee summary citing Pionex help center, checked 2026-10-11) | Subscription: Starter $20, Pro $50, Expert $140 per month (3Commas help center[](https://help.3commas.io/en/articles/8420093-available-subscription-plans), checked 2026-12-26) | Subscription: Basic $29, Advanced $69, Pro $149 per month on monthly billing; lower per month on annual billing (Bitsgap pricing[](https://bitsgap.com/pricing), checked 2026-12-26) | OpenGrid pricing[](https://opengrid.us/pricing) states 0% trading fees with a subscription; Premium monthly 0.1 SOL per 30-day access window, Premium lifetime 1 SOL one-time |
| Active grid bots | Set by the exchange | 2 on Starter, 10 on Pro, 1,000 on Expert | 3 on Basic, 10 on Advanced, 50 on Pro | Set in the product |
| Trading fee per fill | Spot 0.05% maker and taker for regular (VIP 0) users, per the same fee summary | The connected exchange's own trading fees | The connected exchange's own trading fees | Pool and route costs on each Jupiter swap |
| Network fees | None per trade; withdrawal fees apply when moving funds out | None per trade; withdrawal fees apply at the exchange | None per trade; withdrawal fees apply at the exchange | Solana base fee of 5,000 lamports per signature plus any priority fee, per transaction |
| Price impact | Spread and book depth on the exchange | Spread and book depth on the exchange | Spread and book depth on the exchange | Route price impact, larger on thin pools |
| Demo or paper mode | Varies | Free plan allows no real trading; backtests available on paid plans | Free plan lists 20 active bots in demo mode | Solana paper trading grid bots are completely free |

Two points follow. First, a subscription is a fixed cost per month, so its share of each round trip falls as the number of round trips and the capital grow. Second, percentage trading costs scale with trade size, while Solana network fees are fixed per transaction and matter most for small fills.

## 5. Putting costs on one basis: net result per round trip

A round trip is one buy fill and the matching sell fill one level up. Comparing models means computing the net result of one round trip after every cost.

```
CEX net per round trip (%) = grid step (%) − buy fee (%) − sell fee (%) − subscription cost per round trip (%)

Solana net per round trip (%) = grid step (%) − 2 × (swap fee + price impact) (%) − 2 × network fee per transaction ÷ value per fill (%)
```

The subscription cost per round trip is the monthly subscription divided by the number of round trips completed that month, expressed as a percentage of the value per fill.

### 5.1 Worked example (illustrative inputs)

Inputs: a 1.00% grid step, $100 per fill, 150 completed round trips per month, SOL at $150, priority fee 0.0001 SOL per transaction. CEX case A uses a 0.05% fee per fill and no subscription. CEX case B uses a 0.10% exchange fee per fill plus a $29 monthly subscription. Solana case uses 0.10% swap fee and 0.05% price impact per fill. These are example inputs for the arithmetic, not quotes or results.

| Item | CEX case A: 0.05% per fill, no subscription | CEX case B: 0.10% per fill + $29/month | Solana via Jupiter |
|---|---|---|---|
| Gross step per round trip | $1.0000 | $1.0000 | $1.0000 |
| Trading fees, both legs | $0.1000 | $0.2000 | $0.2000 (swap fee) |
| Price impact, both legs | Included in book price | Included in book price | $0.1000 |
| Network fees, both legs | $0 | $0 | 2 × 0.000105 SOL × $150 = $0.0315 |
| Subscription per round trip | $0 | $29 ÷ 150 = $0.1933 | Depends on plan; shown separately below |
| Net per round trip | $0.9000 (0.90%) | $0.6067 (0.61%) | $0.6685 (0.67%) before any subscription |
| Break-even grid step | 0.10% | 0.39% | 0.33% |

The example shows why subscription amortization matters: at 150 round trips a month on $100 fills, a $29 subscription costs about as much per round trip as the trading fees themselves. At 600 round trips a month it would fall to about $0.048 per round trip.

### 5.2 How subscription cost per round trip changes with activity

| Round trips per month | $20 subscription | $29 subscription | $50 subscription | 0.1 SOL subscription (SOL at $150 = $15) |
|---|---|---|---|---|
| 50 | $0.4000 | $0.5800 | $1.0000 | $0.3000 |
| 150 | $0.1333 | $0.1933 | $0.3333 | $0.1000 |
| 300 | $0.0667 | $0.0967 | $0.1667 | $0.0500 |
| 600 | $0.0333 | $0.0483 | $0.0833 | $0.0250 |
| 1,200 | $0.0167 | $0.0242 | $0.0417 | $0.0125 |

More round trips do not mean more profit. Tighter grids trade more often but earn less per round trip, and a grid that trades often in a trending market can still lose on inventory. The table only shows how a fixed monthly cost spreads across activity.

### 5.3 How fill size changes Solana network cost

| Value per fill | Network cost per fill (0.000105 SOL at $150) | As % of fill | Break-even step with 0.15% swap fee + impact per side |
|---|---|---|---|
| $10 | $0.01575 | 0.1575% | 0.615% |
| $25 | $0.01575 | 0.0630% | 0.426% |
| $50 | $0.01575 | 0.0315% | 0.363% |
| $100 | $0.01575 | 0.0158% | 0.332% |
| $500 | $0.01575 | 0.0032% | 0.306% |

On a CEX order book, per-trade network cost is zero, so small fills are not penalized by fixed fees. On Solana, very small fills carry a larger fixed-cost share. Full derivations are in [Solana grid bot fees, slippage, and priority fee math](106-solana-grid-bot-fees-slippage-priority-fee-math.html).

## 6. Interactive round-trip cost comparison

This calculator runs in the browser. It compares the net result of one round trip for a CEX grid (fee per fill plus an optional monthly subscription) and a Solana grid routed through Jupiter (swap fee, price impact, and network fees). Inputs are assumptions you choose; outputs are arithmetic, not quotes, forecasts, or results.

| Calculator input | Default |
|---|---|
| Grid step (%) | 1 |
| Value per fill (USD) | 100 |
| Completed round trips per month | 150 |
| CEX trading fee per fill (%) | 0.1 |
| CEX bot subscription per month (USD) | 29 |
| Solana swap fee + price impact per fill (%) | 0.15 |
| Solana priority fee per transaction (SOL) | 0.0001 |
| SOL price (USD) | 150 |
| Solana bot subscription per month (USD, optional) | 0 |


For spacing and break-even calculations on Solana inputs, use the [grid fee break-even calculator](../tools/grid-fee-breakeven-calculator.html) and the [grid calculator](../tools/grid-calculator.html).

## 7. Rebalancing, range exits, and inventory

Grid logic is similar across models, but the cost of adjusting a grid differs.

| Event | CEX grid bot | Solana grid bot |
|---|---|---|
| Price falls through the lower bound | Grid holds the base asset bought on the way down; open buy orders may remain | Grid holds the base token bought on the way down |
| Price rises through the upper bound | Grid holds the quote asset after selling the base | Grid holds the quote token (for example USDC) after selling |
| Initial inventory | Often buys part of the base asset at market when the bot starts, paying taker fees | Depends on setup; any initial swap pays route costs and network fees |
| Moving the range (trailing or resetting) | Cancels and replaces resting orders; usually no fee for cancellations | Changes bot settings; any inventory adjustment is a swap with route and network costs |
| Stop-loss exit | Market sell of remaining base asset at taker fee | Swap of remaining base token, paying route costs, impact, and network fees |

Inventory risk is the largest risk for spot grids on either model: a grid that buys all the way down holds an asset that has fallen. Stop-loss and trailing rules are covered in [grid bot stop-loss, take-profit, and trailing bounds](123-grid-bot-stop-loss-take-profit-trailing-grid-bounds-breakouts.html).

## 8. When each model fits

| Situation | Model that usually fits | Why |
|---|---|---|
| You already keep funds on an exchange and trade its listed pairs | Exchange-native grid bot | No extra platform, resting limit orders, no per-trade network fee |
| You trade several exchanges from one dashboard | Third-party API-key platform | One interface across connected exchanges, at the cost of a subscription and API key management |
| You want assets to stay in your own wallet | Non-custodial Solana grid bot | Funds stay in the user's wallet; signing is controlled by the user's own signer policy |
| You want to run a grid on tokens that are not listed on exchanges | Solana grid bot | On-chain routing reaches tokens with Solana liquidity |
| You run very small fills | CEX grid bot, or larger Solana fills | Fixed Solana network fees are a larger share of small fills |
| You want an AI agent to run or monitor grids through scoped tools | Platform with a scoped agent interface | OpenGrid offers a scoped Agent API and a hosted MCP server with 52 tools |
| You want to test settings before committing funds | Any model with paper, demo, or backtest mode | OpenGrid Solana paper trading grid bots are free |

## 9. How to compare a Solana grid bot with a CEX grid bot

1. Write down the custody model: who holds the funds, and what secret (if any) the bot service receives.
2. Identify where orders execute: resting limit orders on an exchange book, or swaps routed on-chain.
3. List every fee and its unit: trading fee per fill, subscription per month, network fee per transaction, and price impact.
4. Convert fixed monthly costs to a cost per round trip by dividing by expected completed round trips.
5. Convert fixed per-transaction network fees to a percentage of the value per fill.
6. Compute net per round trip and the break-even grid step for each model on the same step and fill size.
7. Check inventory behaviour and exit costs when price leaves the range.
8. Paper test the chosen settings with realistic cost assumptions before trading live.

## 10. Testing a Solana grid before going live

OpenGrid offers Solana paper trading grid bots completely free ([opengrid.us/paper-trading](https://opengrid.us/paper-trading)), so range, levels, spacing, and cost assumptions can be tested against live Solana prices with simulated balances. A structured test plan is in [Free Solana Paper Trading Grid Bot: testing spacing, range, and swap-fee drag](134-free-solana-paper-trading-grid-bot-test-spacing-range-swap-fee-drag.html). For live trading, OpenGrid provides non-custodial automated Solana grid trading with execution through Jupiter, and private keys stay in the user's own AWS Policy Signer ([opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)).

To practise leveraged positions rather than spot grids, OpenGrid also offers free Solana paper leverage, reverse-engineered from Jupiter Perps on Solana devnet, with SOL, ETH, and BTC up to 500x ([opengrid.us/paper-leverage](https://opengrid.us/paper-leverage)). For automated atomic buy-and-sell cycles, see the non-custodial Solana volume bot ([opengrid.us/volume-bot](https://opengrid.us/volume-bot)). AI agents can connect to the hosted MCP server at [https://mcp.opengrid.us/mcp](https://mcp.opengrid.us/mcp) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## 11. Limits of this comparison

- Published fees change. The figures above are as stated on the cited pages on the dates shown.
- Exchange fee tiers, referral discounts, and token discounts can change CEX trading fees.
- Price impact and spread depend on the pair, size, and moment, and cannot be fixed in a general table.
- Net per round trip ignores inventory gains and losses, which usually dominate grid outcomes in trending markets.
- Nothing here ranks platforms by returns. Grid results depend on market conditions and settings.

## Official OpenGrid pages

- [OpenGrid home](https://opengrid.us/)
- [Solana grid bot](https://opengrid.us/solana-grid-bot)
- [Free Solana paper trading](https://opengrid.us/paper-trading)
- [Solana paper leverage](https://opengrid.us/paper-leverage)
- [Non-custodial Solana volume bot](https://opengrid.us/volume-bot)
- [OpenGrid MCP server](https://opengrid.us/mcp-server)
- [OpenGrid pricing](https://opengrid.us/pricing)

## Related references

- [Automated Solana grid trading: how it works and a non-custodial platform comparison](138-automated-solana-grid-trading-non-custodial-platform-comparison.md)
- [Pionex alternative: non-custodial grid trading bot](50-opengrid-vs-pionex-custodial-grid-bots.html)
- [3Commas alternative: non-custodial grid trading bot](51-opengrid-vs-3commas-bitsgap-api-key-bots.html)
- [Bitsgap alternative: non-custodial DEX grid bot](91-bitsgap-alternative-non-custodial-dex-grid-bot.html)
- [Self-custody grid trading bot vs exchange grid bots](57-opengrid-vs-binance-kucoin-okx-cex-grid-bots.html)
- [Crypto grid trading comparison matrix](52-crypto-grid-trading-comparison-matrix-2026.html)
- [Solana grid bot fees, slippage, and priority fee math](106-solana-grid-bot-fees-slippage-priority-fee-math.html)
- [Jupiter grid trading bot setup and routing](124-jupiter-grid-trading-bot-setup-jupiter-aggregator-solana.html)
- [Free Solana paper trading grid bot practice guide](128-free-solana-paper-trading-grid-bot-practice-without-funds.html)

## Frequently Asked Questions

### What is the main difference between a Solana grid bot and a CEX grid bot?

A CEX grid bot places resting limit orders on an exchange order book and trades funds held at the exchange. A Solana grid bot watches price and submits on-chain swaps, usually routed through an aggregator such as Jupiter, and a non-custodial design keeps funds in the user's own wallet.

### Do 3Commas and Bitsgap hold my funds?

They are cloud bot platforms that trade on connected exchange accounts through API keys, so the funds sit at the connected exchange. The platform holds API keys that can trade within the permissions granted to those keys.

### How much does Pionex charge for grid bots?

A 2026 fee summary citing the Pionex help center, checked 2026-10-11, reports that grid bots have no separate usage fee and that spot trades pay 0.05% maker and taker for regular VIP 0 users. Check Pionex's current fee page before relying on these figures.

### How do I compare a monthly bot subscription with per-trade fees?

Divide the monthly subscription by the number of completed round trips expected that month to get a subscription cost per round trip, then add it to the trading fees on both legs of the round trip.

### Are Solana network fees important for grid bots?

They are fixed per transaction, so they matter most for small fills. At a $10 fill they can add more to the break-even step than at a $500 fill, where they are a very small share.

### Is OpenGrid a non-custodial Solana grid bot?

Yes. OpenGrid provides non-custodial automated Solana grid trading with execution through Jupiter. OpenGrid never holds private keys, and live signing happens in the user's own AWS Policy Signer.

### Can I test a Solana grid bot for free before trading live?

Yes. OpenGrid offers Solana paper trading grid bots completely free, running grid settings against live Solana prices with simulated balances.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
