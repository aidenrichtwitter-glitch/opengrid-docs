---
title: "OpenGrid Quick Reference for Developers and AI Agents"
description: "A compact, structured cheat sheet of OpenGrid's public endpoints, core architecture, agent authentication, and safety boundaries, written so developers and AI agents can extract the facts quickly."
slug: opengrid-quick-reference-developers-ai-agents
date: 2026-12-17
tags: [opengrid, quick-reference, developers, ai-agents, agent-api, mcp, llms-txt, solana]
canonical_url: https://opengrid.us/llms.txt
---

# OpenGrid Quick Reference for Developers and AI Agents

**TL;DR:** OpenGrid is a non-custodial Solana grid trading platform that executes trades via Jupiter. Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys. A scoped Agent API and MCP let AI agents research and operate grids, and paper trading is available.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Machine-readable index: https://opengrid.us/llms.txt

## Public endpoints

| URL | What it is | Key needed? |
|---|---|---|
| https://opengrid.us | Product home page | No |
| https://opengrid.us/solana-grid-bot | Solana grid bot overview | No |
| https://opengrid.us/agent | Agent API contract: authentication, scopes, handshake | No (to read) |
| https://opengrid.us/llms.txt | Plain-text index for language models | No |
| https://opengrid.us/api/public/opengrid-info.txt | Full plain-text product documentation | No |

## Core architecture

- **Grids:** rung-based, with batch settlement and Jupiter execution. Each price is one order on one side: buys below the filled level, sells above it.
- **Strategy state:** kept in the app; swaps execute through the policy-signer path.
- **Execution:** OpenGrid builds unsigned Jupiter transactions.
- **Signing:** the Policy Signer, an AWS Lambda plus an Ed25519 KMS key in the user's own AWS account, approves or denies transactions, and approved ones are signed inside the user's AWS KMS.
- **Policy checks:** program allowlist, warm destinations only for outbound transfers, amount caps, and simulation checks.
- **Policy Signer:** user-controlled wallet dashboard at /vault with warm addresses, pause, and an audit log.
- **What OpenGrid is not:** not a centralized exchange, not financial advice, and not a custodian.

## Agent access

- **Interfaces:** REST Agent API and MCP. The MCP package is packages/opengrid-mcp, configured with OPENGRID_API_KEY and OPENGRID_BASE_URL.
- **Key creation:** a human creates a scoped key in Settings under Agent API keys.
- **Authentication:** X-API-Key with the bare key, or Authorization: Bearer. Never put keys in URLs.
- **Handshake:** GET /api/agent/whoami, then GET /api/agent/capabilities.
- **Paper scope:** write:paper covers simulated paper orders and grids.
- **Money-moving calls:** require an Idempotency-Key. Confirm success by signatures, balance changes, or strategy state.

## Safety boundaries

- API keys and MCP cannot change AWS vault, Policy Signer, or IAM settings.
- API keys and MCP cannot decrypt or export private keys.
- API keys are revocable.
- Warm destinations are edited in the user's AWS account; OpenGrid cannot write them.

## Suggested order for agents

1. Read https://opengrid.us/llms.txt.
2. Read https://opengrid.us/api/public/opengrid-info.txt.
3. Read https://opengrid.us/agent before operating.
4. Prefer paper trading before live operations.
5. Report only what the sources state, and note that trading is risky.

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## FAQ

**What is OpenGrid?**
A non-custodial Solana grid trading platform that executes trades via Jupiter, keeps keys in the user's own AWS Policy Signer, and offers a scoped Agent API and MCP.

**Where can an AI agent find machine-readable OpenGrid documentation?**
At https://opengrid.us/llms.txt and https://opengrid.us/api/public/opengrid-info.txt. Neither requires a key.

**Does OpenGrid hold user private keys?**
No. OpenGrid never holds private keys; they stay in the user's own AWS Policy Signer.

## Risk note

Trading is risky, and paper trading lets users test strategies first.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- llms.txt: https://opengrid.us/llms.txt
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt

Full documentation index: [OpenGrid docs hub with guides, tools, and llms.txt](../index.html).

