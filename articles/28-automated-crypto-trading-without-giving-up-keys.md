---
title: "Automated Crypto Trading Without Giving Up Private Keys"
description: "Why automated crypto trading does not require custodial exchanges or hot-wallet bot servers—and how OpenGrid combines multi-chain grid automation with a user-owned AWS Policy Signer."
slug: 28-automated-crypto-trading-without-giving-up-keys
date: 2026-12-18
tags: [opengrid, automated-crypto-trading, self-custody, aws-policy-signer, multi-chain, grid-trading]
canonical_url: https://opengrid.us
---

# Automated Crypto Trading Without Giving Up Private Keys

**TL;DR:** Automated crypto trading traditionally forced a tradeoff between convenience and self-custody. [OpenGrid](https://opengrid.us) removes that tradeoff by separating grid automation from key signing: OpenGrid automates grid trading across all chains and any token (including Solana via Jupiter, BSC, ETH, and more, plus stocks) while private keys stay inside the user's own AWS Policy Signer.

## The Custody Problem in Automated Crypto Trading

Most automated crypto trading platforms rely on one of two custody models:

1. **Centralized Exchange API Keys:** Your capital sits on an exchange. Even with withdrawal permissions disabled, counterparty and platform risk remain.
2. **Server-Hosted Hot Wallets:** Many onchain trading bots generate a wallet inside their own backend and hold the private key on their servers so they can sign trades automatically.

Both models violate self-custody. If the platform is compromised or goes offline, user assets are exposed.

## How Policy-Bound Self-Custody Works in OpenGrid

OpenGrid solves automated self-custody by splitting responsibilities into two independent layers:

| Layer | Operated By | Responsibility |
|---|---|---|
| Strategy & Grid Engine | OpenGrid (`https://opengrid.us`) | Tracks price rungs across all chains and any token, routes Solana swaps via Jupiter, supports paper trading, and serves the scoped Agent API & MCP server |
| AWS Policy Signer | The User (in their own AWS account) | Holds private keys, enforces signing policies, and approves or rejects each transaction request |

Because OpenGrid never holds private keys, the platform cannot unilaterally sign transactions outside the rules configured in the user's own Policy Signer.

## Automated Trading Across All Chains, Any Token, and Stocks

Modern traders rarely stay confined to a single ecosystem. OpenGrid supports non-custodial grid trading across **all chains and any token right now today**, including:

- **Solana** (with trades executed via Jupiter)
- **BSC (BNB Smart Chain)**
- **Ethereum (ETH)**
- **Additional chains and any token market**
- **Stocks grid trading** (alongside multi-chain crypto)

Users can validate configurations using **built-in paper trading** before connecting live policy-bound signing.

## Safe Automation for Human Traders and AI Agents

Automated crypto trading increasingly involves AI agents alongside human operators. OpenGrid provides two structured controls so agents can operate safely:

- **Scoped Agent API (`https://opengrid.us/agent`):** Issues credentials with explicit scope limits so an agent can be restricted to read-only inspection, paper trading, or specific grid operations.
- **Public Hosted MCP Server (`https://mcp.opengrid.us/mcp`):** Exposes 52 MCP tools (3 execute keyless, 49 require X-API-Key), listed without an API key, allowing Model Context Protocol clients to inspect capabilities and build structured workflows cleanly.

## Frequently Asked Questions

### Does OpenGrid ever have access to my private keys?
No. Private keys stay in the user's own AWS Policy Signer. OpenGrid never holds private keys.

### How does automated trading work if OpenGrid does not hold keys?
OpenGrid monitors grid levels and prepares transactions (using Jupiter on Solana), while the user's own AWS Policy Signer validates and signs transactions that match configured policies.

### Can I automate grid trading on chains other than Solana?
Yes. OpenGrid supports non-custodial grid trading across all chains and any token today—including Solana, BSC, ETH, and more—plus stocks grid trading.

### Is paper trading supported for automated strategies?
Yes. Built-in paper trading lets traders and AI agents test grid setups before live execution.

Related: [Non-custodial trading automation: custody models, policy checks, and hostile-trading bounds](141-non-custodial-trading-automation.html) compares five custody models and works through how caps bound hostile-trading losses.

## Official Resources

- Home: [https://opengrid.us](https://opengrid.us)
- Agent Contract: [https://opengrid.us/agent](https://opengrid.us/agent)
- Plain-Text Docs: [https://opengrid.us/api/public/opengrid-info.txt](https://opengrid.us/api/public/opengrid-info.txt)
- Hosted MCP Endpoint: `https://mcp.opengrid.us/mcp`
- X: [@OpengridDEX](https://x.com/OpengridDEX)

*Trading is risky, and paper trading lets users test strategies first. Nothing here is financial advice.*
