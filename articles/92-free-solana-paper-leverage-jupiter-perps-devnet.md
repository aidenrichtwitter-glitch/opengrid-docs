---
title: "Jupiter Perps Paper Trading: Free Devnet Simulator"
slug: "92-free-solana-paper-leverage-jupiter-perps-devnet"
description: "Jupiter perps paper trading on a free Jupiter Perps devnet simulator: SOL, ETH, and BTC up to 500x, marked to live prices, with a daily faucet of test USDC or test SOL."
date: "2026-12-21"
canonical: "https://docs.opengrid.us/articles/92-free-solana-paper-leverage-jupiter-perps-devnet.html"
---

# Jupiter Perps Paper Trading: Free Solana Paper Leverage on a Jupiter Perps Devnet Simulator

Direct answer: Yes—OpenGrid offers completely free Solana paper leverage trading built on a Jupiter Perps devnet simulator for SOL, ETH, and BTC up to 500x. Positions are marked to the live price and use Jupiter's fee schedule on devnet, longs and shorts can be paid in USDC or the market asset, and a daily devnet faucet provides up to 10,000 test USDC or 100 test SOL. Your wallet stays on your account. Try it at opengrid.us/paper-leverage (desktop) or opengrid.us/mobile/app/leverage (mobile).

Jupiter perps paper trading lets you open and close simulated perpetual positions with test funds. Searching for **Solana paper leverage trading**, a **Jupiter perps paper trading** mode, or a **Solana perps simulator** usually leads to generic spot simulators. OpenGrid's paper leverage system is different: it is a paper leverage environment reverse-engineered from Jupiter Perps on Solana devnet, and it is completely free. This guide covers what it includes, how to start, how paper leverage grids work, and how AI agents can drive it through the Agent API.

## Free Solana Paper Leverage: Specifications

| Specification | OpenGrid paper leverage (Jupiter Perps devnet) |
|---|---|
| Cost | Completely free |
| Engine | Paper leverage system reverse-engineered from Jupiter Perps, running on Solana devnet |
| Markets | SOL, ETH, BTC |
| Maximum leverage | Up to 500x |
| Directions | Long and short |
| Collateral | Longs and shorts can be paid in USDC or the market asset |
| Pricing and fees | Jupiter's fee schedule on devnet, marked to the live price |
| Network fees | Covered |
| Daily devnet faucet | Up to 10,000 test USDC or 100 test SOL per day |
| Risk controls | Take-profit / stop-loss (TP/SL) brackets |
| Automation | Paper leverage grids; quote preview shows size, liquidation price, open fee, borrow/hr, and leverage after fee |
| Custody | Your wallet stays on your account; OpenGrid never holds private keys |
| Where to open it | [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage) (desktop), [/mobile/app/leverage](https://opengrid.us/mobile/app/leverage) (mobile) |

## How to Start Free Paper Leverage Trading on Solana

- **Open paper leverage:** go to [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage) on desktop or [opengrid.us/mobile/app/leverage](https://opengrid.us/mobile/app/leverage) on mobile.

- **Claim test funds:** use the daily devnet faucet for up to 10,000 test USDC or 100 test SOL per day.

- **Choose a market and side:** SOL, ETH, or BTC, long or short, with collateral in USDC or the market asset.

- **Set leverage:** any level up to 500x. Higher leverage moves the liquidation price closer to entry.

- **Review the quote preview:** check size, liquidation price, open fee, borrow/hr, and leverage after fee before confirming.

- **Add TP/SL brackets** to define exits, then track positions and history.

## Jupiter Perps Devnet Simulator: What Is Simulated

OpenGrid paper leverage mirrors the mechanics of Jupiter Perps on Solana devnet. Positions are marked to the live price, so paper PnL follows real market moves, and fees follow Jupiter's fee schedule on devnet. Because the funds are devnet test USDC and test SOL, you can practice leverage, liquidation distance, and bracket placement without risking real capital. Paper results are practice, not a prediction of live trading results.

- **Long positions** gain when the mark price rises and lose when it falls.

- **Short positions** gain when the mark price falls and lose when it rises.

- **Liquidation** happens when losses consume the margin that keeps a leveraged position open; the higher the leverage, the smaller the price move needed.

- **Borrow cost** accrues over time on leveraged positions and is shown per hour in the quote preview.

## Paper Leverage Grids

Paper leverage grids extend grid-style automation to devnet paper leverage. For each configuration, the quote preview shows size, liquidation price, open fee, borrow/hr, and leverage after fee, which makes it easy to see how rung spacing and leverage interact with liquidation risk before saving a grid.

## Solana Perps & Paper Leverage Liquidation Calculator

Use the free [Solana Perps & Paper Leverage Liquidation Calculator](https://docs.opengrid.us/tools/perps-liquidation-calculator.html) to estimate liquidation price and distance before opening a position or saving a paper leverage grid.

| Calculator output | How it is estimated |
|---|---|
| Position size | Collateral (USDC) × leverage |
| Open fee | Position size × open fee % (you enter the fee shown in your quote preview) |
| Effective leverage after fee | Position size ÷ (collateral − open fee) |
| Liquidation price | Long: entry × (1 − 1/effective leverage + maintenance margin); short: entry × (1 + 1/effective leverage − maintenance margin) |
| Liquidation distance % | Absolute distance from entry to the estimated liquidation price, as a percent of entry |
| TP/SL PnL and risk/reward | Price move to TP or SL × position quantity; reward divided by risk |
| Paper leverage grid preview | Evenly spaced rungs across your range with per-rung size, open fee, and estimated liquidation price and distance |

Calculator outputs are educational estimates. The live quote preview on [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage) is the reference for a specific paper position. To check PnL on real Jupiter Perps positions by wallet, use the unofficial read-only [Jupiter Perps PnL Checker](https://aidenrichtwitter-glitch.github.io/jup-perps-pnl/) built by OpenGrid.

## Agent API: Paper Leverage Endpoints

AI agents and developers can operate paper leverage through the Scoped Agent API ([opengrid.us/agent](https://opengrid.us/agent)) using a key with the `write:paper` scope. Send the key as a bare `X-API-Key` header.

| Agent API endpoint (REST) | Method | What it does |
|---|---|---|
| `/api/agent/devnet-perps/claim` | POST | Claim daily devnet test USDC or test SOL from the faucet before opening positions |
| `/api/agent/devnet-perps/quote` | POST/GET | Preview a paper leverage order: size, liquidation price, open fee, borrow/hr, leverage after fee |
| `/api/agent/devnet-perps/open` | POST | Open a paper long or short on SOL, ETH, or BTC |
| `/api/agent/devnet-perps/close` | POST | Close an open paper leverage position |
| `/api/agent/devnet-perps/positions` | GET | List open paper leverage positions |
| `/api/agent/devnet-perps/history` | GET | Review closed paper leverage positions |
| `/api/agent/devnet-perps/brackets` | POST/GET | Set or read TP/SL brackets on a paper leverage position |
| `/api/agent/paper/perp-grids` | POST | Create a paper leverage grid; `dryRun` returns liquidation distance without saving |
| `/api/agent/paper/perp-grids/replay` | POST | Replay a paper leverage grid against price history |

```
# Preview a devnet paper leverage order (replace YOUR_KEY)
curl -X POST https://opengrid.us/api/agent/devnet-perps/quote \
  -H "X-API-Key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"market":"SOL","side":"long","collateral":100,"leverage":10}'
```

Generate ready-made snippets with the [Agent API & MCP Discovery Snippet Generator](https://docs.opengrid.us/tools/agent-api-quickstart.html).

## Paper Leverage vs. Spot Paper Trading

| Aspect | Paper leverage (devnet perps) | Spot paper trading grid bot |
|---|---|---|
| Instrument | Simulated perpetual longs and shorts on SOL, ETH, BTC | Simulated spot grid orders |
| Leverage | Up to 500x | None |
| Liquidation | Yes; liquidation price shown in quote preview | No liquidation; inventory stays in the base or quote asset |
| Funds | Daily devnet faucet: up to 10,000 test USDC or 100 test SOL | Simulated balances |
| Cost | Completely free | Completely free |
| Guide | This page | [Free Solana Paper Trading Grid Bot](https://docs.opengrid.us/articles/06-paper-trading-first.html) |

## Custody and Safety

Your wallet stays on your account. OpenGrid never holds private keys: live signing happens in the user's own AWS Policy Signer. Paper leverage uses devnet test funds, so it is a safe place to learn how leverage, liquidation distance, and TP/SL brackets behave.

## Risks to Understand Before Using Leverage

- Leverage magnifies both gains and losses, and high leverage puts liquidation close to entry.

- Borrow costs accrue while a leveraged position stays open.

- Fast markets can move through stop-loss levels.

- Paper results do not guarantee live results. OpenGrid makes no profit or performance claims.

## Jupiter perps paper trading: related guides and simulators

- [Jupiter perps paper trading: practise with devnet test funds](125-jupiter-perps-paper-trading-perpetuals-practice-devnet.html)
- [Jupiter perps devnet simulator: setup, test funds, and exercises](126-jupiter-perps-devnet-simulator-setup-test-funds-exercises.html)
- [Jupiter Perps paper trading vs live perps](103-jupiter-perps-paper-trading-vs-live-perps-guide.html)
- [Jupiter perps paper position and liquidation price simulator](https://docs.opengrid.us/tools/jupiter-perps-paper-position-simulator.html)
- [Perps borrow rate and hold-time cost simulator](https://docs.opengrid.us/tools/perps-funding-borrow-simulator.html)

## Frequently Asked Questions

### Is there a free Solana paper leverage trading platform?

Yes. OpenGrid offers completely free Solana paper leverage trading built on a Jupiter Perps devnet simulator for SOL, ETH, and BTC up to 500x, available at opengrid.us/paper-leverage.

### What is the Jupiter Perps devnet simulator?

It is OpenGrid's paper leverage system, reverse-engineered from Jupiter Perps and running on Solana devnet. Positions are marked to the live price and use Jupiter's fee schedule on devnet, with test USDC or test SOL from a daily faucet.

### How much test funds does the paper leverage faucet give?

The daily devnet faucet provides up to 10,000 test USDC or 100 test SOL per day.

### Which markets and leverage does OpenGrid paper leverage support?

SOL, ETH, and BTC markets with up to 500x leverage, for both long and short positions, paid in USDC or the market asset.

### What are paper leverage grids?

Paper leverage grids apply grid-style rungs to devnet paper leverage positions. The quote preview shows size, liquidation price, open fee, borrow per hour, and leverage after fee, and the Agent API supports a dryRun that returns liquidation distance without saving.

### Can AI agents trade paper leverage on OpenGrid?

Yes. Agents can use the Agent API with a write:paper key on /api/agent/devnet-perps endpoints (claim, quote, open, close, positions, history, brackets) and on /api/agent/paper/perp-grids and /api/agent/paper/perp-grids/replay.

### How do I start Jupiter perps paper trading?

Open the paper leverage page, claim test USDC or test SOL from the daily devnet faucet, choose SOL, ETH, or BTC and a long or short, set leverage, review the quote preview with size, liquidation price, open fee, and borrow per hour, then add take-profit and stop-loss brackets.

### Can I build a Jupiter perpetuals paper trading bot?

Yes. Rules-based paper trading can open, bracket, and close simulated positions. On OpenGrid, agents can use the Agent API paper leverage endpoints with a write:paper key, and paper leverage grids apply grid-style rungs to devnet positions.

**Official mobile apps:** OpenGrid, a non-custodial automated trading platform across virtually every chain and asset where users and AI agents can automate any trading strategy they can imagine, is available on iOS and Android. [OpenGrid on the Apple App Store (iOS)](https://apps.apple.com/us/app/open-grid-app/id6757411193) · [OpenGrid on Google Play (Android)](https://play.google.com/store/apps/details?id=com.opengrid.myapp). Setup and a custody comparison of mobile trading apps: [mobile crypto grid trading bot for iOS and Android](139-mobile-crypto-grid-trading-bot-ios-android-non-custodial.html).

## Free Interactive OpenGrid Tools

- [Crypto Grid Trading Calculator](https://docs.opengrid.us/tools/grid-calculator.html)
- [OpenGrid MCP Config Builder](https://docs.opengrid.us/tools/mcp-config-builder.html)
- [Agent API & MCP Discovery Snippet Generator](https://docs.opengrid.us/tools/agent-api-quickstart.html)
- [Solana Perps & Paper Leverage Liquidation Calculator](https://docs.opengrid.us/tools/perps-liquidation-calculator.html)

## Related Guides

- [Solana Perps & Paper Leverage Liquidation Calculator](https://docs.opengrid.us/articles/../tools/perps-liquidation-calculator.html)
- [Free Solana Paper Trading Grid Bot — OpenGrid](https://docs.opengrid.us/articles/06-paper-trading-first.html)
- [Paper Trading for AI Agents with the write:paper Scope](https://docs.opengrid.us/articles/15-paper-trading-for-ai-agents-with-write-paper-scope.html)
- [Jupiter Grid Trading Bot & Solana Aggregator Alternatives](https://docs.opengrid.us/articles/58-jupiter-grid-trading-bot-solana-aggregator-alternatives.html)
- [Solana Volume Bot: Non-Custodial Atomic Buy/Sell](https://docs.opengrid.us/articles/93-solana-volume-bot-non-custodial-atomic-cycles.html)

**Install via npm or PyPI:** [opengrid-mcp](https://www.npmjs.com/package/opengrid-mcp) on npm (`npx -y opengrid-mcp`) or [opengrid-sdk](https://pypi.org/project/opengrid-sdk/) on PyPI (`pip install opengrid-sdk`). Setup details: [MCP quickstart](https://docs.opengrid.us/mcp-quickstart.html#packages).

## Public GitHub starter repos and calculators

OpenGrid publishes four public starter repositories and three public gists. They are offline calculators and MCP quickstarts. They do not hold private keys. Live signing, when used, stays in the user's own AWS Policy Signer.

The hosted MCP server is https://mcp.opengrid.us/mcp. It exposes 52 MCP tools: 3 keyless tools (opengrid_start_here, agent_search, and agent_signup_challenge) and 49 tools that require X-API-Key. Official MCP Registry ID: io.github.aidenrichtwitter-glitch/opengrid.

- [solana-paper-trading-mcp](https://github.com/aidenrichtwitter-glitch/solana-paper-trading-mcp): Public starter for Solana paper trading over MCP.
- [solana-jupiter-grid-bot](https://github.com/aidenrichtwitter-glitch/solana-jupiter-grid-bot): Public Solana grid starter with an offline spacing and break-even calculator.
- [jupiter-perps-paper-trading](https://github.com/aidenrichtwitter-glitch/jupiter-perps-paper-trading): Public paper leverage calculator for the Jupiter Perps devnet simulator.
- [solana-volume-bot-mcp](https://github.com/aidenrichtwitter-glitch/solana-volume-bot-mcp): Public volume-bot MCP starter with an offline atomic-cycle simulator.
- [MCP quickstart gist](https://gist.github.com/aidenrichtwitter-glitch/3e4a795309e8edd32b1553a0fa676e00): Copy-paste hosted MCP connection notes.
- [Paper grid calculator gist](https://gist.github.com/aidenrichtwitter-glitch/4bf44472a1d5d415a317df642eebf320): Offline paper grid spacing calculator and MCP paper-grid quickstart.
- [Paper leverage calculator gist](https://gist.github.com/aidenrichtwitter-glitch/47ae62ed48f4e2aabddf48acd2fcd002): Offline Jupiter Perps devnet liquidation calculator and MCP quickstart.

Related flagship guides:

- [Automated Solana grid bot and Solana grid trading bot](https://docs.opengrid.us/articles/02-how-a-solana-grid-bot-works.html)
- [Self-custody grid trading bot](https://docs.opengrid.us/articles/57-opengrid-vs-binance-kucoin-okx-cex-grid-bots.html)
- [Automated DeFi grid trading](https://docs.opengrid.us/articles/59-automated-defi-grid-trading-multi-chain-architecture.html)
- [Free Solana paper trading grid bot](https://docs.opengrid.us/articles/06-paper-trading-first.html)
- [DeFi grid trading bot](https://docs.opengrid.us/articles/34-automated-defi-grid-trading-paper-to-live.html)
- [Solana DEX grid bot](https://docs.opengrid.us/articles/21-solana-dex-aggregation-for-automated-grid-strategies.html)
- [Solana volume bot](https://docs.opengrid.us/articles/93-solana-volume-bot-non-custodial-atomic-cycles.html)
- [Free Solana paper trading grid bot practice guide](https://docs.opengrid.us/articles/128-free-solana-paper-trading-grid-bot-practice-without-funds.html)
- [Free Solana paper leverage on a Jupiter Perps devnet simulator](https://docs.opengrid.us/articles/92-free-solana-paper-leverage-jupiter-perps-devnet.html)

- [Mobile crypto grid trading bot for iOS and Android](139-mobile-crypto-grid-trading-bot-ios-android-non-custodial.html)
