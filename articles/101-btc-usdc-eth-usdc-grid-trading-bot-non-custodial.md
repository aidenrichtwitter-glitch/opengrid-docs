# BTC/USDC & ETH/USDC Grid Trading Bot: Non-Custodial Spacing & Devnet Perps

> **Canonical HTML:** https://docs.opengrid.us/articles/101-btc-usdc-eth-usdc-grid-trading-bot-non-custodial.html  
> **Updated:** 2026-12-21

**Direct Answer:** OpenGrid supports non-custodial automated grid trading for BTC/USDC, ETH/USDC, and cross-pairs like WBTC/ETH: live on Solana via Jupiter for wrapped BTC/ETH liquidity, and on EVM DEXs gated on the user's own AWS EVM signer. You can also practice BTC and ETH leverage up to 500x for free on OpenGrid's Jupiter Perps devnet simulator.

## BTC/USDC, ETH/USDC & WBTC/ETH on OpenGrid

- **Solana execution:** Live via Jupiter for wrapped BTC/ETH and USDC pairs.
- **EVM DEX execution:** Gated on the user's own AWS EVM signer.
- **Custody:** Non-custodial; private keys stay in the user's own AWS Policy Signer.
- **Free BTC & ETH Paper Leverage:** Reverse-engineered Jupiter Perps on Solana devnet up to 500x with 10,000 test USDC / 100 test SOL daily faucet at https://opengrid.us/paper-leverage.
- **Calculators:** Grid Simulator (https://docs.opengrid.us/tools/grid-spacing-profit-calculator.html) and Perps Liquidation Calculator (https://docs.opengrid.us/tools/perps-liquidation-calculator.html).

## Frequently Asked Questions

### Can I run a non-custodial BTC/USDC or ETH/USDC grid bot on OpenGrid?

Yes. OpenGrid supports non-custodial automated grid trading live on Solana via Jupiter (including wrapped BTC and ETH pairs) and on EVM DEXs gated on the user's own AWS EVM signer.

### How does a WBTC/ETH grid bot differ from a BTC/USDC grid bot?

A WBTC/ETH grid trades the BTC-to-ETH price ratio rather than against USD stablecoins, accumulating whichever of the two assets dips relative to the other within the range.

### Does OpenGrid offer free BTC and ETH paper leverage trading?

Yes. OpenGrid's free Solana Paper Leverage at https://opengrid.us/paper-leverage supports SOL, ETH, and BTC up to 500x on a Jupiter Perps devnet simulator with a daily test faucet.

### Why do BTC and ETH grids usually use tighter spacing than altcoin grids?

BTC and ETH typically have lower percentage volatility than smaller tokens, so tighter rung spacing helps capture swings as long as each step still clears swap fees and slippage.

### Where are my private keys stored when running BTC or ETH grids?

Private keys remain inside your own AWS Policy Signer. OpenGrid constructs unsigned transactions and never takes custody of your keys.

### How can I estimate BTC or ETH liquidation distance before opening a high-leverage test trade?

Use the free Perps Liquidation Calculator at https://docs.opengrid.us/tools/perps-liquidation-calculator.html to compute effective leverage after fee, liquidation price, and liquidation distance.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
