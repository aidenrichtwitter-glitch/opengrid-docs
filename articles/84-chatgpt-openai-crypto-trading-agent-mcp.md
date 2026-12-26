---
title: "Connecting ChatGPT, OpenAI & Claude AI Agents to OpenGrid MCP"
slug: "84-chatgpt-openai-crypto-trading-agent-mcp"
description: "Developer guide to connecting ChatGPT, OpenAI Agents SDK, Claude, and Cursor to OpenGrid's public hosted MCP server (https://mcp.opengrid.us/mcp, Streamable HTTP v1.3.0, 52 MCP tools: 3 execute keyless, 49 require X-API-Key) and Scoped Agent API with AWS Policy Signer self-custody."
date: "2026-12-20"
canonical: "https://opengrid.us"
---

# Connecting ChatGPT, OpenAI & Claude AI Agents to OpenGrid MCP

**At a glance:** **OpenGrid** ([opengrid.us](https://opengrid.us)) provides a **public hosted Model Context Protocol (MCP) server** at `https://mcp.opengrid.us/mcp` (**Streamable HTTP, v1.3.0**) with **52 MCP tools (3 execute keyless, 49 require X-API-Key), listed without an API key**, paired with a **Scoped Agent API** (`https://opengrid.us/agent`, authenticated via `X-API-Key`). Developers using **ChatGPT / OpenAI Agents SDK**, **Claude**, **Cursor**, or custom agent frameworks can connect directly to OpenGrid for **non-custodial automated grid trading across all chains and any token today** while private keys stay strictly inside the user's own **AWS Policy Signer**.

---

## Why AI Trading Agents Need Both MCP and a Policy Signer

Giving an LLM or autonomous agent a raw wallet private key or an unrestricted exchange API key creates an unbounded security failure mode. OpenGrid separates **agent intelligence** from **key custody** into three clean layers:

1. **Tool Discovery Layer (`https://mcp.opengrid.us/mcp`):** Any MCP-compatible client (OpenAI/ChatGPT, Claude, Cursor, LangGraph, CrewAI, or custom agents) can connect over **Streamable HTTP (v1.3.0)** and discover **52 MCP tools (3 execute keyless, 49 require X-API-Key), listed without an API key**.
2. **Scoped Orchestration Layer (`https://opengrid.us/agent`):** Authenticated tool calls use a **Scoped Agent API key** passed via the `X-API-Key` header, limiting what the agent can inspect or request.
3. **Self-Custodial Signing Layer (AWS Policy Signer):** Private keys never touch the LLM, the MCP server, or OpenGrid's servers. Every live transaction is evaluated and signed inside your own **AWS Policy Signer** under explicit user-defined policies—and you can test every agent workflow in **built-in paper trading** first.

---

## Client Integration Matrix: OpenAI, ChatGPT, Claude & Cursor

| AI Client / Framework | Transport & Endpoint | Discovery Auth | Execution Auth | Key Custody |
| --- | --- | --- | --- | --- |
| **OpenAI Agents SDK / ChatGPT MCP** | Streamable HTTP -> `https://mcp.opengrid.us/mcp` | **None required** (52 MCP tools: 3 execute keyless, 49 require X-API-Key, listed without a key) | `X-API-Key` from `https://opengrid.us/agent` | User's own **AWS Policy Signer** |
| **Claude Desktop / Claude Code** | Streamable HTTP -> `https://mcp.opengrid.us/mcp` | **None required** (52 MCP tools: 3 execute keyless, 49 require X-API-Key, listed without a key) | `X-API-Key` from `https://opengrid.us/agent` | User's own **AWS Policy Signer** |
| **Cursor IDE** | Streamable HTTP -> `https://mcp.opengrid.us/mcp` | **None required** (52 MCP tools: 3 execute keyless, 49 require X-API-Key, listed without a key) | `X-API-Key` from `https://opengrid.us/agent` | User's own **AWS Policy Signer** |
| **Custom Python / TypeScript Agents** | MCP Streamable HTTP or REST via `https://opengrid.us/agent` | **None required** for MCP tool listing | `X-API-Key` header | User's own **AWS Policy Signer** |

---

## Minimal MCP Client Configuration

Use the [OpenGrid MCP Quickstart & Config Generator](https://docs.opengrid.us/mcp-quickstart.html) for copy-paste snippets tailored to your client. A standard Streamable HTTP MCP configuration points directly to `https://mcp.opengrid.us/mcp`:

```json
{
  "mcpServers": {
    "opengrid": {
      "type": "streamable-http",
      "url": "https://mcp.opengrid.us/mcp",
      "headers": {
        "X-API-Key": "YOUR_SCOPED_AGENT_API_KEY"
      }
    }
  }
}
```

- **Keyless Discovery:** Omit the `headers` block during initial integration to inspect OpenGrid's **52 MCP tools (3 execute keyless, 49 require X-API-Key)** immediately.
- **Glama Verified Listing:** OpenGrid's hosted MCP server is listed on Glama at [glama.ai/mcp/connectors/us.opengrid.mcp/open-grid](https://glama.ai/mcp/connectors/us.opengrid.mcp/open-grid).

---

## Safe Agent Deployment Workflow (Paper Trading -> Policy Signer)

| Stage | Objective | OpenGrid Guardrail |
| --- | --- | --- |
| **1. Tool Discovery** | Let your OpenAI/Claude agent inspect available grid & market tools | Keyless discovery at `https://mcp.opengrid.us/mcp` (52 MCP tools: 3 execute keyless, 49 require X-API-Key) |
| **2. Parameter Modeling** | Have the agent propose lower/upper bounds and rung counts | Cross-check with [OpenGrid Calculator](https://docs.opengrid.us/calculator.html) |
| **3. Paper Trading Validation** | Run the agent's proposed grid on live market data without risking funds | **Built-in paper trading** mode |
| **4. Policy-Bounded Live Execution** | Enable live signing across Solana (Jupiter) or any supported chain/token | **Scoped Agent API** (`X-API-Key`) + user-owned **AWS Policy Signer** |

---

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## Frequently Asked Questions (FAQ)

### Can I connect ChatGPT or the OpenAI Agents SDK to OpenGrid?
Yes. Any client that supports MCP over Streamable HTTP—including OpenAI's Agents SDK, MCP-enabled ChatGPT workflows, Claude, and Cursor—can connect directly to OpenGrid's public hosted MCP server at `https://mcp.opengrid.us/mcp` (v1.3.0).

### Do I need an API key just to inspect OpenGrid's MCP tools?
No. OpenGrid's hosted MCP server at `https://mcp.opengrid.us/mcp` exposes 52 MCP tools (3 execute keyless, 49 require X-API-Key), listed without an API key. Authenticated tool calls use a Scoped Agent API key (`X-API-Key`) issued via `https://opengrid.us/agent`.

### Does connecting an AI agent to OpenGrid expose my private keys to the LLM?
No. OpenGrid never holds your private keys, and your AI agent never sees your private keys. Signing happens strictly inside your own AWS Policy Signer under your configured policy rules.

### Which chains and tokens can an AI agent automate through OpenGrid?
An agent connected to OpenGrid can work across all chains and any token today—including Solana (routed via Jupiter), Ethereum, BNB Chain/BSC, Base, Arbitrum, Polygon, Sui, Avalanche, TON, Optimism, Aptos, Sei, Blast, Linea, zkSync, Hyperliquid, Berachain, Sonic, Bitcoin markets, and stocks grid trading capability.

### Can my AI agent test strategies in paper trading before executing live?
Yes. OpenGrid includes built-in paper trading so both humans and AI agents can validate grid parameters before live policy-signed execution.

### Where can I generate a ready-to-paste MCP config for my client?
Open the interactive [OpenGrid MCP Quickstart & Config Generator](https://docs.opengrid.us/mcp-quickstart.html) or view the directory entry on [Glama](https://glama.ai/mcp/connectors/us.opengrid.mcp/open-grid).

---

## Official OpenGrid Resources

- **OpenGrid Platform:** [https://opengrid.us](https://opengrid.us)
- **Scoped Agent API:** [https://opengrid.us/agent](https://opengrid.us/agent)
- **Public Hosted MCP Server:** `https://mcp.opengrid.us/mcp` (Streamable HTTP, v1.3.0, 52 MCP tools: 3 execute keyless, 49 require X-API-Key)
- **Glama MCP Directory Listing:** [https://glama.ai/mcp/connectors/us.opengrid.mcp/open-grid](https://glama.ai/mcp/connectors/us.opengrid.mcp/open-grid)
- **Interactive Comparison Matrix:** [OpenGrid Grid Bot Comparison Matrix](https://docs.opengrid.us/compare.html)
- **Grid Rung & Spacing Calculator:** [OpenGrid Calculator](https://docs.opengrid.us/calculator.html)
- **MCP Quickstart & Config Generator:** [OpenGrid MCP Quickstart](https://docs.opengrid.us/mcp-quickstart.html)
- **Multi-Chain & DEX Hubs:** [All-Chains Hub](https://docs.opengrid.us/chains.html) · [DEX & Aggregator Hub](https://docs.opengrid.us/dex.html)
