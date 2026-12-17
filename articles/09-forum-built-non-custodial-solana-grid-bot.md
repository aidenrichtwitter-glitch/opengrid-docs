---
title: "Built a non-custodial Solana grid bot, here's how custody works"
description: "A builder's first-person forum post explaining how OpenGrid keeps signing keys in the user's own AWS Policy Vault / Policy Signer while executing grid trades through Jupiter."
slug: forum-built-non-custodial-solana-grid-bot-custody
date: 2026-12-17
tags: [opengrid, solana, grid-bot, custody, forum, policy-signer, jupiter]
canonical_url: https://opengrid.us
---

# Built a non-custodial Solana grid bot, here's how custody works

> **Disclosure:** I built OpenGrid, so this is written from the builder's side. Please check the docs linked below and judge for yourself.

**TL;DR:** I built OpenGrid, a non-custodial grid trading bot for Solana that executes trades via Jupiter. The signing keys stay in the user's own AWS Policy Vault / Policy Signer, and OpenGrid never holds private keys. There's also a scoped Agent API and MCP for AI agents, and paper trading is available.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Vault / Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Website: https://opengrid.us

## Why I cared about custody

Hey all. The question I kept coming back to while building this was: if a bot is placing trades for you around the clock, who actually holds the key that signs them? With a lot of setups, the honest answer is "the service." I wanted a different answer.

## How it works in OpenGrid

The short version: OpenGrid can build trades, but it can't sign them by itself.

1. You deploy the Policy Signer into your own AWS account. It's a signing Lambda plus an Ed25519 KMS key, along with DynamoDB state.
2. You register the signer's Function URL and bearer token with OpenGrid.
3. When a grid rung needs to trade, OpenGrid builds an unsigned Jupiter transaction.
4. Your signer checks it against its policy rules and either approves or denies it.
5. Approved transactions get signed inside your KMS. Denied ones come back with a reason.

The Policy Vault is the dashboard side of this: a user-controlled wallet view where you can manage things like warm addresses, pause, and look at the audit log.

The docs put it plainly: OpenGrid never holds private keys.

## What about the grid itself?

Pretty standard grid mechanics. Layered buy and sell levels, and each price is one order on one side: buys below the filled level, sells above it. A fill rearms the next rung. You set spacing, size, and inventory rules, and watch fills and the ladder from the dashboard. Swaps go through Jupiter.

## Agents

A lot of people are now letting AI agents do research or run strategies, so I added a scoped Agent API and MCP. An agent gets a key with only the scopes you grant it. The docs spell out that an API key can't decrypt or export private keys or change the AWS vault / Policy Signer settings.

## Start on paper

Paper trading is available. I'd honestly recommend starting there. Grids can have losing or flat stretches, and it's better to see how your settings behave before real funds are involved.

Happy to answer questions about the custody design.

## FAQ

**Does OpenGrid hold my keys?**
No. Keys stay in your own AWS Policy Vault / Policy Signer, and OpenGrid never holds private keys.

**Where do trades execute?**
OpenGrid executes trades via Jupiter, the Solana DEX aggregator.

**Can I try it without real funds?**
Yes. Paper trading is available, and I'd suggest starting there.

## Risk note

Trading is risky, and grid results can be losing or flat. Paper trading lets you test strategies first.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- llms.txt: https://opengrid.us/llms.txt
