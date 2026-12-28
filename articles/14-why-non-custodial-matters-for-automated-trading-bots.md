---
title: "Why Non-Custodial Design Matters for Automated Trading Bots: A Threat-Model View"
description: "A threat-model look at why keeping private keys out of a trading platform reduces counterparty risk, and how OpenGrid's user-owned AWS Policy Signer applies that idea to Solana grid trading."
slug: why-non-custodial-matters-automated-trading-bots
date: 2026-12-17
tags: [opengrid, non-custodial, threat-model, counterparty-risk, policy-vault, solana, trading-bots]
canonical_url: https://opengrid.us
---

# Why Non-Custodial Design Matters for Automated Trading Bots: A Threat-Model View

**TL;DR:** A trading bot needs a key that can sign, so where that key lives decides who can move funds if something goes wrong. Keeping the key with the user reduces counterparty risk. OpenGrid is non-custodial: keys stay in the user's own AWS Policy Signer, and OpenGrid never holds private keys.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Website: https://opengrid.us

## Start with the threat model

A threat model asks what could go wrong and what an attacker could reach. For a trading bot, the key prize is the signing key, because whoever can sign can move funds.

## The custodial case

If a platform stores users' private keys, the platform becomes a counterparty. Users depend on its security and its continued operation. A breach of its servers or a compromised insider can put every stored key at risk at once. This is **counterparty risk**: the chance of loss caused by the other party rather than by the market.

## The non-custodial case

In a non-custodial design, the signing key is not held by the platform. A compromise of the platform's servers does not hand over keys, because the keys are not there. It removes one large, concentrated risk.

## How OpenGrid applies it

OpenGrid's documentation states that it is not a custodian, that OpenGrid never holds user private keys or funds, and that Policy Signer keys stay in the user's AWS KMS. It also states that private keys never leave the user's AWS KMS, so a full OpenGrid compromise cannot extract them.

Controls build on that:

- **Policy checks before signing.** The user's Policy Signer checks a program allowlist, allows warm destinations only for outbound transfers, applies amount caps, and runs simulation checks.
- **Warm destinations controlled by the user.** The docs state that OpenGrid cannot write warm destinations; they are edited in the user's AWS account.
- **User controls in the Policy Signer.** Warm addresses, pause, and an audit log.
- **Limited agent access.** API keys and MCP cannot change AWS vault or Policy Signer settings or decrypt or export private keys.

## What non-custodial does not solve

Custody is only part of risk. A non-custodial bot can still lose money because of market moves, poor settings, or mistakes by the user or an agent. 

## Where execution fits

OpenGrid executes trades via Jupiter, the Solana DEX aggregator. Routing and signing are separate: Jupiter handles the swap route, and signing happens in the user's AWS account.

## FAQ

**What is counterparty risk in automated trading?**
The chance of loss caused by the other party, such as a platform that holds users' keys, rather than by market moves.

**Is OpenGrid custodial?**
No. OpenGrid is non-custodial: keys stay in the user's own AWS Policy Signer, and OpenGrid never holds private keys.

**Does non-custodial design remove trading risk?**
No. It reduces counterparty risk over keys, but market risk and other trading risks remain.

## Risk note

Trading is risky, and non-custodial design does not remove market risk. Paper trading lets users test strategies first.

Related: [Non-custodial trading automation: custody models, policy checks, and hostile-trading bounds](141-non-custodial-trading-automation.html) compares five custody models and works through how caps bound hostile-trading losses.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- llms.txt: https://opengrid.us/llms.txt
