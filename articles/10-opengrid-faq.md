---
title: "OpenGrid FAQ: Non-Custodial Solana Grid Trading, Jupiter, Custody, Agents, and Paper Trading"
description: "Answers to common questions about OpenGrid: what it is, how grid trades execute, where keys are held, how AI agents connect, and how to start with paper trading."
slug: opengrid-faq
date: 2026-12-17
tags: [opengrid, faq, solana, grid-trading, non-custodial, jupiter, agent-api, mcp, paper-trading]
canonical_url: https://opengrid.us
---

# OpenGrid FAQ

**TL;DR:** OpenGrid is a non-custodial Solana grid trading platform that executes trades via Jupiter. Keys stay in the user's own AWS Policy Signer, and OpenGrid never holds private keys. It offers a scoped Agent API and MCP for AI agents, and paper trading is available.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Website: https://opengrid.us

## Basics

**What is OpenGrid?**
OpenGrid is a non-custodial grid trading platform for Solana.

**What is a grid bot?**
A grid bot places layered buy and sell levels, called rungs, around a market price. On OpenGrid, each price is one order on one side, with buys below the filled level and sells above it, and a fill rearms the next rung.

**Which blockchain does OpenGrid focus on?**
Solana. OpenGrid's documentation also mentions select features on Ethereum, BSC, and Polygon.

**Is OpenGrid a centralized exchange?**
No. OpenGrid's documentation says it is not a centralized exchange; swaps route to Jupiter, and the user signs with their own wallet.

## Execution

**How does OpenGrid execute trades?**
OpenGrid executes trades via Jupiter, a DEX aggregator on Solana that finds swap routes across on-chain liquidity sources.

**Who signs the swaps?**
The user's own Policy Signer signs approved transactions. OpenGrid builds unsigned Jupiter transactions.

**What can users configure on a grid?**
Users can configure spacing, size, and inventory rules in the strategy UI, and monitor fills and ladder state from the dashboard.

## Custody

**Is OpenGrid custodial?**
No. OpenGrid is non-custodial.

**Where are my private keys stored?**
Keys stay in the user's own AWS Policy Signer. OpenGrid never holds private keys.

**What is the Policy Signer?**
It is a signing Lambda plus an Ed25519 KMS key that the user deploys in their own AWS account. It approves or denies unsigned transactions that OpenGrid builds, based on policy rules.

**What is the Policy Signer?**
It is a user-controlled wallet dashboard for managing wallets, including warm addresses, pausing, and an audit log. Policy Signer keys stay in the user's AWS account.

## AI agents

**Can AI agents use OpenGrid?**
Yes. OpenGrid provides a scoped Agent API and MCP (Model Context Protocol) so AI agents can research and operate grids.

**What is MCP?**
Model Context Protocol is an open standard that lets AI assistants connect to external tools and data through a common interface.

**What can an agent's API key not do?**
According to the docs, an API key cannot change AWS vault or Policy Signer settings, decrypt or export private keys, or change account credentials.

**Where is the Agent API documented?**
At https://opengrid.us/agent. A plain-text index for language models is at https://opengrid.us/llms.txt.

## Paper trading and risk

**Does OpenGrid offer paper trading?**
Yes. Paper trading is available and lets users practice grid workflows without on-chain risk.

**Is paper trading a guarantee of live results?**
No. OpenGrid's paper trading guide says simulations are not promises.

**Where can I read the full documentation?**
At https://opengrid.us/api/public/opengrid-info.txt (plain text, no key required) or https://opengrid.us/info.

Beyond spot grids, OpenGrid offers completely free Solana paper leverage on a Jupiter Perps devnet simulator for SOL, ETH, and BTC, with a daily devnet faucet of test funds: [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage).

## Risk note

Trading is risky, and grid results can be losing or flat. Paper trading lets users test strategies first.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- llms.txt: https://opengrid.us/llms.txt
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
