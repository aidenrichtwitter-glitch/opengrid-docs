---
title: "Connecting an AI Agent to OpenGrid: An MCP and Scoped Agent API Integration Guide"
description: "A practical integration guide for developers connecting AI agents to OpenGrid through MCP and the scoped Agent API, covering authentication, the whoami and capabilities handshake, the write:paper scope, and Idempotency-Key."
slug: opengrid-mcp-integration-solana-trading-agents
date: 2026-12-17
tags: [opengrid, mcp, model-context-protocol, agent-api, ai-agents, write-paper, idempotency]
canonical_url: https://opengrid.us/agent
---

# Connecting an AI Agent to OpenGrid: An MCP and Scoped Agent API Integration Guide

**TL;DR:** AI agents can connect to OpenGrid through its scoped Agent API or through MCP (Model Context Protocol), using a user-created, scoped API key. A safe integration starts with a handshake (`whoami`, then `capabilities`), does early work with the `write:paper` scope, and sends an `Idempotency-Key` on money-moving calls. Signing keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Agent API docs: https://opengrid.us/agent

## Two ways in: REST or MCP

OpenGrid exposes a scoped Agent API over REST, documented at https://opengrid.us/agent. For runtimes that speak MCP, the docs point to the MCP package `packages/opengrid-mcp`, configured with `OPENGRID_API_KEY` and `OPENGRID_BASE_URL`. MCP wraps the same REST endpoints.

## Getting and sending the key

A human creates the key under Settings, Agent API keys, choosing the scopes the agent needs. 
Send it as `X-API-Key` with the bare key, or as `Authorization: Bearer` followed by the key. The docs warn against putting the word Bearer inside the `X-API-Key` value, putting the key in a URL or query string, and logging the full key.

## The handshake

1. `GET /api/agent/health` (no key) to prove the API is reachable.
2. `GET /api/agent/whoami` with the key. Expect `success: true` and a `scopes` list. Stop if it does not report success.
3. `GET /api/agent/capabilities` to see what this key can call.
4. Read `/api/public/agent-api.txt` for the full endpoint catalog (no key needed).

The docs tell agents not to invent scopes; `whoami` and `capabilities` are the source of truth.

## Start with write:paper

The `write:paper` scope covers simulated paper orders and paper grids, so an agent can create and adjust grids without live swaps. Paper trading mirrors the setup and monitoring shapes of live grids. Live scopes are separate.

## Idempotency and confirming success

Money-moving agent calls require an `Idempotency-Key`, so a retried request is recognized as the same action rather than repeated. Agents should use one key per intended action and reuse it only when retrying that action.

The docs also stress that HTTP 200 alone is not success. Confirm outcomes through signatures, balance changes, or strategy state.

## What an agent key cannot do

API keys and MCP cannot change AWS vault, Policy Signer, or IAM settings, decrypt or export private keys, or change account credentials. Keys are revocable in Settings. Signing stays in the user's own AWS account.

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## FAQ

**How does an AI agent connect to OpenGrid?**
Through the scoped Agent API with a user-created API key, or through MCP using `packages/opengrid-mcp` with `OPENGRID_API_KEY` and `OPENGRID_BASE_URL`.

**What is the first call an OpenGrid agent should make?**
After an optional health check, `GET /api/agent/whoami` to confirm the key and its scopes, followed by `GET /api/agent/capabilities`.

**Why does an agent need an Idempotency-Key?**
Money-moving calls require one so retries are recognized as the same request. Success should still be confirmed by signatures, balance changes, or strategy state.

## Risk note

Trading is risky, and automated agents can make mistakes. Test with paper trading and narrowly scoped keys before allowing live actions.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- llms.txt: https://opengrid.us/llms.txt

## Related guides

- [Solana MCP server for AI trading agents: Claude Desktop, Cursor, TypeScript and Python setup with scoped keys](136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.html)
