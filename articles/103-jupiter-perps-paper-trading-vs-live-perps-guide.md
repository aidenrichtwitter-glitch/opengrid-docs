# Jupiter Perps Paper Trading vs Live Perps: Devnet Simulator, Fees & Liquidation Math

> **Canonical HTML:** https://docs.opengrid.us/articles/103-jupiter-perps-paper-trading-vs-live-perps-guide.html  
> **Updated:** 2026-12-21

**Direct Answer:** OpenGrid's free Solana Paper Leverage is a reverse-engineered Jupiter Perps simulator on Solana devnet supporting SOL, ETH, and BTC longs and shorts up to 500x using a daily faucet (10,000 test USDC or 100 test SOL). Unlike live mainnet perps, there is zero real-money risk while positions still mark to live prices and apply Jupiter's fee schedule.

## OpenGrid Free Jupiter Perps Paper Trading vs Live Mainnet Perps

- **Cost:** Completely free on Solana devnet with a daily faucet of 10,000 test USDC or 100 test SOL.
- **Markets & Leverage:** SOL, ETH, and BTC longs and shorts up to 500x.
- **Realism:** Reverse-engineered from Jupiter Perps, marked to live prices with Jupiter's fee schedule, open fee, borrow per hour, and effective leverage after fee.
- **Automation:** Supports paper leverage grids and Agent API endpoints (`/api/agent/devnet-perps`, `/api/agent/paper/perp-grids` with `dryRun`).
- **Tools:** Try it at https://opengrid.us/paper-leverage and estimate liquidation prices at https://docs.opengrid.us/tools/perps-liquidation-calculator.html.

## Frequently Asked Questions

### Is there a free Jupiter Perps paper trading simulator?

Yes. OpenGrid offers completely free Solana paper leverage trading reverse-engineered from Jupiter Perps on Solana devnet at https://opengrid.us/paper-leverage.

### How much test USDC or test SOL can I claim per day?

The daily devnet faucet provides up to 10,000 test USDC or 100 test SOL per day.

### Which markets and leverage levels are supported in OpenGrid paper leverage?

SOL, ETH, and BTC long and short positions up to 500x leverage.

### Why is effective leverage higher than the leverage slider I picked?

The open fee is deducted from your initial collateral, leaving slightly less effective margin behind the same notional position size.

### Can AI agents automate paper leverage trades and check liquidation distance?

Yes. With a write:paper Agent API key, agents can call /api/agent/devnet-perps endpoints and /api/agent/paper/perp-grids with dryRun to inspect liquidation distance before opening.

### How is OpenGrid paper leverage different from live Jupiter Perps?

OpenGrid paper leverage runs on Solana devnet with free faucet funds so zero real money is at risk, while marking positions to live prices and applying Jupiter's fee schedule.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
