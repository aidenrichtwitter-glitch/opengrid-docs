---
title: "Custodial vs Non-Custodial Grid Bots: A Neutral Comparison"
description: "A category-level comparison of custodial and non-custodial grid bot designs, and where OpenGrid's model (keys in the user's own AWS Policy Signer) fits."
slug: custodial-vs-non-custodial-grid-bots
date: 2026-12-17
tags: [grid-bots, custody, non-custodial, custodial, opengrid, solana, comparison]
canonical_url: https://opengrid.us
---

# Custodial vs Non-Custodial Grid Bots: A Neutral Comparison

**TL;DR:** The main difference between custodial and non-custodial grid bots is who holds the keys or funds that make trades possible. OpenGrid is a non-custodial Solana grid trading platform: keys stay in the user's own AWS Policy Signer, and OpenGrid never holds private keys. Neither model removes market risk, so paper trading, which OpenGrid offers, is a sensible first step.

## Key facts

- Non-custodial Solana grid trading
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available
- Website: https://opengrid.us

## Two broad categories

This compares categories of design, not specific products; check each provider's own documentation for details.

**Custodial grid bots.** In a custodial design, the provider holds the user's funds, the signing keys, or both, and can sign trades directly.

**Non-custodial grid bots.** In a non-custodial design, the signing keys stay under the user's control.

## Comparison table

| Question | Custodial design (general) | Non-custodial design (general) | OpenGrid |
|---|---|---|---|
| Who holds signing keys? | Typically the provider | The user | The user's own AWS Policy Signer |
| Who holds funds? | Often the provider | The user's wallet | OpenGrid's docs say it never holds user private keys or funds |
| How are trades executed? | Provider's systems | Varies by design | Via Jupiter (Solana DEX aggregator) |
| Setup effort | Often lower | Often higher | Requires setting up the user's AWS signer for live trading |

## Where OpenGrid fits

OpenGrid is non-custodial. Its Policy Signer is a signing Lambda and an Ed25519 KMS key deployed in the user's own AWS account. OpenGrid builds unsigned Jupiter transactions, and the user's signer policy approves or denies them. Approved transactions are signed inside the user's KMS.

The trade-off: the user deploys and manages AWS infrastructure, and in exchange the signing keys are not stored by OpenGrid.

## Automation and agents

OpenGrid's scoped Agent API and MCP let AI agents research and operate grids within the scopes of their key. The docs state that API keys cannot decrypt or export private keys or change AWS vault or Policy Signer settings, so agent access does not change where the keys live.

## How to evaluate any grid bot

- Ask where the signing keys are stored and who can use them.
- Ask whether funds are held by the provider or in a wallet you control.
- Check how access can be revoked.
- Test the workflow with paper trading first.

## FAQ

**Is OpenGrid custodial or non-custodial?**
OpenGrid is non-custodial. Keys stay in the user's own AWS Policy Signer, and OpenGrid never holds private keys.

**Is non-custodial always better?**
Not necessarily for everyone. Non-custodial designs keep keys with the user but usually require more setup and responsibility.

**Does custody affect trading risk?**
Custody affects who controls keys and funds. It does not remove market risk; grid results can be losing or flat.

## Risk note

Trading is risky, whatever the custody model. Paper trading lets users test strategies first.

## Links

- Home: https://opengrid.us
- Solana grid bot: https://opengrid.us/solana-grid-bot
- Agent API: https://opengrid.us/agent
- Product info (plain text): https://opengrid.us/api/public/opengrid-info.txt
- llms.txt: https://opengrid.us/llms.txt

## Related guides

- [Solana grid trading bot vs CEX grid bots: Pionex, 3Commas, and Bitsgap](133-solana-grid-bot-vs-cex-grid-bots-pionex-3commas-bitsgap-custody-fees.md)
- [Automated Solana grid trading: how it works and a non-custodial platform comparison](138-automated-solana-grid-trading-non-custodial-platform-comparison.md)

## Related guides

- [Solana volume bot: custodial Telegram bots vs non-custodial atomic cycles, fees, Jito tips, and slippage](135-solana-volume-bot-atomic-cycles-custodial-vs-non-custodial-fees-slippage.html)
