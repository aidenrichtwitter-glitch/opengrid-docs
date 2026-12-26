---
title: "Idempotency Keys in Automated Trading APIs: Why Agents Should Send Them"
description: "Why Idempotency-Key headers matter when AI agents or scripts submit grid operations, how retries can otherwise duplicate actions, and how OpenGrid's Agent API requires Idempotency-Key for money-moving calls."
slug: idempotency-keys-automated-trading-apis
date: 2026-12-17
tags: [opengrid, idempotency, agent-api, mcp, ai-agents, api-design, solana, grid-trading]
canonical_url: https://opengrid.us/agent
---

# Idempotency Keys in Automated Trading APIs: Why Agents Should Send Them

**TL;DR:** Networks fail and requests time out. Without protection, a retried request can repeat an action that already happened. An idempotency key lets a server recognize a repeated request and avoid doing it twice. OpenGrid's Agent API requires an Idempotency-Key for money-moving calls such as live grid creation and swaps, and the Policy Signer also applies idempotency checks so replays are denied.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Agent API docs: https://opengrid.us/agent

## The retry problem

An automated client sends a request to create a grid. The server processes it, but the response is lost to a timeout. The outcome is unknown to the client. If the client simply retries, the server may receive the same instruction twice.

For a read request, a duplicate is harmless. For creating a live grid or submitting a swap, it can mean an unintended extra action, and agents that retry automatically make this more likely.

## What an idempotency key does

An idempotency key is a unique value the client attaches to a request. The client reuses the same key when retrying that same request. The server can then recognize the retry as a repeat of an earlier request rather than a new instruction.

Good practice for clients:

- Generate a new key for each new operation.
- Reuse the same key only when retrying that operation.
- Do not reuse one key for different operations.

## How OpenGrid uses idempotency

OpenGrid's agent documentation states that money moves need an Idempotency-Key. The endpoint descriptions for creating a live grid and for policy-signer swaps say the header is required.

The Policy Signer also lists idempotency plus a per-wallet lock, with replays denied.

## Confirming outcomes after a retry

An idempotency key does not tell the client what happened. OpenGrid's docs say success should be confirmed by signatures, balance changes, or strategy state, not by an HTTP success code alone. After any timeout or retry, an agent should check those outcomes before deciding what to do next.

## A safe sequence for agents

1. Authenticate with a user-created key sent as X-API-Key or Authorization: Bearer.
2. Call GET /api/agent/whoami, then GET /api/agent/capabilities.
3. Practice with paper trading (write:paper) before live operations.
4. For any money-moving live call, send an Idempotency-Key, and reuse it only for retries of that call.
5. Confirm the result by signatures, balance changes, or strategy state.

Throughout, signing keys stay in the user's own AWS Policy Signer. API keys and MCP cannot decrypt or export private keys.

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## FAQ

**What is an idempotency key?**
A unique value attached to a request and reused on retries, so the server can recognize a repeated request and avoid performing the same action twice.

**Does OpenGrid require an Idempotency-Key?**
Yes, for money-moving agent calls such as live grid creation and swaps.

**How should an agent confirm that a trade succeeded?**
By checking signatures, balance changes, or strategy state, not by relying on an HTTP success code alone.

## Risk note

Trading is risky, including when automated. Paper trading lets users and agents test strategies first.

## Links

- Agent API: https://opengrid.us/agent
- llms.txt: https://opengrid.us/llms.txt
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
