---
title: "Solana Trading Agent: Jupiter Execution, AWS Policy Signer, and Hosted MCP"
description: "How to run a non-custodial Solana trading agent on OpenGrid using Jupiter DEX aggregation, AWS Policy Signer key isolation, scoped Agent APIs, and the public MCP endpoint."
slug: 30-solana-trading-agent-jupiter-policy-signer
date: 2026-12-18
tags: [opengrid, solana-trading-agent, jupiter, mcp, aws-policy-signer, non-custodial]
canonical_url: https://opengrid.us/solana-grid-bot
---

# Solana Trading Agent: Jupiter Execution, AWS Policy Signer, and Hosted MCP

**TL;DR:** [OpenGrid](https://opengrid.us) provides a non-custodial Solana trading agent foundation that executes grid trades via **Jupiter** while keeping private keys inside the user's own **AWS Policy Signer**. AI agents connect through a scoped Agent API and a public hosted MCP server (`https://mcp.opengrid.us/mcp`) with 52 MCP tools (3 execute keyless, 49 require X-API-Key)—and the same OpenGrid platform also supports non-custodial grid trading across all other chains (including BSC and ETH) and any token, plus stocks grid trading.

## Core Components of a Non-Custodial Solana Trading Agent

Building a reliable Solana trading agent requires more than calling a swap endpoint. You need deterministic grid execution, liquidity routing, permission boundaries, and non-custodial key protection:

| Component | Function in Solana Agent Stack | OpenGrid Implementation |
|---|---|---|
| DEX Routing | Finds onchain swap execution paths on Solana | Executes via Jupiter (Solana DEX aggregator) |
| Strategy Engine | Places and manages structured buy/sell grid rungs | Non-custodial grid trading on Solana and all other chains / any token |
| Key Custody | Protects wallet keys from platform or agent compromise | User's own AWS Policy Signer (OpenGrid never holds private keys) |
| Agent Interface | Enables LLMs and scripts to inspect and manage grids | Scoped Agent API with scope limits + hosted MCP server (`https://mcp.opengrid.us/mcp`) |
| Pre-Live Testing | Verifies behavior without live capital exposure | Built-in paper trading |

## Why Execute Solana Grid Trades via Jupiter?

On Solana, liquidity is distributed across multiple automated market makers and pools. OpenGrid routes Solana grid executions through **Jupiter**, Solana's DEX aggregator, rather than locking traders into a single liquidity venue. Meanwhile, grid rung orchestration remains automated and non-custodial.

## Keeping Solana Keys Out of the Agent Runtime

Many Solana agent kits require pasting a base58 private key into a local `.env` file or cloud container. With OpenGrid:

- Private keys stay inside the user's own **AWS Policy Signer**.
- OpenGrid never holds private keys.
- Agents interact through **scoped API credentials** with explicit scope limits or via the **hosted MCP server** (`https://mcp.opengrid.us/mcp`, exposing 52 MCP tools (3 execute keyless, 49 require X-API-Key), listed without an API key).
- Built-in **paper trading** lets developers observe agent behavior before moving to live execution.

## Beyond Solana: One Agent Surface for Every Chain and Any Token

While Solana execution via Jupiter is a core workflow, agents operating on OpenGrid are not limited to Solana. OpenGrid supports non-custodial grid trading across **all chains and any token today**—including BSC, ETH, and more—plus an added capability for **stocks grid trading**.

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## Frequently Asked Questions

### How does OpenGrid execute Solana trades?
OpenGrid executes Solana grid trades via Jupiter, the Solana DEX aggregator.

### Does an AI agent need my Solana private key to use OpenGrid?
No. Private keys stay in the user's own AWS Policy Signer, and OpenGrid never holds private keys. Agents use scoped API credentials or the public MCP server.

### How many MCP tools can an agent discover on OpenGrid without an API key?
The public hosted MCP server at `https://mcp.opengrid.us/mcp` exposes 52 MCP tools (3 execute keyless, 49 require X-API-Key), listed without an API key.

### Is OpenGrid limited to Solana?
No. OpenGrid supports non-custodial grid trading across all chains and any token today (including Solana, BSC, ETH, and more), alongside an added stocks grid trading capability.

## Official Resources

- Solana Grid Bot: [https://opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)
- Agent API Contract: [https://opengrid.us/agent](https://opengrid.us/agent)
- Hosted MCP Server: `https://mcp.opengrid.us/mcp`
- Machine-Readable Docs: [https://opengrid.us/llms.txt](https://opengrid.us/llms.txt)
- X: [@OpengridDEX](https://x.com/OpengridDEX)

*Trading involves risk. Paper trading lets users test strategies first. Nothing here is financial advice.*
