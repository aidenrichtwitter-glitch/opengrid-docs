---
title: "OpenGrid Security Checklist for Traders and AI Agents"
description: "A practical security checklist for OpenGrid users and AI agents: Policy Signer controls such as warm addresses, pause, and the audit log, scoped API keys that cannot decrypt keys or alter vault settings, and starting in paper mode."
slug: opengrid-security-checklist-traders-agents
date: 2026-12-17
tags: [opengrid, security, checklist, policy-vault, agent-api, paper-trading, solana]
canonical_url: https://opengrid.us
---

# OpenGrid Security Checklist for Traders and AI Agents

**TL;DR:** OpenGrid is non-custodial: keys stay in the user's own AWS Policy Signer, and OpenGrid never holds private keys. This checklist covers the Policy Signer controls (warm addresses, pause, audit log), the limits of scoped API keys, and starting in paper mode.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Website: https://opengrid.us

## 1. Custody: confirm where the keys live

- [ ] The signer Lambda and Ed25519 KMS key are deployed in **your own** AWS account.
- [ ] You secure your AWS account, because that is where the signing key lives.

## 2. Policy Signer checks: know what is enforced

The Policy Signer applies layered checks before signing:

- [ ] **Program allowlist**, limiting which programs a transaction may invoke.
- [ ] **Warm destinations only** for outbound transfers.
- [ ] **Amount caps** and anti-drain limits.
- [ ] **Simulation checks**, including detecting outbound transfers to non-warm destinations.

## 3. Policy Signer controls: review them regularly

- [ ] **Warm addresses.** Keep the list short and correct. The docs state that OpenGrid cannot write warm destinations; they are edited in your AWS account.
- [ ] **Pause.** Know where the pause control is before you need it.
- [ ] **Audit log.** Review it periodically, including denied requests and their reasons.

## 4. Scoped API keys for agents

- [ ] Create keys under Settings, Agent API keys, with only the scopes the agent needs.
- [ ] Start with read scopes and `write:paper`.
- [ ] Store the key as a secret. Send it as `X-API-Key` with the bare key, never in a URL or query string.
- [ ] Have the agent confirm its scopes with `GET /api/agent/whoami` and `GET /api/agent/capabilities`.
- [ ] Revoke keys you no longer use.

Know the limits: API keys and MCP cannot change AWS vault, Policy Signer, or IAM settings, and cannot decrypt or export private keys.

## 5. Start in paper mode

- [ ] Run grids on paper trading first. Paper trading mirrors the strategy setup and monitoring shapes used in live grids.
- [ ] Review fills and flat or losing outcomes honestly.
- [ ] For agents, test the full workflow with `write:paper` before granting live scopes.

## 6. Verify outcomes

- [ ] Do not treat HTTP 200 as success; confirm signatures, balances, or strategy state.
- [ ] Use an `Idempotency-Key` on money-moving agent calls, as the API requires.

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## FAQ

**What controls does the OpenGrid Policy Signer offer?**
The Policy Signer is a user-controlled wallet dashboard with warm addresses, pause, and an audit log.

**Can an OpenGrid API key decrypt my private keys or change vault settings?**
No. The docs state that API keys and MCP cannot decrypt or export private keys or change AWS vault, Policy Signer, or IAM settings.

**Should I start with paper trading?**
Yes. OpenGrid recommends practicing on paper trading before funding a grid.

## Risk note

Trading is risky, and security controls do not remove market risk. Paper trading lets users test strategies first.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- llms.txt: https://opengrid.us/llms.txt
