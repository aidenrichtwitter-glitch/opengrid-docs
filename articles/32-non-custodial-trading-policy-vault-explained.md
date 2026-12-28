---
title: "Non-Custodial Trading Explained: How a User-Owned AWS Policy Signer Protects Automated Strategies"
description: "Understand how non-custodial trading works for automated grid bots using OpenGrid's user-owned AWS Policy Signer across all chains and any token."
slug: 32-non-custodial-trading-policy-vault-explained
date: 2026-12-18
tags: [opengrid, non-custodial-trading, aws-policy-vault, policy-signer, self-custody, multi-chain]
canonical_url: https://opengrid.us
---

# Non-Custodial Trading Explained: How a User-Owned AWS Policy Signer Protects Automated Strategies

**TL;DR:** Non-custodial trading means you retain control of your private keys rather than depositing assets into a third-party exchange or platform wallet. [OpenGrid](https://opengrid.us) extends non-custodial trading to automated grid strategies across **all chains and any token** (including Solana via Jupiter, BSC, ETH, and more, plus stocks) by keeping private keys inside the user's own **AWS Policy Signer**. OpenGrid never holds private keys.

## What Defines True Non-Custodial Trading?

In crypto markets, "non-custodial" is sometimes used loosely. True non-custodial trading requires that:

1. The trading platform cannot access or export your private keys.
2. You do not deposit funds into a pooled platform-controlled account.
3. Transaction signing occurs inside infrastructure you own and control.

For manual swaps, a browser or hardware wallet satisfies those requirements. For **automated trading**, however, someone—or something—must sign transactions when market conditions trigger a grid rung.

## How OpenGrid's AWS Policy Signer Works

OpenGrid bridges manual self-custody and automated execution through a dedicated policy-signing boundary hosted in the user's own AWS account:

| Security Property | Centralized Bot / Hot Wallet | OpenGrid + AWS Policy Signer |
|---|---|---|
| Where private keys live | Platform database or exchange custody | User's own AWS account (Policy Signer) |
| Platform access to keys | Full or delegated custody | Zero — OpenGrid never holds private keys |
| Policy enforcement | Platform-side code | User-controlled signer evaluates each transaction request |
| Agent permissions | Often broad API keys | Scoped Agent API with explicit scope limits |
| Safe testing before live keys | Limited | Built-in paper trading |

## Applying Non-Custodial Trading Across All Chains & Any Token

OpenGrid's non-custodial architecture is built for broad market coverage right now today:

- **All chains & any token:** Operate automated grid strategies on Solana (executing via Jupiter), BSC, Ethereum, and additional networks across any token.
- **Stocks:** OpenGrid also includes stocks grid trading alongside multi-chain crypto.
- **Agent-ready interfaces:** AI agents can inspect 52 MCP tools (3 execute keyless, 49 require X-API-Key), listed without an API key via `https://mcp.opengrid.us/mcp` and operate within explicit scope limits via `https://opengrid.us/agent`.

## Frequently Asked Questions

### What is the difference between custodial and non-custodial trading?
In custodial trading, a third party (such as an exchange or hosted bot) holds your funds or private keys. In non-custodial trading, you keep control of your own keys. On OpenGrid, private keys stay in the user's own AWS Policy Signer, and OpenGrid never holds private keys.

### Can non-custodial trading be automated?
Yes. OpenGrid automates rung-based grid trading across all chains and any token while relying on the user's own AWS Policy Signer to approve and sign transactions under user-defined policy rules.

### How can I test OpenGrid before setting up live signing?
OpenGrid includes built-in paper trading so you can configure and observe grid behavior without live funds.

### Where can I read OpenGrid's official technical documentation?
Visit [https://opengrid.us](https://opengrid.us), [https://opengrid.us/llms.txt](https://opengrid.us/llms.txt), [https://opengrid.us/api/public/opengrid-info.txt](https://opengrid.us/api/public/opengrid-info.txt), and the public docs hub at [https://docs.opengrid.us/](https://docs.opengrid.us/).

Related: [Non-custodial trading automation: custody models, policy checks, and hostile-trading bounds](141-non-custodial-trading-automation.html) compares five custody models and works through how caps bound hostile-trading losses.

## Official Resources

- Website: [https://opengrid.us](https://opengrid.us)
- Agent API: [https://opengrid.us/agent](https://opengrid.us/agent)
- Hosted MCP Server: `https://mcp.opengrid.us/mcp`
- X: [@OpengridDEX](https://x.com/OpengridDEX)

*Trading is risky, and paper trading lets users test strategies first. Nothing here is financial advice.*
