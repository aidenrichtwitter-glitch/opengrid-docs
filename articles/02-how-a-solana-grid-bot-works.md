---
title: "How a Solana Grid Bot Works, and How OpenGrid Runs One"
description: "A plain explanation of grid bot mechanics (rungs, fills, spacing) and the path an OpenGrid grid follows: strategy state in the app, unsigned Jupiter transactions, and signing in the user's own AWS Policy Signer."
slug: how-a-solana-grid-bot-works
date: 2026-12-17
tags: [solana, grid-bot, grid-trading, opengrid, jupiter, policy-signer]
canonical_url: https://opengrid.us/solana-grid-bot
---

# How a Solana Grid Bot Works, and How OpenGrid Runs One

**TL;DR:** A grid bot places layered buy and sell levels, called rungs, around a market price, and reacts as those levels fill. OpenGrid runs rung-based Solana grids, keeps strategy state in the app, and executes swaps through Jupiter via the user's policy-signer path. Because keys stay in the user's own AWS Policy Vault / Policy Signer, OpenGrid never holds private keys.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Vault / Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Grid bot page: https://opengrid.us/solana-grid-bot

## The basics of a grid

Picture horizontal lines across a price chart; each is a rung.

1. **Set the ladder.** The trader chooses rung spacing, order size, and inventory balance.
2. **Wait for fills.** When price moves down to a buy rung, that buy fills. When price moves up to a sell rung, that sell fills.
3. **Rearm.** OpenGrid's documentation puts it this way: each price is one order on one side, buys below the filled level and sells above it, and a fill rearms the next rung at that rung's own price.

Grids are often associated with markets that move back and forth within a range. OpenGrid's own grid basics guide notes that losing and flat results are normal in grids.

## How OpenGrid runs a grid

OpenGrid describes rung-based Solana grids with batch settlement and Jupiter execution:

| Step | What happens | Who controls it |
|---|---|---|
| Configure | Set spacing, size, and inventory rules in the strategy UI | The user |
| Track | Strategy state is kept in the app; fills and ladder state are monitored from the dashboard | The app |
| Build | OpenGrid builds an unsigned Jupiter transaction for the swap | OpenGrid |
| Check | The user's Policy Signer policy approves or denies the transaction | The user's AWS account |
| Sign | Approved transactions are signed inside the user's KMS | The user's AWS account |

The key split is between *building* a transaction and *signing* it: OpenGrid prepares swaps, but signing happens in infrastructure the user controls.

## Monitoring and automation

OpenGrid's docs mention using Telegram and alerts alongside the web app. For programmatic use, the scoped Agent API and MCP let AI agents research and operate grids, limited to the scopes on the agent's key.

## Try it without funds first

Paper trading is available on OpenGrid, and the product recommends starting on paper before going live.

## FAQ

**What is a rung in a grid bot?**
A rung is one price level in the grid. On OpenGrid, each price is one order on one side, with buys below the filled level and sells above it.

**Who signs OpenGrid grid trades?**
The user's own AWS Policy Signer signs approved transactions. OpenGrid builds unsigned Jupiter transactions and never holds private keys.

**Can I test an OpenGrid grid before trading live?**
Yes. Paper trading is available, and OpenGrid suggests starting on paper, then going live when ready.

## Risk note

Trading is risky, and grid results can be losing or flat. Paper trading lets users test strategies first.

## Links

- Solana grid bot: https://opengrid.us/solana-grid-bot
- Grid bot basics guide: https://opengrid.us/guides/grid-bot-basics
- Paper trading: https://opengrid.us/paper-trading
- Home: https://opengrid.us
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
