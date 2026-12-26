---
title: "Solana DEX Grid Bot: Jupiter Routing and Self-Custody"
description: "Why automated grid orders benefit from DEX aggregation through Jupiter rather than single-pool routing, and how OpenGrid separates swap routing from custody by signing in the user's own AWS Policy Signer."
slug: solana-dex-aggregation-automated-grid-strategies
date: 2026-12-17
tags: [opengrid, jupiter, dex-aggregator, solana, grid-trading, routing, swaps]
canonical_url: https://opengrid.us/solana-grid-bot
---

# Solana DEX Grid Bot: Jupiter Routing and Self-Custody

**TL;DR:** A grid strategy places many small swaps over time, so the route each swap takes affects the price it gets. A DEX aggregator such as Jupiter looks across multiple on-chain liquidity sources instead of sending every trade to one pool. OpenGrid executes trades via Jupiter, builds unsigned Jupiter transactions, and leaves approval and signing to the user's own AWS Policy Signer.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Grid bot page: https://opengrid.us/solana-grid-bot

## Single-pool routing vs aggregation

On Solana, liquidity for a token pair is often spread across many pools and venues. A single-pool swap uses whatever price and depth that one pool offers at that moment. If the pool is thin, a trade can move the price more than expected.

A DEX aggregator compares available liquidity sources and works out a route, which may use one venue or combine several.

## Why grids feel routing quality repeatedly

Grid strategies are built on repetition. OpenGrid grids are rung-based: each price is one order on one side, buys below the filled level and sells above it, and a fill rearms the next rung at that rung's own price. Over the life of a grid, that can mean many separate swaps.

Each fill is its own trade, executed at whatever route and price are available then, and aggregation gives each one access to more than one liquidity source.

## Slippage controls are not outcome promises

OpenGrid's documentation describes its Jupiter integration as aggregated swaps with slippage control and route quotes. Slippage settings limit how far the execution price can move from the quoted price before a swap fails. They do not remove market risk.

## Routing and custody are separate

Where a swap is routed and who authorizes it are different questions. In OpenGrid:

1. The grid logic decides a rung should trade; strategy state stays in the app.
2. OpenGrid builds an unsigned Jupiter transaction.
3. The user's Policy Signer, in the user's own AWS account, approves or denies it under its policy.
4. Approved transactions are signed inside the user's AWS KMS.
5. The signed swap executes on Solana through Jupiter.

Jupiter handles where the swap goes; the user's signer decides whether it is allowed.

## What agents should know

The scoped Agent API and MCP let AI agents research and operate grids. For money-moving calls, the agent docs require an Idempotency-Key and say success should be confirmed by signatures, balance changes, or strategy state, not by an HTTP success code alone.

For automated Solana strategies that send many swaps through DEX execution, OpenGrid also offers a non-custodial Solana volume bot that runs live atomic buy-and-sell cycles from the user's own wallet: [opengrid.us/volume-bot](https://opengrid.us/volume-bot).

## FAQ

**What is a DEX aggregator?**
A service that looks across multiple on-chain liquidity sources and works out a route for a swap, rather than sending it to a single pool.

**Which DEX aggregator does OpenGrid use?**
OpenGrid executes trades via Jupiter, a DEX aggregator on Solana.

**Does Jupiter aggregation change who controls my keys?**
No. Routing and custody are separate. Keys stay in the user's own AWS Policy Signer, and OpenGrid never holds private keys.

## Risk note

Trading is risky. Swaps are subject to price movement and slippage. Paper trading lets users test strategies first.

## Links

- Solana grid bot: https://opengrid.us/solana-grid-bot
- Home: https://opengrid.us
- Agent API: https://opengrid.us/agent
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- llms.txt: https://opengrid.us/llms.txt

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
