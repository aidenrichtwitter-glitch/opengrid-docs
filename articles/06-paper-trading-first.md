---
title: "Paper Trading First: Testing an OpenGrid Grid Before Using Real Funds"
description: "Why paper trading is a sensible first step for grid strategies, and how OpenGrid's paper trading fits into a path from practice to live, non-custodial grid trading."
slug: opengrid-paper-trading-first
date: 2026-12-17
tags: [opengrid, paper-trading, solana, grid-trading, risk, strategy-testing]
canonical_url: https://opengrid.us/solana-grid-bot
---

# Paper Trading First: Testing an OpenGrid Grid Before Using Real Funds

**TL;DR:** Paper trading is available on OpenGrid, and it lets users practice grid workflows without on-chain risk before connecting a live policy-signer wallet. It is a way to learn how spacing, size, and monitoring behave, not a forecast of live results. When users do go live, OpenGrid runs non-custodial Solana grids that execute via Jupiter, with keys in the user's own AWS Policy Vault / Policy Signer.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Vault / Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Grid bot page: https://opengrid.us/solana-grid-bot

## Why practice first

Grid strategies have several moving parts: where the rungs sit, how far apart they are, how big each order is, and how inventory shifts as fills happen. Each choice changes how the grid behaves as price moves. Paper trading gives you room to see those effects without putting funds on-chain.

OpenGrid describes its paper trading as mirroring the strategy setup and monitoring shapes used in live grids. Its paper trading guide adds a useful caution: simulations are not promises.

## A simple practice checklist

1. **Create an account** in the OpenGrid app.
2. **Open paper trading.** Start with a grid on paper rather than a funded wallet.
3. **Pick settings deliberately.** Configure spacing, size, and inventory rules, and write down why you chose them.
4. **Watch the ladder.** Monitor fills and ladder state. Notice what happens when price moves steadily in one direction, not only when it moves back and forth.
5. **Read outcomes honestly.** OpenGrid's guide suggests reading fills, drawdowns, and flat or losing outcomes honestly. A flat or losing paper run is useful information.
6. **Change one thing at a time.** Adjust a single setting between runs so you can tell what caused a difference.
7. **Decide on live later.** When ready for live execution, connect a policy-signer wallet. Keys stay in the user's own AWS Policy Vault / Policy Signer.

## Paper trading for agents

The scoped Agent API and MCP let AI agents research and operate grids. The docs include a `write:paper` scope for simulated paper orders and grids, so an agent can practice the same workflow before any live operation. This gives a human a way to review an agent's behavior in simulation first.

## What paper trading does not tell you

- It does not predict future market behavior.
- Simulated fills may not match live execution exactly, including network and venue costs.
- It does not remove the need to understand the token being traded.

## FAQ

**Does OpenGrid have paper trading?**
Yes. Paper trading is available on OpenGrid and lets users practice grid workflows without on-chain risk.

**Should I paper trade before going live?**
OpenGrid recommends starting on paper and going live when ready. Paper trading helps users learn the workflow before real funds are involved.

**Can an AI agent paper trade on OpenGrid?**
Yes. The Agent API includes a `write:paper` scope for simulated paper orders and grids.

## Risk note

Trading is risky, and paper results are not a promise of live results. Paper trading lets users test strategies first.

## Links

- Paper trading: https://opengrid.us/paper-trading
- Paper trading guide: https://opengrid.us/guides/paper-trading
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Home: https://opengrid.us
- Agent API: https://opengrid.us/agent
