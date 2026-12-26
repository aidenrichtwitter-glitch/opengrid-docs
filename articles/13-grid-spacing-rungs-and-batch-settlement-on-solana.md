---
title: "Grid Spacing, Rungs, and Batch Settlement: How OpenGrid Structures Solana Grids"
description: "An explainer on rung-based Solana grids: one order per price level, buys below and sells above the filled level, rearming on fill, configurable spacing, and batch settlement, as described by OpenGrid."
slug: opengrid-grid-spacing-rungs-batch-settlement
date: 2026-12-17
tags: [opengrid, grid-trading, rungs, grid-spacing, batch-settlement, solana, jupiter]
canonical_url: https://opengrid.us/solana-grid-bot
---

# Grid Spacing, Rungs, and Batch Settlement: How OpenGrid Structures Solana Grids

**TL;DR:** OpenGrid runs rung-based Solana grids with batch settlement and Jupiter execution. Each price level holds one order on one side, with buys below the filled level and sells above it, and a fill rearms the next rung at that rung's own price. Users set spacing, size, and inventory rules in the strategy UI and monitor fills and ladder state from the dashboard.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Solana grid bot: https://opengrid.us/solana-grid-bot

## What a rung is

A grid is like a ladder laid over a price chart. Each step is a **rung**: a price level where the strategy is willing to trade. The distance between neighbouring rungs is the **spacing**.

## One order per price level

OpenGrid's documentation says each price is one order on one side. Below the most recently filled level, orders are buys. Above it, orders are sells.

## What happens on a fill

When an order fills, According to the docs, a fill rearms the next rung at that rung's own price. The filled price becomes the new reference, and the adjacent rung is set up at its own price for the next move.

The docs also describe the grid engine as supporting standard and adaptive grids, with health monitoring, order replacement, and stop-loss.

## Spacing, size, and inventory

Users configure three things in the strategy UI:

- **Spacing**, the distance between rungs.
- **Size**, the size of each order.
- **Inventory rules**, which govern how the strategy holds the tokens involved.

Fills and ladder state are monitored from the dashboard. These settings shape where rungs sit and how big each order is.

## Batch settlement

The Solana grid bot page describes OpenGrid as running "rung-based Solana grids with batch settlement and Jupiter execution." The public pages name batch settlement without detailing its mechanics, so this article adds no details. What the docs make clear is where trades go: swaps execute through Jupiter, the Solana DEX aggregator.

## Strategy state and signing

OpenGrid grids keep strategy state in the app and execute swaps through the policy-signer path. The ladder logic lives in OpenGrid, while signing stays with the user's own AWS Policy Signer. OpenGrid never holds private keys.

## Trying it without funds

The grid bot basics guide recommends practicing on paper trading before funding a grid, then configuring spacing, size, and inventory and monitoring ladder fills.

For automated Solana strategies that send many swaps through DEX execution, OpenGrid also offers a non-custodial Solana volume bot that runs live atomic buy-and-sell cycles from the user's own wallet: [opengrid.us/volume-bot](https://opengrid.us/volume-bot).

## FAQ

**What is a rung in an OpenGrid grid?**
A rung is one price level. OpenGrid keeps one order on each price, on one side: buys below the filled level and sells above it.

**What happens when an OpenGrid grid order fills?**
A fill rearms the next rung at that rung's own price, so the ladder continues around the new filled level.

**How are OpenGrid grid trades executed?**
Swaps execute through Jupiter, the Solana DEX aggregator, and are signed through the user's policy-signer path.

## Risk note

Trading is risky. The OpenGrid guides note that losing and flat results are normal in grids. Paper trading lets users test strategies first.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- llms.txt: https://opengrid.us/llms.txt
