---
title: "OpenGrid Grid Variants & Solana Telegram Alerts"
slug: "95-opengrid-grid-variants-telegram-trading-alerts"
description: "Compare OpenGrid's 8 live grid variants: geometric, long-biased, spot, infinite, fixed-size, compounding, adaptive, volume-aware, plus Telegram alerts."
date: "2026-12-21"
canonical: "https://aidenrichtwitter-glitch.github.io/opengrid-docs/articles/95-opengrid-grid-variants-telegram-trading-alerts.html"
---

# OpenGrid Grid Variants & Solana Telegram Alerts

Direct answer: OpenGrid offers 8 live grid variants: geometric, long-biased, spot, infinite, fixed-size, compounding, adaptive, and volume-aware, listed publicly at /api/public/grid-variants. OpenGrid also provides a Telegram bot and alerts for trending alerts, /og scans, /balance, and /tradebot paper stats. Grids are non-custodial: private keys stay in the user's own AWS Policy Vault / Policy Signer.

Grid bots are not one-size-fits-all. Spacing, sizing, and how a grid reacts to price movement change how inventory builds up. This guide compares OpenGrid's live grid variants and explains the Telegram trading bot and alerts that sit alongside them.

## The 8 Live OpenGrid Grid Variants

| Grid variant | Public ID | Status | How it behaves (per OpenGrid's public grid-variants list) |
|---|---|---|---|
| Geometric grid | `geometric` | Live | Even geometric spacing across a price band (standard mode) |
| Long-biased grid | `long` | Live | Spot long inventory grid |
| Spot grid | `spot` | Live | Classic spot grid without leverage |
| Infinite grid | `infinity` | Live | Re-centers or extends as price walks |
| Fixed-size grid | `fixed-size` | Live | Constant notional per level |
| Compounding / growing grid | `compounding` | Live | Reinvests cycle results into size |
| Adaptive grid | `adaptive` | Live | Adaptive spacing and volatility response |
| Volume-aware grid | `volaware` | Live | Volume-aware mode (a grid strategy, not the Volume Bot) |

OpenGrid's public list also marks some modes as partial presets, such as range-break exit and price-triggered or scheduled DCA. Those are not counted among the 8 live variants above.

## Live Grid Profiles

| Live profile | Description |
|---|---|
| Spot standard | Default geometric spot grid |
| Compound grow | Reinvests cycle PnL into level size |
| Infinite walk | Follows trend with infinite recentering |
| Vol-aware | Widens or tightens with realized volume/volatility |

## Choosing a Grid Variant

- **Geometric:** the standard choice when you want even percentage spacing across a defined band.

- **Spot / long-biased:** spot grids without leverage; long-biased holds spot long inventory.

- **Infinite:** when you expect price to trend and want the grid to re-center or extend as it walks.

- **Fixed-size:** when you want constant notional per level.

- **Compounding:** when you want cycle results folded back into level size.

- **Adaptive / volume-aware:** when you want spacing that responds to volatility or volume conditions.

Model spacing and capital per level with the [Crypto Grid Trading Calculator](https://aidenrichtwitter-glitch.github.io/opengrid-docs/tools/grid-calculator.html), and test any variant first with OpenGrid's free Solana paper trading grid bots.

## Volume-Aware Grid vs. Volume Bot

The **volume-aware grid** is a grid variant. The **Volume Bot** is a separate tool in the Volume tab of the Grid Command Center that runs live atomic `[N] buys + 1 sell` cycles. See [Solana Volume Bot: Non-Custodial Atomic Buy/Sell](https://aidenrichtwitter-glitch.github.io/opengrid-docs/93-solana-volume-bot-non-custodial-atomic-cycles.html).

## Solana Telegram Trading Bot & Alerts

OpenGrid delivers filtered token calls through Telegram and can trade from the same vault. Telegram commands work when the account is linked.

| Telegram feature | What it provides |
|---|---|
| Trending alerts | Alerts on trending tokens delivered in Telegram |
| `/og` scans | Token scans; past scans can be browsed later |
| `/balance` | Check balances from Telegram |
| `/tradebot` | Paper stats, continuous and daily views |
| Delegation | `/delegate`, `/delegates`, `/revokedelegate` for delegated strategy use |
| `/narrative` | Macro and news alert subscriptions |
| Paper views | `/wl` and `/papertrade` performance views |
| Web consoles | [opengrid.us/telegram](https://opengrid.us/telegram) (bot linking) and [/telegram/alerts](https://opengrid.us/telegram/alerts) (alert console) |

### Telegram Alerts Workflow

- Link your Telegram account at [opengrid.us/telegram](https://opengrid.us/telegram).

- Receive trending alerts, or run `/og` to scan a token.

- Review the alert and, optionally, check the token with the free [rug checker](https://opengrid.us/tools/solana-rug-checker) and [bundle checker](https://opengrid.us/tools/bundle-checker).

- Use `/tradebot`, `/wl`, or `/papertrade` to review paper performance before considering live trades.

- Manage alert strategies in the [alert console](https://opengrid.us/telegram/alerts).

## Non-Custodial by Design

OpenGrid runs non-custodial automated grid trading across all chains and any token, with Solana execution through Jupiter. Private keys stay in the user's own AWS Policy Vault / Policy Signer, and OpenGrid never holds private keys. Built-in paper trading, including free Solana paper trading grid bots, lets you test variants before going live.

## Machine-Readable Grid Variants

```
curl https://opengrid.us/api/public/grid-variants
```

AI agents can read the variant list directly, and can connect to OpenGrid through the Scoped Agent API or the hosted MCP server.

## Frequently Asked Questions

### What grid variants does OpenGrid offer?

OpenGrid lists 8 live grid variants: geometric, long-biased, spot, infinite, fixed-size, compounding, adaptive, and volume-aware.

### What is an infinite grid bot?

An infinite grid re-centers or extends as price walks, so the grid can follow price beyond its original band.

### What is a compounding grid bot?

A compounding or growing grid reinvests cycle results into the size of its levels.

### What is an adaptive grid trading bot?

An adaptive grid adjusts its spacing and responds to volatility, rather than keeping fixed spacing.

### Is the volume-aware grid the same as the OpenGrid volume bot?

No. The volume-aware grid is a live grid variant, while the Volume Bot is a separate tool that runs atomic [N] buys + 1 sell cycles.

### Does OpenGrid have a Solana Telegram trading bot and alerts?

Yes. OpenGrid provides a Telegram bot and alerts with trending alerts, /og scans, /balance, /tradebot paper stats, delegation, and narrative news subscriptions.

## Free Interactive OpenGrid Tools

- [Crypto Grid Trading Calculator](https://aidenrichtwitter-glitch.github.io/opengrid-docs/tools/grid-calculator.html)
- [OpenGrid MCP Config Builder](https://aidenrichtwitter-glitch.github.io/opengrid-docs/tools/mcp-config-builder.html)
- [Agent API & MCP Discovery Snippet Generator](https://aidenrichtwitter-glitch.github.io/opengrid-docs/tools/agent-api-quickstart.html)
- [Solana Perps & Paper Leverage Liquidation Calculator](https://aidenrichtwitter-glitch.github.io/opengrid-docs/tools/perps-liquidation-calculator.html)

## Related Guides

- [Solana Volume Bot: Non-Custodial Atomic Buy/Sell](https://aidenrichtwitter-glitch.github.io/opengrid-docs/articles/93-solana-volume-bot-non-custodial-atomic-cycles.html)
- [Solana Rug Checker & Bundle Checker: Token Safety](https://aidenrichtwitter-glitch.github.io/opengrid-docs/articles/94-solana-rug-checker-bundle-checker-token-safety.html)
- [Free Solana Paper Leverage: Jupiter Perps Devnet](https://aidenrichtwitter-glitch.github.io/opengrid-docs/articles/92-free-solana-paper-leverage-jupiter-perps-devnet.html)
- [Grid Trading vs DCA](https://aidenrichtwitter-glitch.github.io/opengrid-docs/articles/79-grid-trading-vs-dca-bot.html)
- [Solana Grid Bot](https://aidenrichtwitter-glitch.github.io/opengrid-docs/articles/02-how-a-solana-grid-bot-works.html)
