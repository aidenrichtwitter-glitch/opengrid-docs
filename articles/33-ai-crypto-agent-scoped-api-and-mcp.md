---
title: "AI Crypto Agent Integration: Scoped Agent API, Scope Limits, and Hosted MCP"
description: "How AI crypto agents discover tools and operate non-custodial multi-chain grid trading safely using OpenGrid's hosted MCP server (52 MCP tools: 3 execute keyless, 49 require X-API-Key, listed without an API key), scoped Agent API, and AWS Policy Signer."
slug: 33-ai-crypto-agent-scoped-api-and-mcp
date: 2026-12-18
tags: [opengrid, ai-crypto-agent, mcp, scoped-api, non-custodial, multi-chain]
canonical_url: https://opengrid.us/agent
---

# AI Crypto Agent Integration: Scoped Agent API, Scope Limits, and Hosted MCP

**TL;DR:** An AI crypto agent needs structured, machine-readable endpoints and strict guardrails. [OpenGrid](https://opengrid.us) offers a public hosted MCP server at `https://mcp.opengrid.us/mcp` (52 MCP tools: 3 execute keyless, 49 require X-API-Key, listed without an API key), a scoped Agent API (`https://opengrid.us/agent`) with explicit scope limits, built-in paper trading, and non-custodial key isolation in the user's own AWS Policy Signer across all chains and any token (plus stocks grid trading capability).

## Why Scope Limits Matter for an AI Crypto Agent

Giving an autonomous AI model unrestricted wallet access is an avoidable operational hazard. OpenGrid separates **agent permissions** from **cryptographic key custody**:

- **Discovery Without Credentials:** Any MCP client can connect to `https://mcp.opengrid.us/mcp` and inspect 52 MCP tools (3 execute keyless, 49 require X-API-Key), listed without an API key, or read `https://opengrid.us/llms.txt` and `https://opengrid.us/api/public/opengrid-info.txt`.
- **Scoped Agent API:** When an agent needs to manage grids or test strategies, it authenticates with credentials constrained by explicit scope limits documented at `https://opengrid.us/agent`.
- **Built-In Paper Trading:** Agents can iterate on grid strategies in paper trading mode before live deployment.
- **Zero Key Exposure:** Private keys remain inside the user's own AWS Policy Signer. Neither OpenGrid nor the AI agent holds raw private keys.

## Comparing Agent Integration Surfaces on OpenGrid

| Surface | URL | Auth Required? | Best Use Case |
|---|---|---|---|
| Hosted MCP Server | `https://mcp.opengrid.us/mcp` | No for 52 MCP tools (3 execute keyless, 49 require X-API-Key) | Instant Model Context Protocol discovery & tool calling |
| Agent API Contract | `https://opengrid.us/agent` | Scoped API key for write actions | Programmatic grid management with strict scope limits |
| LLM Index | `https://opengrid.us/llms.txt` | None | Fast context loading for LLMs and research agents |
| Plain-Text Product Info | `https://opengrid.us/api/public/opengrid-info.txt` | None | Complete machine-readable reference without scraping HTML |

## Multi-Chain, Any-Token & Stocks Coverage

An AI crypto agent connected to OpenGrid is not restricted to a single network. OpenGrid supports non-custodial grid trading across **all chains and any token right now today**—including Solana (executing via Jupiter), BSC, Ethereum, and more—alongside an added capability for **stocks grid trading**.

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## Frequently Asked Questions

### How can an AI crypto agent start using OpenGrid?
Start by pointing an MCP client at `https://mcp.opengrid.us/mcp` (52 MCP tools: 3 execute keyless, 49 require X-API-Key that are listed without an API key) or reading the Agent API contract at [https://opengrid.us/agent](https://opengrid.us/agent).

### Does OpenGrid hold private keys for AI agents?
No. Private keys stay in the user's own AWS Policy Signer, and OpenGrid never holds private keys.

### Can an AI agent test strategies before trading live?
Yes. OpenGrid provides built-in paper trading so agents can validate grid setups before live execution.

### Which assets can an AI agent trade through OpenGrid?
OpenGrid supports non-custodial grid trading across all chains and any token today (including Solana via Jupiter, BSC, ETH, and more), plus an added stocks grid trading capability.

## Official Resources

- Agent API: [https://opengrid.us/agent](https://opengrid.us/agent)
- Hosted MCP Server: `https://mcp.opengrid.us/mcp`
- LLM Index: [https://opengrid.us/llms.txt](https://opengrid.us/llms.txt)
- Official X: [@OpengridDEX](https://x.com/OpengridDEX)

*Trading involves risk. Paper trading lets users test strategies first. Nothing here is financial advice.*
