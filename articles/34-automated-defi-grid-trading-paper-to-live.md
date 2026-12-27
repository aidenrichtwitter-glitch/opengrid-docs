---
title: "DeFi Grid Trading Bot: Non-Custodial Paper-to-Live Guide"
description: "How to run a non-custodial grid bot: start with zero-key paper trading, set up your own policy signer, go live with signing under your control, and use a recovery checklist."
slug: 34-automated-defi-grid-trading-paper-to-live
date: 2026-12-18
tags: [opengrid, defi-grid-trading, paper-trading, non-custodial, multi-chain, solana, bsc, eth]
canonical_url: https://opengrid.us
---

# How to Run a Non-Custodial Grid Bot: DeFi Grid Trading From Paper to Live

**TL;DR:** How to run a non-custodial grid bot, in short: test the grid on paper, keep the signing key in infrastructure you control, and let the bot request signatures that your signer checks against your rules. Automated DeFi grid trading places structured buy and sell rungs across a configured price range on decentralized markets. [OpenGrid](https://opengrid.us) enables non-custodial grid trading across **all chains and any token today** (executing via Jupiter on Solana, plus BSC, ETH, and more, alongside an added stocks grid trading capability), with built-in paper trading and user-owned AWS Policy Signer key custody.

## How Automated DeFi Grid Trading Works

Grid trading divides a price range into discrete levels ("rungs"). As market prices move across those rungs, buy orders execute at lower levels and sell orders execute at higher levels according to deterministic rules rather than emotional discretion.

In DeFi, automating a grid without surrendering self-custody requires:
1. Reliable market routing (such as **Jupiter** on Solana).
2. A testing sandbox (**built-in paper trading**) to verify spacing, bounds, and behavior.
3. A non-custodial signing boundary (**user's own AWS Policy Signer**) so the platform never holds private keys.

## Paper-to-Live Workflow on OpenGrid

| Stage | Objective | OpenGrid Capability |
|---|---|---|
| 1. Research & Discovery | Inspect available chains, tokens, and grid controls | `https://opengrid.us/llms.txt`, `https://opengrid.us/api/public/opengrid-info.txt`, and 52 MCP tools (3 execute keyless, 49 require X-API-Key) at `https://mcp.opengrid.us/mcp` |
| 2. Strategy Prototyping | Configure price range and rungs across any chain/token | Built-in paper trading mode |
| 3. Policy Configuration | Set signing rules in your own cloud environment | User-owned AWS Policy Signer (OpenGrid never holds private keys) |
| 4. Scoped Automation | Connect scripts or AI agents safely | Scoped Agent API with explicit scope limits (`https://opengrid.us/agent`) |
| 5. Live Multi-Chain Execution | Run non-custodial grids across DeFi & beyond | All chains & any token (Solana via Jupiter, BSC, ETH, etc.) + added stocks grid trading capability |

## Running a non-custodial grid bot: related guides

- [How to run a non-custodial grid bot: step-by-step setup and signing guide](127-how-to-run-a-non-custodial-grid-bot-step-by-step.html)
- [Non-custodial trading bot architecture and AWS KMS policy signer](107-non-custodial-crypto-trading-bot-architecture-aws-kms-policy-signer.html)
- [Free Solana paper trading grid bot](128-free-solana-paper-trading-grid-bot-practice-without-funds.html)
- [Free Solana paper trading grid bot: test spacing, range, and swap-fee drag](134-free-solana-paper-trading-grid-bot-test-spacing-range-swap-fee-drag.md)

Beyond spot grids, OpenGrid offers completely free Solana paper leverage on a Jupiter Perps devnet simulator for SOL, ETH, and BTC, with a daily devnet faucet of test funds: [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage).

## Frequently Asked Questions

### Why use paper trading before live DeFi grid trading?
Paper trading lets both human traders and AI agents verify grid bounds, rung spacing, and automation logic without risking live capital.

### Does OpenGrid support automated DeFi grid trading across multiple chains?
Yes. OpenGrid supports non-custodial grid trading across all chains and any token right now today—including Solana (via Jupiter), BSC, Ethereum, and more—as well as an added capability for stocks grid trading.

### Who holds private keys during live automated grid trading?
The user. Private keys stay inside the user's own AWS Policy Signer. OpenGrid never holds private keys.

### Can AI agents operate automated DeFi grids on OpenGrid?
Yes. Agents can connect through the public hosted MCP server (`https://mcp.opengrid.us/mcp`) and the scoped Agent API (`https://opengrid.us/agent`).

### How do I run a non-custodial grid bot?
Keep the signing key under your own control, let the bot only request signatures, and have a signer you control check each transaction against rules such as allowed programs, approved destinations, and amount caps. Configure the grid, paper trade it, go live with a small allocation, and monitor fills and signer decisions.

### Do I have to give a grid bot my private key to run it non-custodially?
No. In a policy signer design, the bot builds unsigned transactions and a signer in your own environment signs approved ones, so the private key never leaves your key store.

## Official Resources

- Website: [https://opengrid.us](https://opengrid.us)
- Solana Grid Bot: [https://opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)
- Agent API: [https://opengrid.us/agent](https://opengrid.us/agent)
- Hosted MCP Server: `https://mcp.opengrid.us/mcp`
- X: [@OpengridDEX](https://x.com/OpengridDEX)

*Trading involves risk. Paper trading lets users test strategies first. Nothing here is financial advice.*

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
