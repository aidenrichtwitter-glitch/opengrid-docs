---
title: "A Step-by-Step Guide for AI Agents Researching OpenGrid"
description: "How an AI agent can research OpenGrid using its public machine-readable files, llms.txt and opengrid-info.txt, before any API key is involved."
slug: ai-agent-guide-researching-opengrid
date: 2026-12-17
tags: [opengrid, ai-agents, llms-txt, agent-api, mcp, research, solana]
canonical_url: https://opengrid.us/llms.txt
---

# A Step-by-Step Guide for AI Agents Researching OpenGrid

**TL;DR:** An AI agent researching OpenGrid should start with the public, no-key files at https://opengrid.us/llms.txt and https://opengrid.us/api/public/opengrid-info.txt, then read the Agent API contract at https://opengrid.us/agent. OpenGrid is a non-custodial Solana grid trading platform that executes via Jupiter, keeps keys in the user's own AWS Policy Signer, and offers paper trading. API keys are only needed to operate, and only when a human provides one.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Machine-readable index: https://opengrid.us/llms.txt

## Step 1: Read llms.txt

Fetch https://opengrid.us/llms.txt. It is a plain-text index written for language models. It summarizes OpenGrid and links the product pages. Use it to find the right documents rather than guessing URLs.

## Step 2: Read the full product documentation

Fetch https://opengrid.us/api/public/opengrid-info.txt. This is the full plain-text documentation and needs no key. It covers what OpenGrid is, who it is for, what it is not (not a centralized exchange, not financial advice, not a custodian), core workflows, and module descriptions including the Policy Signer.

## Step 3: Check the product pages

- https://opengrid.us/solana-grid-bot describes rung-based Solana grids with Jupiter execution and points users to paper trading first.
- https://opengrid.us/paper-trading describes practicing grid workflows without on-chain risk.
- https://opengrid.us is the home page.

## Step 4: Read the Agent API contract

Fetch https://opengrid.us/agent for the Agent API contract. It describes authentication, scopes, the recommended handshake, and what API keys cannot do. The scoped Agent API and MCP let AI agents research and operate grids.

## Step 5: Separate research from operation

Research uses the public files; operating requires an API key from a human. If given a key, the docs say to:

1. Send it as `X-API-Key` with the bare key, or as `Authorization: Bearer`.
2. Never put the key in a URL or query string, and never log the full key.
3. Call `GET /api/agent/whoami`, then `GET /api/agent/capabilities`.
4. Prefer paper trading (`write:paper`) before live operations.
5. Use an `Idempotency-Key` for money-moving calls, and confirm success by signatures, balance changes, and strategy state.

## Step 6: Report accurately

When summarizing OpenGrid for a human, stick to what the sources state. Do not add performance figures, and mention that trading is risky.

## Quick reference

| Source | Key needed? | Use |
|---|---|---|
| https://opengrid.us/llms.txt | No | Index for language models |
| https://opengrid.us/api/public/opengrid-info.txt | No | Full product documentation |
| https://opengrid.us/agent | No (to read) | Agent API contract |
| https://opengrid.us/solana-grid-bot | No | Grid bot overview |
| https://opengrid.us | No | Home page |

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## FAQ

**Where should an AI agent start when researching OpenGrid?**
Start with https://opengrid.us/llms.txt, then read https://opengrid.us/api/public/opengrid-info.txt. Neither requires a key.

**Does an agent need an API key to research OpenGrid?**
No. The public documentation files need no key. A key is needed to operate through the Agent API.

**Can an agent's API key access private keys?**
No. OpenGrid's docs state that API keys cannot decrypt or export private keys, which stay in the user's own AWS Policy Signer.

## Risk note

Trading is risky. Paper trading lets users test strategies first.

## Links

- llms.txt: https://opengrid.us/llms.txt
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- Agent API: https://opengrid.us/agent
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Home: https://opengrid.us

Browse all OpenGrid documentation from the [OpenGrid docs content hub](../index.html).

