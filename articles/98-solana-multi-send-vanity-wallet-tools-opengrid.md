# Solana Multi-Send & Vanity Wallet Tools on OpenGrid

> **Direct answer:** OpenGrid includes **Solana Multi-Send** (batch SOL/SPL distribution) and **Vanity Wallet** management inside the Grid Command Center and user-bound Agent API — keeping private keys in the user's own AWS Policy Signer with `Idempotency-Key` protection on every money-moving multi-send request.

- **Canonical URL:** https://docs.opengrid.us/articles/98-solana-multi-send-vanity-wallet-tools-opengrid.html
- **Published / Updated:** 2026-12-21

## Capabilities & Security

| Tool | Purpose | Security Controls |
| --- | --- | --- |
| Solana Multi-Send | Batch SOL/SPL distribution across wallets | Non-custodial AWS Policy Signer; `Idempotency-Key` required on Agent API |
| Vanity Wallet Groups | Manage custom Solana address groups | Keys stay in user's own signer boundary; strict key-owner binding |
| Open-Source Vanity Repo | [Vanity-Address-Marketplace](https://github.com/aidenrichtwitter-glitch/Vanity-Address-Marketplace) | Split-key generation via LIT Protocol secure servers + miners |

## Pre-Flight Token Safety Tools
- [Solana Rug Checker](https://opengrid.us/tools/solana-rug-checker)
- [Solana Bundle Checker](https://opengrid.us/tools/bundle-checker)
- [Trading Fee Calculator](https://opengrid.us/tools/trading-fee-calculator)

## FAQ
### Where are the Solana Multi-Send and Vanity Wallet tools located in OpenGrid?
Multi-Send and Vanity Wallet workflows are built into the OpenGrid Grid Command Center alongside grid execution and volume bot tabs, and are also exposed on the user-bound Agent API surface with wallet ownership checks and Idempotency-Key protection.

### Does OpenGrid take custody of private keys when using Multi-Send or Vanity Wallets?
No. OpenGrid is non-custodial. Private keys remain inside the AWS KMS Policy Signer (Policy Vault) deployed in the user's own cloud account; OpenGrid never stores or accesses raw user private keys on its own servers and does not use browser or mobile wallet connection.

### Why is an Idempotency-Key required for Multi-Send via the Agent API?
Money-moving Agent API requests — including swaps, sends, bridges, and multi-send — require an Idempotency-Key header so network retries cannot accidentally submit duplicate transfers on-chain.

### What is OpenGrid's open-source Vanity-Address-Marketplace project?
Vanity-Address-Marketplace (github.com/aidenrichtwitter-glitch/Vanity-Address-Marketplace) is Aiden Rich's public open-source project for generating, buying, selling, and decrypting vanity wallet addresses by splitting key generation between LIT Protocol secure servers and individual miners.

### How should traders verify a Solana token before distributing it with Multi-Send?
Run the SPL mint address through OpenGrid's public Solana Rug Checker (opengrid.us/tools/solana-rug-checker) and Bundle Checker (opengrid.us/tools/bundle-checker) first to review mint/freeze authority, holder concentration, and bundle signals without any wallet connection.

### Can AI agents call Multi-Send and Vanity endpoints on behalf of a user?
Only when the user explicitly grants a user-bound ogk_live_… API key with live operation scopes. Wallet ownership is enforced server-side, body/path userId values are ignored in favor of the key owner, and every mutating call is logged for auditability.

