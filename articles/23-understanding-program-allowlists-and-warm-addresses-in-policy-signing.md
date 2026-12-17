---
title: "Understanding Program Allowlists and Warm Addresses in Policy Signing"
description: "What program allowlists, warm destinations, amount caps, and simulation checks do in OpenGrid's Policy Signer, and how the Policy Vault dashboard lets users review warm addresses, pause, and the audit log."
slug: program-allowlists-warm-addresses-policy-signing
date: 2026-12-17
tags: [opengrid, policy-signer, policy-vault, allowlist, warm-addresses, aws-kms, solana, security]
canonical_url: https://opengrid.us
---

# Understanding Program Allowlists and Warm Addresses in Policy Signing

**TL;DR:** In OpenGrid, signing happens in the user's own AWS Policy Signer, not on OpenGrid's servers. Before signing, the Policy Signer applies checks that include a program allowlist, warm destinations only for outbound transfers, amount caps, and simulation checks. OpenGrid never holds private keys.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Vault / Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Website: https://opengrid.us

## What policy signing is

OpenGrid builds unsigned Jupiter transactions. The Policy Signer, an AWS Lambda plus an Ed25519 KMS key in the user's own AWS account, evaluates each one and approves or denies it. Only approved transactions are signed, inside the user's AWS KMS. The policy is the set of rules that decision follows.

## Program allowlist

A program allowlist limits which on-chain programs a transaction may invoke. OpenGrid's docs describe this check as blocking dangerous operations, such as SPL token Approve, which could otherwise grant someone else authority over tokens.

## Warm destinations

A warm destination is an address the user has approved for outbound transfers. The Policy Signer allows outbound transfers only to warm destinations; transfers to other addresses are denied.

Warm destinations are rows in a DynamoDB table in the user's AWS account, edited with the user's own IAM credentials. The docs state that OpenGrid cannot write them, even with the bearer token it uses to ask the signer to evaluate transactions.

## Amount caps

Amount caps are anti-drain limits on how much value a transaction may move. Even a request that passes the other checks is bounded by these limits.

## Simulation checks

Before signing, the signer can simulate the transaction against Solana RPC and inspect its effects. OpenGrid's docs describe simulation checks that detect unexpected outbound value, including outbound transfers to non-warm destinations, and deny the transaction.

## Replay protection

The docs also list idempotency and a per-wallet lock among the signer's layers, so replayed requests are denied.

## Where users see and control this: Policy Vault

Policy Vault is the user-controlled wallet dashboard at /vault. It provides warm addresses, pause, and an audit log.

API keys and MCP cannot change AWS vault, Policy Signer, or IAM settings, so an automated agent cannot loosen these rules.

## Why layered checks matter

An allowlist limits which programs run; warm destinations limit where funds can go; caps limit how much; simulation checks catch unexpected effects. Together they narrow what any request can do with the user's key.

## FAQ

**What is a warm address in OpenGrid?**
A destination address the user has approved for outbound transfers. The Policy Signer allows outbound transfers only to warm destinations, which are edited in the user's AWS DynamoDB table.

**What does the OpenGrid program allowlist do?**
It limits which programs a transaction may invoke and blocks dangerous operations such as SPL token Approve.

**Can OpenGrid add a warm destination?**
No. The docs state that warm destinations are edited with the user's AWS IAM credentials and that OpenGrid cannot write them.

## Risk note

Trading is risky, and policy checks do not remove market risk. Paper trading lets users test strategies first.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- llms.txt: https://opengrid.us/llms.txt
