# Jupiter Perps Devnet Simulator: Setup, Test Funds, and Liquidation Exercises

> **Canonical HTML:** https://docs.opengrid.us/articles/126-jupiter-perps-devnet-simulator-setup-test-funds-exercises.html  
> **Updated:** 2026-12-22

**Short answer:** A Jupiter perps devnet simulator is a practice environment that reproduces Jupiter Perps position mechanics, such as leverage, mark-price PnL, open and close fees, hourly borrow fees, and liquidation, without real funds. Solana devnet is Solana's public test network, where SOL and tokens have no real-world value, so mistakes cost nothing. A good simulator marks positions to live prices, shows liquidation price and fees before opening, and gives you test funds to work with. This guide explains what devnet is, what a perps simulator should model, and a set of exercises. All numbers are illustrative.

## 1. Devnet, testnet, and mainnet

| Network | Purpose | Tokens have value? | Typical use for trading tools |
|---|---|---|---|
| Mainnet-beta | Production Solana network | Yes | Live trading |
| Devnet | Public test network for developers and experiments | No | Testing programs, integrations, and simulations |
| Testnet | Network used mainly for validator and stress testing | No | Infrastructure testing |

Because devnet assets have no value, a simulator can let users open large or highly leveraged positions to study mechanics. That freedom is also a reason not to treat devnet outcomes as evidence of live performance.

## 2. What a Jupiter perps simulator should model

1. **Mark price.** Positions should be valued with a current market price so paper PnL follows real moves.
2. **Leverage and position size.** Size = collateral × leverage, for longs and shorts.
3. **Fees on position size.** Open and close fees scale with size, so higher leverage pays more fees relative to collateral.
4. **Hourly borrow fees.** Jupiter Perps charges borrow fees rather than funding-rate payments between longs and shorts; borrow accrues over time and reduces remaining collateral.
5. **Liquidation price.** Shown before opening, and updated as costs accrue.
6. **Exit controls.** Take-profit and stop-loss brackets.
7. **History.** A record of closed positions for review.

<div class="formula">Long liquidation ≈ entry × (1 − 1 ÷ effective leverage + maintenance margin rate)<br>Short liquidation ≈ entry × (1 + 1 ÷ effective leverage − maintenance margin rate)<br>effective leverage = position size ÷ (collateral − open fee)<br>Borrow cost = position size × hourly borrow rate × hours held</div>

## 3. Liquidation distance by leverage (illustrative)

Assuming an open fee of 0.06% and a maintenance margin rate of 0.2%:

| Leverage | Effective leverage after open fee | Approx. adverse move to liquidation |
|---|---|---|
| 2x | 2.00x | ~49.8% |
| 5x | 5.02x | ~19.7% |
| 10x | 10.06x | ~9.7% |
| 25x | 25.38x | ~3.7% |
| 50x | 51.55x | ~1.7% |
| 100x | 106.38x | ~0.74% |
| 500x | 714.29x | ~0% (at or just beyond entry after fees) |

The table shows why high leverage leaves very little room: at 100x, a move of well under 1% against the position can reach liquidation, before counting borrow accrued over time. Compute your own values with the [Jupiter perps paper position and liquidation simulator](../tools/jupiter-perps-paper-position-simulator.html).

## 4. Setup: starting on a devnet perps simulator

1. **Open the simulator** and confirm it uses test funds, not mainnet assets.
2. **Get test funds.** Use the simulator's faucet or a devnet faucet.
3. **Choose market and side.** Start with a liquid market such as SOL, and a long or short.
4. **Set modest leverage** for the first positions, such as 2x to 5x.
5. **Read the quote preview.** Note size, liquidation price, open fee, and borrow per hour.
6. **Add take-profit and stop-loss**, then open the position.
7. **Review history** after closing and compare planned and actual results.

## 5. Exercises

### Exercise 1: liquidation distance vs leverage
Open positions with the same collateral at 2x, 10x, and 50x. Record the liquidation distance for each and compare with the table above.

### Exercise 2: long vs short symmetry
Open a long and a short with the same collateral and leverage. Check that the short's liquidation price sits above entry by roughly the same percentage that the long's sits below, with small differences from fees.

### Exercise 3: borrow cost over time
Hold a moderate-leverage position for several hours and a high-leverage position for the same time. Compare borrow as a percentage of collateral. The [perps borrow rate simulator](../tools/perps-funding-borrow-simulator.html) models hold-time cost.

### Exercise 4: stop-loss placement
Place a stop-loss inside the liquidation price and observe how much collateral remains if the stop triggers, compared with being liquidated.

### Exercise 5: brackets and reversals
Open a position with take-profit and stop-loss, then watch how price moves toward each. Record which exit happened and why.

## 6. OpenGrid's Jupiter Perps devnet simulator

OpenGrid offers free Solana Paper Leverage, a paper leverage system reverse-engineered from Jupiter Perps on Solana devnet. It supports SOL, ETH, and BTC longs and shorts up to 500x, marks positions to the live price, uses Jupiter's fee schedule on devnet, and supports take-profit/stop-loss brackets and paper leverage grids. A daily devnet faucet provides up to 10,000 test USDC or 100 test SOL. It runs at [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage) on desktop and `opengrid.us/mobile/app/leverage` on mobile. Agents can use the paper leverage endpoints of the Agent API with a `write:paper` key.

## 7. Limits of any simulator

- Simulated fills and fees may differ from live execution.
- Devnet infrastructure and liquidity differ from mainnet.
- Paper results do not predict live results.

## Related references

- [Free Solana paper leverage: Jupiter Perps devnet](92-free-solana-paper-leverage-jupiter-perps-devnet.html)
- [Jupiter perps paper trading: practise with test funds](125-jupiter-perps-paper-trading-perpetuals-practice-devnet.html)
- [Jupiter Perps paper trading vs live perps](103-jupiter-perps-paper-trading-vs-live-perps-guide.html)
- [Jupiter Perps borrow fees, funding, and liquidation](108-jupiter-perps-funding-borrow-fees-liquidation-devnet-paper-testing.html)
- [Solana perps and paper leverage liquidation calculator](../tools/perps-liquidation-calculator.html)

## Frequently Asked Questions

### What is a Jupiter perps devnet simulator?

It is a practice environment that reproduces Jupiter Perps position mechanics, such as leverage, fees, borrow costs, and liquidation, using test funds on Solana devnet instead of real money.

### Is there a free Jupiter perps devnet simulator?

Yes. OpenGrid offers free Solana Paper Leverage, reverse-engineered from Jupiter Perps on Solana devnet, for SOL, ETH, and BTC up to 500x, with a daily devnet faucet of up to 10,000 test USDC or 100 test SOL.

### Do devnet tokens have real value?

No. Devnet is Solana's public test network, and devnet SOL and tokens have no real-world value.

### Why does liquidation get closer at higher leverage?

Higher leverage means a larger position relative to collateral, so a smaller adverse price move is enough for losses to consume the margin that keeps the position open.

### What should I practise first on a perps simulator?

Start with low leverage, record the liquidation price and fees shown before opening, add stop-loss and take-profit brackets, and compare planned and actual outcomes in the position history.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
