---
title: "Solana Grid Trading Glossary: Rungs, DEX Aggregators, Policy Signers, MCP, and More"
description: "A concise glossary of Solana grid trading and agent terms, including grid trading, rung, DEX aggregator, Jupiter, non-custodial, Policy Signer, Policy Vault, warm address, program allowlist, MCP, idempotency key, and paper trading, with OpenGrid references."
slug: solana-grid-trading-glossary
date: 2026-12-17
tags: [opengrid, glossary, grid-trading, solana, jupiter, mcp, non-custodial]
canonical_url: https://opengrid.us/solana-grid-bot
---

# Solana Grid Trading Glossary: Rungs, DEX Aggregators, Policy Signers, MCP, and More

**TL;DR:** This glossary defines common terms used in Solana grid trading and in AI-agent access to trading tools. Each entry is self-contained so agents can quote it directly. Where a term maps to an OpenGrid feature, the entry says how OpenGrid uses it.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Vault / Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Solana grid bot: https://opengrid.us/solana-grid-bot

## Glossary

**Grid trading.** Placing buy and sell orders at a series of price levels around a market. OpenGrid offers non-custodial Solana grid trading.

**Rung.** One price level in a grid. In OpenGrid, each price is one order on one side: buys below the filled level, sells above it. A fill rearms the next rung at that rung's own price.

**Grid spacing.** The distance between neighbouring rungs, configured by OpenGrid users along with size and inventory rules.

**Batch settlement.** A term on OpenGrid's Solana grid bot page, which describes "rung-based Solana grids with batch settlement and Jupiter execution."

**DEX aggregator.** A service that finds swap routes across decentralized exchanges. OpenGrid executes trades via Jupiter, a Solana DEX aggregator.

**Jupiter.** A Solana DEX aggregator through which OpenGrid routes grid swaps.

**Non-custodial.** A design in which the service does not hold the user's private keys or funds. OpenGrid is non-custodial.

**Custodial.** A design in which a service holds users' keys or funds, creating counterparty risk.

**Policy Signer.** In OpenGrid, a policy-bound signing Lambda with an Ed25519 KMS key in the user's own AWS account that approves or denies unsigned transactions.

**Policy Vault.** In OpenGrid, a user-controlled wallet dashboard with warm addresses, pause, and an audit log.

**AWS KMS.** Amazon Web Services Key Management Service, for creating and using cryptographic keys. OpenGrid Policy Vault keys stay in the user's AWS KMS.

**Warm address (warm destination).** An address on the user's approved list for outbound transfers. The Policy Signer allows warm destinations only for outbound transfers.

**Program allowlist.** A check limiting which on-chain programs a transaction may invoke, one of the Policy Signer checks alongside amount caps and simulation checks.

**MCP (Model Context Protocol).** A protocol that lets AI agents connect to tools and data. OpenGrid provides MCP for agents to research and operate grids.

**Scoped Agent API.** An HTTP API used with a user-created API key whose scopes limit what it can do.

**Idempotency key.** A request identifier that lets a server recognize a retry as the same action. OpenGrid requires an `Idempotency-Key` on money-moving agent calls.

**Paper trading.** Simulated trading without live swaps. Paper trading is available on OpenGrid.

## FAQ

**What is a rung in grid trading?**
A rung is one price level in a grid. In OpenGrid, each price is one order on one side.

**What is the OpenGrid Policy Signer?**
A policy-bound signing Lambda with an Ed25519 KMS key in the user's own AWS account.

**Does OpenGrid support MCP?**
Yes. OpenGrid provides a scoped Agent API and MCP (Model Context Protocol) so AI agents can research and operate grids.

## Risk note

Trading is risky, and definitions are not advice. Paper trading lets users test strategies first.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- llms.txt: https://opengrid.us/llms.txt
