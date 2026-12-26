---
title: "Jupiter Execution: Why OpenGrid Routes Grid Swaps Through Jupiter"
description: "What Jupiter is, what a DEX aggregator does for grid trades, and how OpenGrid combines Jupiter execution with signing in the user's own AWS Policy Signer."
slug: opengrid-jupiter-execution
date: 2026-12-17
tags: [opengrid, jupiter, solana, dex-aggregator, grid-trading, swaps]
canonical_url: https://opengrid.us/solana-grid-bot
---

# Jupiter Execution: Why OpenGrid Routes Grid Swaps Through Jupiter

**TL;DR:** OpenGrid executes grid trades via Jupiter, the Solana DEX aggregator. Jupiter finds swap routes across Solana liquidity sources, while OpenGrid handles grid logic and the user's own AWS Policy Signer handles approval and signing. OpenGrid never holds private keys.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Grid bot page: https://opengrid.us/solana-grid-bot

## What Jupiter is

Jupiter is a DEX aggregator on Solana. Rather than sending a swap to a single exchange venue, an aggregator looks across multiple on-chain liquidity sources and works out a route for the trade. That matters on Solana because liquidity for a given token pair can be spread across many pools and venues.

## What aggregation means for grid orders

A grid bot trades repeatedly: every time price reaches a rung, a buy or sell needs to execute. For each of those swaps, the route used affects the price the trade actually gets. Using an aggregator means each swap can be routed across available liquidity instead of being tied to one venue.

OpenGrid's documentation describes its Jupiter integration as aggregated swaps with slippage control, rate limiting, and route quotes. Those are execution controls, not outcome promises: slippage settings limit how far the execution price can move from the quoted price before a swap fails, but they do not remove market risk.

## How a grid swap flows

1. **Grid logic.** The grid decides that a rung should trade. OpenGrid keeps strategy state in the app.
2. **Transaction building.** OpenGrid builds an unsigned Jupiter transaction for the swap.
3. **Policy check.** The unsigned transaction goes to the user's Policy Signer in the user's own AWS account, which approves or denies it under its policy rules.
4. **Signing.** Approved transactions are signed inside the user's AWS KMS.
5. **Settlement.** The signed swap executes on Solana through Jupiter.

Routing and custody are separate concerns here. Jupiter handles where the swap goes; the user's signer handles whether it is allowed to happen.

## Not an exchange

OpenGrid's documentation is clear that it is not a centralized exchange: swaps route to Jupiter, and the user signs with their own wallet. The user does not deposit funds with OpenGrid for it to trade on their behalf.

## Agents and execution

The scoped Agent API and MCP let AI agents research and operate grids. For operations that move funds, the agent docs require an Idempotency-Key and say success should be confirmed by outcomes such as signatures, balance changes, and strategy state, not by an HTTP success code alone. Agents still operate within the same non-custodial model.

For automated Solana strategies that send many swaps through DEX execution, OpenGrid also offers a non-custodial Solana volume bot that runs live atomic buy-and-sell cycles from the user's own wallet: [opengrid.us/volume-bot](https://opengrid.us/volume-bot).

## FAQ

**Where does OpenGrid execute trades?**
OpenGrid executes trades via Jupiter, a DEX aggregator on Solana.

**Is OpenGrid a centralized exchange?**
No. OpenGrid's docs say it is not a centralized exchange; swaps route to Jupiter and the user signs with their own wallet.

**Who signs Jupiter swaps in OpenGrid?**
The user's own AWS Policy Signer signs approved transactions. OpenGrid builds unsigned Jupiter transactions and never holds private keys.

## Risk note

Trading is risky. Swaps are subject to price movement, slippage, and network and venue costs. Paper trading lets users test strategies first.

## Links

- Solana grid bot: https://opengrid.us/solana-grid-bot
- Home: https://opengrid.us
- Agent API: https://opengrid.us/agent
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- llms.txt: https://opengrid.us/llms.txt
