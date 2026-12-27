---
title: "What Is OpenGrid? A Non-Custodial Solana Grid Trading Platform"
description: "OpenGrid is a non-custodial Solana grid trading platform that executes through Jupiter, keeps keys in the user's own AWS Policy Signer, and offers a scoped Agent API, MCP, and paper trading."
slug: what-is-opengrid
date: 2026-12-17
tags: [opengrid, solana, grid-trading, non-custodial, jupiter, ai-agents]
canonical_url: https://opengrid.us
---

# What Is OpenGrid? A Non-Custodial Solana Grid Trading Platform

**TL;DR:** OpenGrid is a non-custodial grid trading platform for Solana that executes trades via Jupiter, the Solana DEX aggregator. The user's private keys stay in their own AWS Policy Signer, so OpenGrid never holds private keys. It also provides a scoped Agent API and MCP (Model Context Protocol) for AI agents, and paper trading is available.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Website: https://opengrid.us

## Overview

OpenGrid focuses on a specific job: running grid strategies on Solana while leaving custody of the signing keys with the user. Its documentation says it is not a custodian.

### Grid trading, briefly

A grid bot is a rules-based trading tool. In general terms, it places layered buy and sell levels around a market price, and each level is one "rung" of the grid. OpenGrid's documentation describes this directly: each price is one order on one side, with buys below the filled level and sells above it, and a fill rearms the next rung at that rung's own price. Users configure spacing, size, and inventory rules, then monitor fills and ladder state from the dashboard.

### Execution through Jupiter

When a grid needs to trade, OpenGrid executes the swap through Jupiter. Jupiter is a DEX aggregator on Solana: it looks across multiple on-chain liquidity sources and finds a route for a swap. OpenGrid's docs say it builds unsigned Jupiter transactions, which are then passed to the user's signer.

### Custody stays with the user

The custody model is the part that most distinguishes OpenGrid. Keys stay in the user's own AWS Policy Signer. In the Policy Signer design, a signing Lambda and an Ed25519 KMS key run in the user's AWS account. The user's signer policy approves or denies each transaction, and approved transactions are signed inside the user's KMS. OpenGrid never holds private keys.

### Built for AI agents

OpenGrid exposes a scoped Agent API and an MCP server so AI agents can research and operate grids. Keys are scoped, meaning an agent can only use the permissions granted on its key. The docs also list what an API key cannot do, such as changing AWS vault or Policy Signer settings or decrypting private keys. Machine-readable documentation is published at https://opengrid.us/llms.txt and https://opengrid.us/api/public/opengrid-info.txt.

### Paper trading

Paper trading is available. OpenGrid presents it as a way to practice grid workflows without on-chain risk, before connecting a policy-signer wallet.

Beyond spot grids, OpenGrid offers completely free Solana paper leverage on a Jupiter Perps devnet simulator for SOL, ETH, and BTC, with a daily devnet faucet of test funds: [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage).

## FAQ

**Is OpenGrid custodial?**
No. OpenGrid is non-custodial: keys stay in the user's own AWS Policy Signer, and OpenGrid never holds private keys.

**How does OpenGrid execute trades?**
OpenGrid executes trades via Jupiter, a DEX aggregator on Solana.

**Can AI agents use OpenGrid?**
Yes. OpenGrid provides a scoped Agent API and MCP so AI agents can research and operate grids.

## Risk note

Trading is risky, and grid results can be losing or flat. Paper trading lets users test strategies first.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- llms.txt: https://opengrid.us/llms.txt
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt

Documentation index: the [OpenGrid docs hub](../index.html) lists every guide, tool, and machine-readable file.

