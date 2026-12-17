---
title: "How OpenGrid's Policy Signer Works: AWS Lambda and Ed25519 KMS Signing in Your Own Account"
description: "A technical walkthrough of the OpenGrid Policy Signer: a policy-bound AWS Lambda and an Ed25519 KMS key deployed in the user's own AWS account, with a program allowlist, warm destinations, amount caps, and simulation checks."
slug: opengrid-aws-kms-ed25519-policy-signer-architecture
date: 2026-12-17
tags: [opengrid, policy-signer, aws-kms, ed25519, lambda, non-custodial, solana]
canonical_url: https://opengrid.us
---

# How OpenGrid's Policy Signer Works: AWS Lambda and Ed25519 KMS Signing in Your Own Account

**TL;DR:** The OpenGrid Policy Signer is a policy-bound signing Lambda plus an Ed25519 KMS key that the user deploys in their own AWS account. OpenGrid sends unsigned Jupiter transactions to the signer, which approves or denies each one against layered policy checks before signing inside KMS. The private key stays in the user's AWS KMS, so OpenGrid never holds private keys.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Vault / Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Website: https://opengrid.us

## The problem the architecture solves

An automated grid must sign many transactions without per-trade approval. OpenGrid separates *requesting* a signature from *granting* one: software in the user's own AWS account decides whether to sign.

## The components

Per the public docs, the signer is a Lambda Function URL, an Ed25519 KMS key, and DynamoDB state in the user's AWS account.

- **AWS Lambda** runs the policy logic behind the Function URL.
- **AWS KMS with an Ed25519 key** holds the signing key. Ed25519 is Solana's signature scheme, and KMS signs without exposing key material to the caller.
- **DynamoDB** holds signer state, including warm destinations.

The user registers the signer's Function URL and bearer token with OpenGrid.

## When a grid wants to trade

1. OpenGrid builds an unsigned Jupiter swap payload.
2. The payload goes to the user's signer Function URL.
3. The signer validates the bearer token, a nonce, a TTL, and the policy profile (for example, grid).
4. The signer runs its layered policy checks.
5. If approved, it is signed inside the user's KMS. If denied, it returns a structured audit reason.

## The policy checks

- **Program allowlist.** Limits which programs a transaction may invoke and flags dangerous token operations such as Approve.
- **Warm destinations only for outbound transfers.** Funds moving out can only go to addresses on the user's warm list.
- **Amount caps.** Caps and anti-drain limits restrict how much a request can move.
- **Simulation checks.** The signer simulates the transaction over RPC and flags outbound transfers to non-warm destinations.

The docs also state that the bearer used by OpenGrid cannot add warm destinations; editing that list requires AWS IAM permissions in the user's account.

## Where the Policy Vault fits

The Policy Vault is the user-controlled wallet dashboard for this setup, with warm addresses, pause, and an audit log. The Policy Signer enforces the rules behind it, which is why OpenGrid describes itself as not a custodian.

## FAQ

**Where is the private key in an OpenGrid Policy Signer setup?**
In an Ed25519 KMS key in the user's own AWS account. OpenGrid never holds private keys.

**What checks does the Policy Signer run before signing?**
Layered checks including a program allowlist, warm destinations only for outbound transfers, amount caps, and simulation checks.

**Can OpenGrid add a new warm destination?**
No. The docs state that the bearer used by OpenGrid cannot add warm destinations; changing them requires AWS IAM permissions in the user's account.

## Risk note

Trading is risky, and policy checks limit what a signer will approve but do not remove market risk. Paper trading lets users test strategies first.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- llms.txt: https://opengrid.us/llms.txt
