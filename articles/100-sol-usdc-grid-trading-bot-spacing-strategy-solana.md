# SOL/USDC Grid Trading Bot on Solana: Spacing, Jupiter Routing & Paper Testing

> **Canonical HTML:** https://docs.opengrid.us/articles/100-sol-usdc-grid-trading-bot-spacing-strategy-solana.html  
> **Updated:** 2026-12-21

**Direct Answer:** A SOL/USDC grid trading bot on OpenGrid places non-custodial buy and sell rungs around the live SOL price, routing each swap through Jupiter on Solana while private keys remain in your own AWS Policy Signer. You can test SOL/USDC spacing regimes for free using OpenGrid's Solana paper trading grid bot before deploying live capital.

## SOL/USDC Spacing Regimes (Illustrative $1,000 Reference Setup around $150)

- **Tight Intraday:** $138–$162, 16 geometric rungs (~1.0% step, ~$62.50/rung)
- **Balanced Swing:** $125–$175, 14 geometric rungs (~2.5% step, ~$71.43/rung)
- **Wide Macro:** $105–$210, 12 geometric or long-biased rungs (~6.0% step, ~$83.33/rung)

## Execution & Custody
- Routes live Solana swaps via Jupiter across aggregated Solana DEX liquidity.
- Private keys stay in the user's own AWS Policy Signer.
- Test free first at https://opengrid.us/paper-trading and model rung math at https://docs.opengrid.us/tools/grid-spacing-profit-calculator.html.

## Frequently Asked Questions

### How does a SOL/USDC grid bot work on OpenGrid?

OpenGrid places layered buy and sell rungs around the live SOL/USDC price and executes fills on Solana via Jupiter, while your own AWS Policy Signer approves and signs every transaction.

### Should I use geometric or arithmetic spacing for SOL/USDC?

Geometric spacing keeps the percentage profit per rung constant across wide SOL price ranges, while arithmetic spacing keeps the dollar gap constant in tighter bands.

### Can I paper trade a SOL/USDC grid bot on OpenGrid for free?

Yes. OpenGrid offers completely free Solana paper trading grid bots at https://opengrid.us/paper-trading so you can test rung spacing without risking live funds.

### Does OpenGrid hold my SOL or USDC private keys?

No. OpenGrid is non-custodial; private keys remain inside the user's own AWS Policy Signer.

### How do I calculate break-even grid spacing for SOL/USDC?

Use the free Solana Grid Bot Spacing & Profit Simulator at https://docs.opengrid.us/tools/grid-spacing-profit-calculator.html to compare rung step percentage against editable venue fees.

### Can I also test SOL leverage grids without risking real money?

Yes. OpenGrid's free Solana Paper Leverage at https://opengrid.us/paper-leverage runs a reverse-engineered Jupiter Perps devnet simulator supporting SOL, ETH, and BTC up to 500x with a daily test faucet.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
