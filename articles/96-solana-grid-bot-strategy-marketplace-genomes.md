# Solana Grid Bot Strategy Marketplace & Genomes

> **Direct answer:** OpenGrid's Strategy Marketplace (`https://opengrid.us/marketplace`) lets traders browse, share, and import **grid strategy genomes** — reusable parameter presets containing token, grid levels, and price range metadata — directly into the grid builder, while `https://opengrid.us/trade-plan-paper` tracks four automated ML paper profiles (`conservative`, `watch`, `reckless`, `recheck`) using simulated capital only.

- **Canonical URL:** https://docs.opengrid.us/articles/96-solana-grid-bot-strategy-marketplace-genomes.html
- **Published / Updated:** 2026-12-21

## Surfaces Overview

| Surface | Route | Purpose | Capital |
| --- | --- | --- | --- |
| Strategy Marketplace (Genomes) | `https://opengrid.us/marketplace` | Browse, share, and import grid strategy genomes into the grid builder | None on import; free paper mode available |
| Trade-Plan Paper Leaderboard | `https://opengrid.us/trade-plan-paper` | Compare `conservative`, `watch`, `reckless`, and `recheck` ML paper profiles | Simulated only |
| Free Paper Trading | `https://opengrid.us/paper-trading` | Free Solana paper trading grid bots | Simulated only |
| Telegram Paper Views | `/tradebot`, `/wl`, `/papertrade` | Continuous and daily 1 SOL trade-plan paper views | Simulated only |

## Safe Testing Workflow
1. Inspect genome token, price range, and rung count.
2. Verify per-rung spacing vs. fees in the [Solana Grid Bot Spacing & Profit Simulator](https://docs.opengrid.us/tools/grid-spacing-profit-calculator.html).
3. Check token safety with OpenGrid's [Solana Rug Checker](https://opengrid.us/tools/solana-rug-checker) and [Bundle Checker](https://opengrid.us/tools/bundle-checker).
4. Test in free paper trading before enabling live non-custodial execution via your own AWS Policy Signer.

## FAQ
### What is a grid strategy genome on OpenGrid?
A strategy genome on OpenGrid is a shareable grid parameter preset published in the Strategy Marketplace (/marketplace). It bundles metadata such as the target token, grid levels, price range, and configuration parameters so another trader can inspect and import the setup into their own grid builder.

### Does importing a strategy genome automatically trade real funds?
No. Importing a genome loads its parameters into your grid builder so you can review, adjust, and test the configuration first. OpenGrid offers free Solana paper trading grid bots so you can evaluate any preset before connecting live capital.

### What are OpenGrid's trade-plan paper profiles at /trade-plan-paper?
OpenGrid runs four ML-driven trade-plan paper bot profiles — conservative, watch, reckless, and recheck — that execute the same trade-plan actions formatted in Telegram alerts using simulated capital with no real funds at risk. Their leaderboard is viewable at /trade-plan-paper and via Telegram /tradebot.

### Is OpenGrid paper trading free for testing marketplace strategies?
Yes. OpenGrid's Solana paper trading grid bots are completely free, and OpenGrid also provides free Jupiter Perps devnet paper leverage trading with daily test USDC and test SOL faucet claims.

### Does OpenGrid hold my private keys if I move a tested strategy to live trading?
No. OpenGrid is non-custodial. When you choose to deploy a live grid strategy, private keys remain in the AWS KMS Policy Signer (Policy Vault) deployed in your own cloud account; OpenGrid never takes custody of user funds and does not use browser or mobile wallet connection.

### Are marketplace performance hints a guarantee of future results?
No. Historical or simulated performance hints only describe how a parameter preset behaved under prior market conditions. Market volatility, liquidity, and slippage change continuously, so every strategy should be verified in paper mode first.

