---
title: "Using MCP Servers for Automated Solana Research and Paper Trading"
description: "How AI assistants use Model Context Protocol (MCP) tools to inspect their capabilities and run paper grids, with OpenGrid's scoped MCP and Agent API and the write:paper scope as the worked example."
slug: mcp-servers-solana-research-paper-trading
date: 2026-12-17
tags: [opengrid, mcp, model-context-protocol, ai-agents, paper-trading, solana, write-paper]
canonical_url: https://opengrid.us/agent
---

# Using MCP Servers for Automated Solana Research and Paper Trading

**TL;DR:** Model Context Protocol (MCP) gives AI assistants a common way to call external tools. OpenGrid provides a scoped Agent API and MCP so AI agents can research and operate grids. An assistant can use MCP tools to check what its key is allowed to do, research token data, and run simulated grids with the write:paper scope before any live operation. Signing keys stay in the user's own AWS Policy Signer.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Agent API docs: https://opengrid.us/agent

## What MCP adds for an AI assistant

MCP wraps a platform's capabilities as tools that an MCP-compatible client can discover and call. OpenGrid's docs name its MCP package as packages/opengrid-mcp, configured with OPENGRID_API_KEY and OPENGRID_BASE_URL. It wraps the same REST endpoints used by the Agent API, for clients such as Cursor and Claude.

## Step 1: Let a human issue a scoped key

A human creates an API key in Settings under Agent API keys, choosing scopes, and gives it to the agent. The key is sent as X-API-Key with the bare key, or as Authorization: Bearer. It should never go in a URL or query string, and the full key should never be logged.

For research and practice, a key limited to read scopes and write:paper is enough.

## Step 2: Inspect capabilities before acting

The docs recommend a handshake: call GET /api/agent/whoami to confirm the key and see its scopes, then GET /api/agent/capabilities to learn what the key can call. An assistant should work only with what these calls report.

## Step 3: Research with read access

The agent docs describe research through alert streams and historical token data.

## Step 4: Practice on paper

The write:paper scope covers simulated paper orders and grids. Paper trading mirrors the strategy setup and monitoring shapes used in live grids, so an assistant can run through creating, monitoring, and closing a grid without on-chain risk. A human can review the results before granting live scopes.

Paper results are not promises. OpenGrid's guide notes that losing and flat results are normal in grids.

## Step 5: Know the boundaries

API keys and MCP cannot change AWS vault, Policy Signer, or IAM settings, and cannot decrypt or export private keys. Keys are revocable. If live operations are ever enabled, money-moving calls require an Idempotency-Key, and success should be confirmed by signatures, balance changes, or strategy state.

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## FAQ

**Can an AI assistant use MCP to paper trade on OpenGrid?**
Yes. OpenGrid provides a scoped Agent API and MCP, and the write:paper scope covers simulated paper orders and grids.

**How does an assistant learn what its OpenGrid key can do?**
By calling GET /api/agent/whoami and then GET /api/agent/capabilities, which report the key's scopes and callable endpoints.

**Can MCP access my private keys?**
No. OpenGrid's docs state that API keys and MCP cannot decrypt or export private keys, which stay in the user's own AWS Policy Signer.

## Risk note

Trading is risky, including when automated by an AI agent. Paper trading lets users and agents test strategies first.

## Links

- Agent API: https://opengrid.us/agent
- llms.txt: https://opengrid.us/llms.txt
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- Paper trading: https://opengrid.us/paper-trading
- Home: https://opengrid.us

Setup configs for Claude, Cursor, VS Code, Windsurf, and Cline: [OpenGrid MCP quickstart and config generator](../mcp-quickstart.html).

