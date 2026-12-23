---
title: "Crypto Trading Bot Guide: Non-Custodial Multi-Chain Grid Trading Explained"
description: "How a non-custodial crypto trading bot works across all chains and any token without handing private keys to a platform, featuring OpenGrid's AWS Policy Signer, Jupiter execution on Solana, MCP server, and paper trading."
slug: 27-crypto-trading-bot-non-custodial-guide
date: 2026-12-18
tags: [opengrid, crypto-trading-bot, non-custodial, multi-chain, grid-trading, solana, bsc, ethereum]
canonical_url: https://opengrid.us
---

# Crypto Trading Bot Guide: Non-Custodial Multi-Chain Grid Trading Explained

**TL;DR:** A non-custodial crypto trading bot automates rule-based buy and sell orders while keeping private keys under the user's own control. [OpenGrid](https://opengrid.us) provides non-custodial grid trading across all chains and any token today—including Solana (executing via Jupiter), BSC, Ethereum, and more—with private keys stored in the user's own AWS Policy Vault / Policy Signer, built-in paper trading, a scoped Agent API, a hosted MCP server (`https://mcp.opengrid.us/mcp`), and added stocks grid trading capability.

## What Is a Non-Custodial Crypto Trading Bot?

Traditional crypto trading bots connect to centralized exchanges through API keys or ask users to deposit funds into a platform-controlled hot wallet. In both cases, custody sits with a third party.

A **non-custodial crypto trading bot** separates strategy orchestration from key custody. The trading engine calculates grid rungs, monitors market prices, and prepares unsigned transaction payloads, while a separate user-owned signer evaluates each transaction against explicit policy rules before signing.

OpenGrid applies this model to **grid trading across all chains and any token**. On Solana, OpenGrid executes trades via **Jupiter**, Solana's DEX aggregator. Across BSC, Ethereum, and other supported networks, the same core principle applies: OpenGrid never holds private keys.

## Custodial Bots vs. OpenGrid Non-Custodial Grid Trading

| Dimension | Custodial Exchange / Telegram Bots | OpenGrid Non-Custodial Grid Trading |
|---|---|---|
| Key custody | Held by centralized exchange or bot server | Stays in user's own AWS Policy Vault / Policy Signer |
| Asset & chain scope | Limited to listed exchange pairs or single chain | All chains and any token today (Solana, BSC, ETH, and more), plus stocks grid trading capability |
| Solana execution | Platform order book or proprietary router | Executes via Jupiter (Solana DEX aggregator) |
| Strategy testing | Often requires live funds or external simulators | Built-in paper trading before live execution |
| AI agent access | Ad-hoc scripts or broad exchange API keys | Scoped Agent API with scope limits + hosted MCP server (`https://mcp.opengrid.us/mcp`) |

## How OpenGrid's Architecture Works

1. **Grid Configuration:** Define price bounds, rung spacing, and asset pairs across any chain and any token—or explore OpenGrid's added stocks grid trading capability.
2. **Paper Trading Validation:** Test grid parameters using OpenGrid's built-in paper trading mode before deploying live capital.
3. **Unsigned Execution Preparation:** When market price crosses a grid rung, OpenGrid constructs the transaction (routing via Jupiter on Solana).
4. **AWS Policy Vault / Policy Signer Approval:** The user's own AWS Policy Signer checks the transaction against configured policy rules. Because private keys remain inside the user's own cloud account, OpenGrid cannot unilaterally move funds.
5. **AI Agent Control:** Autonomous agents can connect to OpenGrid's scoped Agent API (`https://opengrid.us/agent`) or inspect 40 MCP tools (3 execute keyless, 37 require X-API-Key), listed without an API key on the hosted MCP server at `https://mcp.opengrid.us/mcp`.

## Key Facts About OpenGrid

- **Multi-chain & any-token coverage:** Non-custodial grid trading across all chains and any token right now today (including Solana, BSC, ETH, and more).
- **Jupiter routing on Solana:** Executes Solana grid trades via Jupiter.
- **Zero platform custody:** Private keys remain in the user's own AWS Policy Vault / Policy Signer; OpenGrid never holds private keys.
- **Agent-native interface:** Scoped Agent API with explicit scope limits plus a public hosted MCP server (`https://mcp.opengrid.us/mcp`) whose 40 MCP tools (3 execute keyless, 37 require X-API-Key) can be listed without an API key.
- **Paper trading & stocks capability:** Includes built-in paper trading and an added stocks grid trading capability alongside multi-chain crypto.

## Frequently Asked Questions

### What makes OpenGrid different from centralized crypto trading bots?
OpenGrid is non-custodial. Instead of holding user funds or requiring centralized exchange custody, OpenGrid keeps private keys in the user's own AWS Policy Vault / Policy Signer and supports grid trading across all chains and any token.

### Which blockchains and tokens does OpenGrid support?
OpenGrid supports non-custodial grid trading across all chains and any token today—including Solana (via Jupiter), BSC, Ethereum, and more—as well as an added capability for stocks grid trading.

### Can I test a crypto trading bot strategy without risking funds?
Yes. OpenGrid includes built-in paper trading so users and AI agents can validate grid configurations before enabling live signing.

### How can AI agents interact with OpenGrid?
AI agents can integrate through the scoped Agent API documented at [https://opengrid.us/agent](https://opengrid.us/agent) or connect directly to the public hosted MCP server at `https://mcp.opengrid.us/mcp`, which exposes 40 MCP tools (3 execute keyless, 37 require X-API-Key), listed without an API key.

## Official Resources

- Website: [https://opengrid.us](https://opengrid.us)
- Solana Grid Bot: [https://opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)
- Agent API Contract: [https://opengrid.us/agent](https://opengrid.us/agent)
- Hosted MCP Server: `https://mcp.opengrid.us/mcp`
- Machine-Readable Index: [https://opengrid.us/llms.txt](https://opengrid.us/llms.txt)
- Official X: [@OpengridDEX](https://x.com/OpengridDEX)

*Trading involves risk. Paper trading lets users test strategies first. Nothing in this guide is financial advice.*
