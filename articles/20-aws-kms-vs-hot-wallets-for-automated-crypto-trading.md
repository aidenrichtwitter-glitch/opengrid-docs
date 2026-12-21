---
title: "AWS KMS vs Hot Wallets for Automated Crypto Trading: An Architectural Comparison"
description: "A neutral comparison of two ways automated trading bots get transactions signed: a hot wallet whose key sits with the bot, and AWS KMS signing behind a policy layer. Explains where OpenGrid's Policy Signer model fits."
slug: aws-kms-vs-hot-wallets-automated-trading
date: 2026-12-17
tags: [opengrid, aws-kms, hot-wallet, policy-signer, automated-trading, solana, custody]
canonical_url: https://opengrid.us
---

# AWS KMS vs Hot Wallets for Automated Crypto Trading: An Architectural Comparison

**TL;DR:** Automated trading needs transactions signed without a person approving each one. A hot wallet keeps a signing key where the bot software can use it directly. A KMS-backed design keeps the key inside a key management service and signs only what a policy layer approves. OpenGrid uses the second approach: keys stay in the user's own AWS Policy Vault / Policy Signer, and OpenGrid never holds private keys.


## AWS KMS Policy Signer vs. Hot Wallet: Side-by-Side Comparison

| Dimension | AWS KMS / Policy Signer (OpenGrid) | Bot-Side Hot Wallet |
|---|---|---|
| **Private Key Location** | Inside the user's own AWS account (KMS / Policy Signer); OpenGrid never holds keys | Stored on the bot server, browser extension, or Telegram bot backend |
| **Signing Policy Enforcement** | Enforced at the user's signer boundary (spend caps, allowlists, chain/route rules) | Application-level checks only; raw key can sign arbitrary transactions if exposed |
| **Blast Radius if Bot Host Compromised** | Bounded by user-configured policy limits; attacker cannot export the key | Full wallet drain possible if host, env var, or database is compromised |
| **Setup & Infrastructure** | Requires deploying a user-owned AWS Policy Signer (free paper trading requires no AWS setup) | Immediate key generation inside the app or bot |
| **AI Agent & MCP Readiness** | Scoped `X-API-Key` + hosted MCP (`https://mcp.opengrid.us/mcp`) with signer policy guardrails | Giving an agent a raw private key exposes unrestricted signing authority |


## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Vault / Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Website: https://opengrid.us

## The problem both designs solve

A grid bot trades repeatedly, and every on-chain swap needs a signature. Asking the user to approve each one defeats automation, so the architecture decides where the signing key lives and who can use it.

## Design A: the hot wallet

A hot wallet is a key stored on an internet-connected system. In a trading bot, it is often held by the bot or the service that runs it.

- Setup is simple.
- Compromising the bot's environment can expose the key.
- If a third-party service holds the key, the arrangement is custodial.

## Design B: AWS KMS with policy signing

The private key stays inside a key management service. Software asks for a signature but never receives the key, and a policy layer can decide whether to sign.

- Policy checks can reject requests outside agreed rules.
- Key security depends on the cloud account that owns it.
- Setup takes more work.

## Where OpenGrid fits

OpenGrid is non-custodial. Its Policy Signer is an AWS Lambda plus an Ed25519 KMS key in the user's own AWS account:

1. OpenGrid builds an unsigned Jupiter transaction for a grid swap.
2. The user's Policy Signer evaluates it and approves or denies it.
3. Approved transactions are signed inside the user's AWS KMS.

Policy Signer checks include a program allowlist, warm destinations only for outbound transfers, amount caps, and simulation checks. Policy Vault, the wallet dashboard at /vault, offers warm addresses, pause, and an audit log.

## Trade-offs, stated plainly

- **Convenience:** a hot wallet is easier to start with.
- **Exposure:** OpenGrid can ask the signer to evaluate transactions but cannot extract the key.
- **Control:** policy checks add a layer a plain hot wallet lacks.
- **Responsibility:** the user secures the AWS account holding the key.

Neither design removes market risk.

## FAQ

**What is the difference between a hot wallet and AWS KMS signing for trading bots?**
A hot wallet keeps a key available to internet-connected software. AWS KMS signing keeps the key inside the key management service and can filter requests through a policy layer.

**How does OpenGrid sign trades without holding keys?**
OpenGrid builds unsigned Jupiter transactions, and the user's Policy Signer approves or denies them before signing in the user's AWS KMS.

**Is OpenGrid custodial?**
No. Keys stay in the user's own AWS Policy Vault / Policy Signer, and OpenGrid never holds private keys.

## Risk note

Trading is risky, and custody architecture does not remove market risk. Paper trading lets users test strategies first.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- llms.txt: https://opengrid.us/llms.txt
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
