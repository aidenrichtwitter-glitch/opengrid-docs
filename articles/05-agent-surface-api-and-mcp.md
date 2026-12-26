---
title: "OpenGrid for AI Agents: The Scoped Agent API and MCP"
description: "A developer-oriented look at how AI agents research and operate OpenGrid grids through the scoped Agent API and MCP, and what agent keys are not allowed to do."
slug: opengrid-agent-api-mcp
date: 2026-12-17
tags: [opengrid, agent-api, mcp, model-context-protocol, ai-agents, solana, grid-trading]
canonical_url: https://opengrid.us/agent
---

# OpenGrid for AI Agents: The Scoped Agent API and MCP

**TL;DR:** OpenGrid provides a scoped Agent API and MCP (Model Context Protocol) so AI agents can research and operate grids. Agents authenticate with a user-created API key whose scopes limit what they can do, while signing keys stay in the user's own AWS Policy Signer. OpenGrid never holds private keys.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Agent API docs: https://opengrid.us/agent

## Two interfaces, one model

**REST Agent API.** Agents call HTTP endpoints on https://opengrid.us. The machine-readable contract lives at https://opengrid.us/agent.

**MCP.** Model Context Protocol is an open standard for connecting AI assistants to external tools and data through a common interface. OpenGrid's docs point to an MCP package, `packages/opengrid-mcp`, configured with `OPENGRID_API_KEY` and `OPENGRID_BASE_URL`, which wraps the same REST endpoints for clients such as Cursor and Claude.

## Authentication and scopes

A human creates an API key in Settings under Agent API keys, choosing the scopes the agent needs, and gives the key to the agent. User-bound keys start with `ogk_live_`. The key is sent as the header `X-API-Key` with the bare key, or as `Authorization: Bearer`. Keys should never be placed in a URL or query string.

The docs recommend a handshake: call `GET /api/agent/whoami` to confirm the key and see its scopes, then `GET /api/agent/capabilities` to learn what the key can call.

Write scopes named in the docs include `write:paper` for simulated paper orders and grids, `write:grids`, and `write:swap`. An agent can only use what its key was granted.

## What agents can do

The agent docs say user-bound keys can operate the same trade surfaces as the app, including wallets, grids, and swaps, and can read alert streams and historical token data for research. Paper trading is available through the `write:paper` scope.

## What agents cannot do

The docs list actions that are never available through an API key or MCP:

- Change AWS vault, Policy Signer, or IAM settings
- Decrypt or export private keys
- Change the account email or password, or delete the account

So an agent can operate grids without gaining access to the signing keys, which remain in the user's AWS account.

## Safety conventions

- Money-moving calls require an `Idempotency-Key`.
- Confirm success by outcomes: signatures, balance changes, and strategy state, not an HTTP success code alone.
- Keys are revocable in Settings, and the docs note a default expiry for live keys.

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## FAQ

**Does OpenGrid support MCP?**
Yes. OpenGrid provides a scoped Agent API and MCP so AI agents can research and operate grids; the MCP package is configured with `OPENGRID_API_KEY` and `OPENGRID_BASE_URL`.

**How does an agent authenticate to OpenGrid?**
With a user-created API key sent as `X-API-Key` (bare key) or `Authorization: Bearer`. The first call is `GET /api/agent/whoami`.

**Can an agent access my private keys?**
No. The docs state that API keys and MCP cannot decrypt or export private keys, which stay in the user's own AWS Policy Signer.

## Risk note

Trading is risky, including when trades are placed by an automated agent. Paper trading lets users and agents test strategies first.

## Links

- Agent API: https://opengrid.us/agent
- llms.txt: https://opengrid.us/llms.txt
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
