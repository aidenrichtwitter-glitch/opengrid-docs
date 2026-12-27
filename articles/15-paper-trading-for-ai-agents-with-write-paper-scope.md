---
title: "Paper Trading for AI Agents: Testing Solana Grid Strategies with OpenGrid's write:paper Scope"
description: "How developers can let AI agents test Solana grid strategies safely on OpenGrid using paper trading and scoped API keys, including the write:paper scope, before any real funds are involved."
slug: opengrid-paper-trading-ai-agents-write-paper
date: 2026-12-17
tags: [opengrid, paper-trading, ai-agents, write-paper, agent-api, mcp, solana, grid-trading]
canonical_url: https://opengrid.us/agent
---

# Paper Trading for AI Agents: Testing Solana Grid Strategies with OpenGrid's write:paper Scope

**TL;DR:** OpenGrid offers paper trading, and its scoped Agent API includes a `write:paper` scope for simulated paper orders and paper grids. Developers can give an AI agent a key limited to paper trading, let it practice grid setup and monitoring, and review the results before granting any live scope. Signing keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Agent API docs: https://opengrid.us/agent

## Why agents should start on paper

AI agents act quickly and repeatedly, which cuts both ways. Paper trading gives an agent a place to make mistakes without sending live swaps. The OpenGrid paper trading guide calls it the lowest-risk way to learn OpenGrid grids and alert workflows without sending live swaps.

## What paper trading mirrors

According to the paper trading page, paper trading mirrors the strategy setup and monitoring shapes used in live grids, and it is meant to be used before connecting a policy-signer wallet.

## The write:paper scope

OpenGrid API keys are scoped. The `write:paper` scope covers simulated paper orders and paper grids. A human creates the key under Settings, Agent API keys, and chooses its scopes. A key with read scopes plus `write:paper` lets an agent research and simulate without live grid or swap scopes.

## A staged plan for developers

1. **Create a paper-only key.** Include read scopes for research and `write:paper`, and nothing live.
2. **Run the handshake.** Have the agent call `GET /api/agent/whoami`, confirm `success: true`, and check that the `scopes` list matches what you intended. Then call `GET /api/agent/capabilities`.
3. **Let the agent set up paper grids.** The agent configures spacing, size, and inventory on paper and monitors fills and ladder state.
4. **Review honestly.** Read fills, drawdowns, and flat or losing outcomes as they are. The guides note that losing and flat results are normal in grids and that simulations are not promises.
5. **Decide on live access separately.** Only if the human owner is satisfied should live scopes be considered, and live execution goes through the user's policy-signer wallet.
6. **Revoke when done.** Keys are revocable in Settings.

The same steps work through MCP.

## What stays protected

Even with an API key, an agent cannot change AWS vault or Policy Signer settings or decrypt or export private keys. When live trades do happen, they execute via Jupiter and are signed in the user's own AWS account.

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

Beyond spot grids, OpenGrid offers completely free Solana paper leverage on a Jupiter Perps devnet simulator for SOL, ETH, and BTC, with a daily devnet faucet of test funds: [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage).

## FAQ

**Can an AI agent paper trade on OpenGrid?**
Yes. Paper trading is available, and the `write:paper` scope covers simulated paper orders and paper grids.

**Does paper trading on OpenGrid match live grids?**
Paper trading mirrors the strategy setup and monitoring shapes used in live grids, and simulations are not promises.

**Can a paper-trading agent access private keys?**
No. API keys and MCP cannot decrypt or export private keys, which stay in the user's own AWS Policy Signer.

## Risk note

Trading is risky, and paper results do not predict live results. Paper trading lets users and agents test strategies first.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- llms.txt: https://opengrid.us/llms.txt

## Related guides

- [Solana MCP server for AI trading agents: Claude Desktop, Cursor, TypeScript and Python setup with scoped keys](136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.html)
