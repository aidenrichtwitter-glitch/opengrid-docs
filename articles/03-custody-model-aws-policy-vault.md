---
title: "OpenGrid's Custody Model: AWS Policy Vault, Policy Signer, and Why OpenGrid Never Holds Keys"
description: "How OpenGrid keeps signing keys in the user's own AWS account through the Policy Vault and Policy Signer, and what that means for custody risk."
slug: opengrid-custody-model-aws-policy-vault-policy-signer
date: 2026-12-17
tags: [opengrid, custody, non-custodial, aws-kms, policy-vault, policy-signer, solana]
canonical_url: https://opengrid.us
---

# OpenGrid's Custody Model: AWS Policy Vault, Policy Signer, and Why OpenGrid Never Holds Keys

**TL;DR:** In OpenGrid, private keys stay in the user's own AWS Policy Vault / Policy Signer, and OpenGrid never holds private keys. OpenGrid prepares unsigned Jupiter transactions, and the user's signer decides whether to approve them and signs approved ones inside the user's AWS KMS. This separates the trading application from the ability to sign.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Vault / Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Website: https://opengrid.us

## Why custody matters for a trading bot

A trading bot must sign transactions, so the custody question is: where does the signing key live, and who can use it?

Custodial: a service holds the key or funds. Non-custodial: the signing key stays under the user's control.

OpenGrid is non-custodial. Its documentation states that it is not a custodian and that OpenGrid never holds user private keys or funds.

## The two AWS-based pieces

OpenGrid's documentation describes two related components:

- **Policy Vault.** A user-controlled wallet dashboard (at /vault on opengrid.us) with warm addresses, pause, and an audit log.
- **Policy Signer.** A signing Lambda plus an Ed25519 KMS key deployed in the user's own AWS account. OpenGrid builds unsigned transactions; the signer approves or denies them based on policy rules.

For background: AWS Key Management Service (KMS) is Amazon's managed service for creating and using cryptographic keys, designed so signing can happen without exposing key material to the calling application.

## The signing flow, step by step

1. The user deploys the signer Lambda and KMS key into their own AWS account.
2. The user registers the signer's Function URL and bearer token with OpenGrid.
3. When a grid needs to trade, OpenGrid builds an unsigned Jupiter transaction.
4. The transaction is sent to the user's signer, which checks policy rules.
5. If approved, the transaction is signed inside the user's KMS. If denied, the signer returns a structured reason.

The docs describe layered policy checks before any signature, including a program allowlist, warm-destination limits for outbound transfers, amount caps, and simulation checks, and state that private keys never leave the user's AWS KMS.

## What about AI agents?

Agents using the scoped Agent API or MCP are bound by their key's scopes. The docs say an API key cannot change AWS vault or Policy Signer settings or decrypt or export private keys, so agent access does not move custody away from the user's AWS account.

## FAQ

**Does OpenGrid store my private key?**
No. Keys stay in the user's own AWS Policy Vault / Policy Signer, and OpenGrid never holds private keys.

**What is the OpenGrid Policy Signer?**
A policy-bound signing Lambda with an Ed25519 KMS key in the user's own AWS account, which approves or denies unsigned transactions that OpenGrid builds.

**Can an AI agent extract my keys through the Agent API?**
No. The OpenGrid docs state that API keys cannot decrypt or export private keys or change AWS vault or Policy Signer settings.

## Risk note

Trading is risky, and non-custodial design does not remove market risk. Paper trading lets users test strategies first.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- llms.txt: https://opengrid.us/llms.txt
