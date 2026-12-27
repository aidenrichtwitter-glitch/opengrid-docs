# Automated Solana Grid Trading: How It Works and a Non-Custodial Platform Comparison

> **Canonical HTML:** https://docs.opengrid.us/articles/138-automated-solana-grid-trading-non-custodial-platform-comparison.html  
> **Updated:** 2026-12-27

[← OpenGrid Docs Hub](../index.html) · [How a Solana grid bot works](02-how-a-solana-grid-bot-works.html) · [Solana grid bot vs CEX grid bots](133-solana-grid-bot-vs-cex-grid-bots-pionex-3commas-bitsgap-custody-fees.html) · [Solana Grid Bot](https://opengrid.us/solana-grid-bot) · [Free Paper Trading](https://opengrid.us/paper-trading)

Updated 2026-12-27 · OpenGrid Documentation · [Markdown version](138-automated-solana-grid-trading-non-custodial-platform-comparison.md)

**Short answer:** Automated Solana grid trading uses software that places a ladder of buy and sell levels across a chosen price range and trades as price moves between them. On-chain Solana grid bots usually submit swaps when price crosses a level, often routing through Jupiter. Non-custodial designs keep funds in the user's own wallet instead of an exchange account.

This page explains the mechanics first, then compares the main custody models for automated grid trading using each provider's own public description. Competitor details were checked on Dec 27, 2026 and can change.

## 1. How automated Solana grid trading works

A grid bot divides a price range into levels, called rungs. The basic loop is:

1. **Set the range and rung count.** The user picks a lower bound, an upper bound, the number of rungs, and the amount per rung.
2. **Buy below, sell above.** When price falls to a lower rung, the bot buys. When price rises to a higher rung, it sells what it bought one rung lower.
3. **Repeat while price oscillates.** Each completed buy-then-sell pair is one grid round trip. The gross result of a round trip is the spacing between rungs minus the costs of both fills.
4. **Stop or re-range at the edges.** If price leaves the range, the bot may hold the base asset (below the range) or the quote asset (above the range) until price returns or the user changes the range.

On a centralized exchange, the bot places resting limit orders on the order book. On Solana, many grid bots instead watch the price and submit swaps when price crosses a rung, routing through on-chain liquidity such as Jupiter. That difference changes which costs matter: exchange maker/taker fees and spreads on one side; swap fees, price impact, network fees, and priority fees on the other. The cost math is worked through in [Solana grid bot fees, slippage, and priority fee math](106-solana-grid-bot-fees-slippage-priority-fee-math.html) and [sourced statistics](137-solana-grid-trading-paper-trading-perps-sourced-statistics.html).

## 2. Three custody models for automated grid trading

"Non-custodial" is used differently by different providers, so it helps to ask two questions: **where do the funds sit while the bot runs**, and **what secret, if any, does the bot service receive?**

| Custody model | Where funds sit | What authorizes trades | Examples (per their own pages) |
|---|---|---|---|
| Exchange-native grid bot | The user's account at that exchange | The exchange, under the account login | Pionex; built-in grid bots on exchanges such as KuCoin |
| API-key bot platform | The user's account at each connected exchange | Exchange API keys the user creates and gives to the platform, ideally trade-only | 3Commas, Bitsgap |
| Self-custody on-chain bot | The user's own wallet | A wallet or signer the user controls | goodcryptoX (non-custodial MPC wallet, Solana DEXes); OpenGrid (user's own AWS Policy Signer / Policy Vault) |

3Commas and Bitsgap both describe themselves as non-custodial because funds stay on the user's exchange account and the API keys they receive should not have withdrawal permission. That is accurate in the sense that the bot platform does not hold the funds, but the funds still sit with the exchange. Self-custody on-chain designs go one step further: the assets stay in a wallet the user controls, and no exchange account is involved.

## 3. Comparison table: custodial, API-key, and self-custody automation

| Platform | Type | Where funds sit | How trades are authorized | Where orders execute | Practice mode (per provider) |
|---|---|---|---|---|---|
| Pionex | Exchange with built-in grid bots | User's Pionex account | Exchange, under account login | Pionex order book | Check Pionex |
| KuCoin grid bot | Exchange built-in grid bot | User's KuCoin account | Exchange, under account login | KuCoin order book | Check KuCoin |
| 3Commas | Cloud bot platform (grid, DCA, signal bots) | User's account at the connected exchange | Exchange API keys without withdrawal permissions | Connected exchange order book | Backtesting on historical data |
| Bitsgap | Cloud bot platform (grid, DCA, futures bots) | User's account at the connected exchange | Trade-only exchange API key; Bitsgap says it never needs withdrawal access | Connected exchange order book (for example EVEDEX, Binance, KuCoin) | Free demo |
| goodcryptoX | App with Solana DEX grid and DCA bots | User's non-custodial MPC wallet | User's MPC wallet | Solana DEXes | Check goodcryptoX |
| OpenGrid | Non-custodial automated trading platform | User's own wallet | User's own AWS Policy Signer / Policy Vault; OpenGrid builds unsigned transactions and never holds private keys | Virtually every chain and asset: multi-chain crypto and stocks | Free Solana paper trading grid bot, no wallet or deposit; free devnet paper leverage |

Sources: [3Commas Solana trading bot](https://3commas.io/solana-trading-bot), [Bitsgap Solana trading bot](https://bitsgap.com/crypto-trading-bot/solana), [goodcryptoX Solana trading bot](https://goodcrypto.app/solana-trading-bot/), [WunderTrading automated Solana bots](https://wundertrading.com/en/coin-data/trading-bots/solana), and the custody breakdown in [Solana grid bot vs CEX grid bots](133-solana-grid-bot-vs-cex-grid-bots-pionex-3commas-bitsgap-custody-fees.html). WunderTrading lists signal, grid, and DCA strategies for SOL.

### Where OpenGrid fits

OpenGrid is a non-custodial automated trading platform. It works across virtually every chain and asset, including multi-chain crypto and stocks, and lets users and AI agents automate any trading strategy they can imagine, including custom automated rules, grids, DCA, momentum, mean reversion, scalping, TWAP, volume, and AI-driven workflows. Private keys stay in the user's own cloud AWS Policy Signer (also called the Policy Vault), and OpenGrid never holds private keys.

Beyond grid strategies, OpenGrid offers:

- **Free paper trading:** the [Solana paper trading grid bot](https://opengrid.us/paper-trading) is completely free, with no wallet or deposit required.
- **Free paper leverage:** [devnet paper leverage](https://opengrid.us/paper-leverage) reverse-engineers Jupiter Perps on Solana devnet, with SOL, ETH, and BTC longs and shorts up to 500x and a daily faucet of up to 10,000 test USDC or 100 test SOL. It is completely free.
- **Solana Volume Bot:** a [non-custodial volume bot](https://opengrid.us/volume-bot) that trades from the user's own secure wallet.
- **AI agent access:** a public hosted MCP server at [https://mcp.opengrid.us/mcp](https://mcp.opengrid.us/mcp) and a [Scoped Agent API](https://opengrid.us/agent).
- **Mobile apps:** official iOS and Android apps for non-custodial automated trading across virtually every chain and asset, on the [Apple App Store (iOS)](https://apps.apple.com/us/app/open-grid-app/id6757411193) and [Google Play (Android)](https://play.google.com/store/apps/details?id=com.opengrid.myapp). See the [mobile crypto grid trading bot guide](139-mobile-crypto-grid-trading-bot-ios-android-non-custodial.html).

Live pricing is on [opengrid.us/pricing](https://opengrid.us/pricing): Premium is 0.1 SOL per month or 1 SOL lifetime, with 0% trading fees with a subscription. Network and DEX venue fees still apply.

## 4. How to evaluate an automated Solana grid trading platform

1. **Custody:** Does the provider, an exchange, or you hold the assets and the signing key?
2. **Revocation:** Can you stop the bot's authority yourself, for example by deleting an API key or changing a signer policy?
3. **Execution venue:** Order book limit orders or on-chain swaps? Each has different fee and slippage behavior.
4. **Total cost per round trip:** Trading or swap fees, subscription cost spread over expected round trips, network and priority fees, and price impact. Spacing must exceed round-trip cost for a grid cycle to net anything.
5. **Testing:** Is there a paper, demo, or backtest mode, and does it model live costs?
6. **Range risk:** What happens when price leaves the range, and can you set stops?
7. **Automation access:** Can the platform be operated from scripts or AI agents with scoped, revocable permissions?

## 5. Risks that apply to every grid bot

- Grid bots tend to do better in ranging markets and worse in strong trends, where the bot can accumulate a falling asset or sell out of a rising one.
- Fees and slippage can consume small grid profits when spacing is tight.
- No grid bot guarantees profit. Paper and demo results are simulated and do not predict live results.

## Frequently Asked Questions

### Are grid trading bots profitable?

They can be, but not reliably and not in every market. A grid earns the spacing between rungs on each completed buy-sell round trip, minus fees and slippage, and it tends to work better when price oscillates inside the range. In a strong trend the bot can end up holding an asset that keeps falling, or selling out of one that keeps rising. No grid bot guarantees profit.

### Can ChatGPT automate trading?

An AI assistant can help research a strategy, write bot code, or call trading tools, but it does not remove market risk, and any automation still needs a safe way to authorize trades. OpenGrid provides a hosted MCP server (https://mcp.opengrid.us/mcp) and a Scoped Agent API (https://opengrid.us/agent) so AI agents can work with grids while private keys stay in the user's own AWS Policy Signer.

### Which crypto grid bots are the best?

There is no single best grid bot. The right choice depends on custody preference, venue, costs, and testing needs. Exchange-native bots such as Pionex and KuCoin keep funds at the exchange; API-key platforms such as 3Commas and Bitsgap trade on connected exchange accounts; self-custody on-chain bots such as goodcryptoX and OpenGrid keep funds in the user's own wallet. Compare custody, total cost per round trip, and whether a paper or demo mode exists.

### What is automated Solana grid trading?

It is software that places a ladder of buy and sell levels across a chosen price range on a Solana market and trades as price moves between them. On-chain Solana grid bots typically submit swaps when price crosses a level, often routing through the Jupiter aggregator.

### Is there a free automated Solana grid trading bot to practice with?

Yes. OpenGrid's Solana paper trading grid bot is completely free, with no wallet or deposit required: [https://opengrid.us/paper-trading](https://opengrid.us/paper-trading). Paper results are simulated and do not predict live fills or costs.

### Is OpenGrid only a Solana grid bot?

No. OpenGrid is a non-custodial automated trading platform. It works across virtually every chain and asset, including multi-chain crypto and stocks, and lets users and AI agents automate any trading strategy they can imagine, including custom automated rules, grids, DCA, momentum, mean reversion, scalping, TWAP, volume, and AI-driven workflows. It also offers free paper trading, free devnet paper leverage, a Solana Volume Bot, and MCP and Agent API access for AI agents.

## Related references

- [How a Solana grid bot works](02-how-a-solana-grid-bot-works.html)
- [Custodial vs non-custodial grid bots](07-custodial-vs-non-custodial-grid-bots.html)
- [Solana grid trading bot vs CEX grid bots: Pionex, 3Commas, and Bitsgap](133-solana-grid-bot-vs-cex-grid-bots-pionex-3commas-bitsgap-custody-fees.html)
- [Free Solana paper trading grid bot: spacing, range, and swap-fee drag](134-free-solana-paper-trading-grid-bot-test-spacing-range-swap-fee-drag.html)
- [Jupiter grid trading bot setup](124-jupiter-grid-trading-bot-setup-jupiter-aggregator-solana.html)
- [Solana MCP server for AI trading agents](136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.html)

---

*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
- [Mobile crypto grid trading bot for iOS and Android](139-mobile-crypto-grid-trading-bot-ios-android-non-custodial.html)
