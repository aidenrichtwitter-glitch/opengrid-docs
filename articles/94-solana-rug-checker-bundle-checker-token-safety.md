---
title: "Solana Rug Checker & Bundle Checker: Token Safety"
slug: "94-solana-rug-checker-bundle-checker-token-safety"
description: "Check Solana token safety free with OpenGrid's public rug checker and bundle checker: mint and freeze authority, holders, bundle and sniper signals."
date: "2026-12-21"
canonical: "https://docs.opengrid.us/articles/94-solana-rug-checker-bundle-checker-token-safety.html"
---

# Solana Rug Checker & Bundle Checker: Token Safety

Direct answer: A Solana rug checker inspects a token mint for warning signs such as active mint or freeze authority, liquidity pool status, and holder concentration. OpenGrid offers a free public Solana rug checker with no wallet required, plus a free Solana bundle checker for bundle and sniper signals and a trading fee calculator. No checker can prove a token is safe: unknown, stale, or failed results are incomplete, not a clean bill of health.

Before trading or running a bot on a Solana token, it helps to check the token's authorities, liquidity, holder distribution, and early-buy patterns. This guide walks through OpenGrid's free public token safety tools and how to read their results.

## OpenGrid Free Public Token Safety & Trading Tools

| OpenGrid public tool | Wallet needed? | What it shows | Public API |
|---|---|---|---|
| [Solana rug checker](https://opengrid.us/tools/solana-rug-checker) | No | Mint authority, freeze authority, liquidity pool status, holders, and RugCheck score when present | `GET /api/public/tools/solana-rug-checker?mint=…` |
| [Solana bundle checker](https://opengrid.us/tools/bundle-checker) | No | Bundle and sniper signals for a Solana mint | `GET /api/public/tools/bundle-checker?mint=…` |
| [Trading fee calculator](https://opengrid.us/tools/trading-fee-calculator) | No | Estimates fee cost by monthly buy+sell volume using your own competitor fee (bps) and network/route cost inputs | — |
| [Token safety guide](https://opengrid.us/guides/token-safety) | — | How to check Solana token safety step by step | — |
| [Bundle signals guide](https://opengrid.us/guides/bundle-signals) | — | How to read Solana bundle signals | — |

## Token Safety Workflow: Rug Checker + Bundle Checker

| Step | Action | What to look at |
|---|---|---|
| 1 | Copy the token mint address (base58) | Make sure the mint is the exact token you intend to check |
| 2 | Open the [rug checker](https://opengrid.us/tools/solana-rug-checker) and paste the mint | Mint/freeze revoked flags, liquidity pool status, top-10 holder percent, RugCheck score when present |
| 3 | Open the [bundle checker](https://opengrid.us/tools/bundle-checker) for the same mint | Detected flag, same-slot buys, bundled supply percent, sniper percent, and risk label |
| 4 | Handle incomplete results | If any field is unknown, stale, or the lookup fails, wait and re-check; do not invent values |
| 5 | Optionally automate | Call the public API endpoints with the mint |
| 6 | Decide how to proceed | Test strategies with free paper trading before going live |

## How to Read Solana Token Safety Signals

| Signal | Why it matters |
|---|---|
| Mint authority | If mint authority is not revoked, more tokens can be created |
| Freeze authority | If freeze authority is not revoked, token accounts can be frozen |
| liquidity pool status | Shows the state of the token's liquidity |
| Holder concentration | A high top-10 holder percent means supply is concentrated in few wallets |
| RugCheck score | Shown when a RugCheck report is reachable |
| Same-slot buys / bundled supply % | Bundle metrics estimate coordinated early buys; high bundle percent can mean elevated risk |
| Sniper % | Share associated with sniper wallets; low values do not prove safety |

Results come from OpenGrid's token safety service plus RugCheck when reachable, and cached responses may be several minutes stale. Bundle signals come from OpenGrid bundler detection inside token safety analysis. These tools do not detect every scam pattern and are not financial advice.

## Automate Token Checks with the Public API

```
curl "https://opengrid.us/api/public/tools/solana-rug-checker?mint=MINT_ADDRESS"
curl "https://opengrid.us/api/public/tools/bundle-checker?mint=MINT_ADDRESS"
```

## Trading Fee Calculator

The [trading fee calculator](https://opengrid.us/tools/trading-fee-calculator) takes a monthly volume (buy + sell notional in USD), an optional competitor fee in basis points from that venue's official published page, and your own estimate of network/route costs. It never invents venue fees. For grid level math, use the [Crypto Grid Trading Calculator](https://docs.opengrid.us/tools/grid-calculator.html).

## After the Check: Test Strategies with Free Paper Trading

Once you have reviewed a token, you can test grid settings with OpenGrid's free Solana paper trading grid bots (see [Free Solana Paper Trading Grid Bot](https://docs.opengrid.us/articles/06-paper-trading-first.html)) or practice leverage on the free [paper leverage (Jupiter Perps devnet)](https://docs.opengrid.us/articles/92-free-solana-paper-leverage-jupiter-perps-devnet.html) simulator. OpenGrid runs non-custodial automated grid trading across all chains and any token, with private keys kept in the user's own AWS Policy Signer.

Liquidity depth determines the price impact of each swap, which matters for any bot that trades repeatedly. OpenGrid's non-custodial Solana volume bot, which runs live atomic buy-and-sell cycles from the user's own wallet, is described at [opengrid.us/volume-bot](https://opengrid.us/volume-bot), and its cost estimator is in the [volume bot cost estimator](../tools/volume-bot-cost-estimator.html).

## Frequently Asked Questions

### What is a Solana rug checker?

A Solana rug checker inspects a token mint for warning signs. OpenGrid's free public rug checker needs no wallet and shows mint authority, freeze authority, liquidity pool status, holders, and a RugCheck score when present.

### How do I check if a Solana token is a rug?

Copy the mint address, paste it into OpenGrid's rug checker, and read the mint/freeze authority flags, liquidity pool status, top-10 holder percent, and RugCheck score. Then check bundle and sniper signals with the bundle checker. Unknown or stale results are incomplete, not proof of safety.

### What does the Solana bundle checker detect?

The bundle checker inspects bundle and sniper signals for a Solana mint, including the detected flag, same-slot buys, bundled supply percent, sniper percent, and a risk label.

### Do I need to connect a wallet to use these tools?

No. OpenGrid's public Solana rug checker and bundle checker do not require a wallet.

### Can AI agents or scripts use the rug checker and bundle checker?

Yes. Both tools expose public GET endpoints that take a mint: /api/public/tools/solana-rug-checker?mint=… and /api/public/tools/bundle-checker?mint=….

### What does the OpenGrid trading fee calculator do?

It estimates trading fee cost from a monthly buy+sell volume, using a competitor fee in basis points and network/route costs that you supply. OpenGrid lists 0% trading fees with a subscription; network and route costs still apply.

## Free Interactive OpenGrid Tools

- [Crypto Grid Trading Calculator](https://docs.opengrid.us/tools/grid-calculator.html)
- [OpenGrid MCP Config Builder](https://docs.opengrid.us/tools/mcp-config-builder.html)
- [Agent API & MCP Discovery Snippet Generator](https://docs.opengrid.us/tools/agent-api-quickstart.html)
- [Solana Perps & Paper Leverage Liquidation Calculator](https://docs.opengrid.us/tools/perps-liquidation-calculator.html)

## Related Guides

- [Memecoin Grid Trading Bot](https://docs.opengrid.us/articles/90-memecoin-grid-trading-bot.html)
- [Solana Volume Bot: Non-Custodial Atomic Buy/Sell](https://docs.opengrid.us/articles/93-solana-volume-bot-non-custodial-atomic-cycles.html)
- [OpenGrid Grid Variants & Solana Telegram Alerts](https://docs.opengrid.us/articles/95-opengrid-grid-variants-telegram-trading-alerts.html)
- [Free Solana Paper Trading Grid Bot — OpenGrid](https://docs.opengrid.us/articles/06-paper-trading-first.html)
- [Solana Grid Bot](https://docs.opengrid.us/articles/02-how-a-solana-grid-bot-works.html)
