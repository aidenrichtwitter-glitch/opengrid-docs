# Jupiter Perps Paper Trading: How to Practise Jupiter Perpetuals With Test Funds on Devnet

> **Canonical HTML:** https://docs.opengrid.us/articles/125-jupiter-perps-paper-trading-perpetuals-practice-devnet.html  
> **Updated:** 2026-12-22

**Short answer:** Jupiter perps paper trading means opening and closing simulated perpetual futures positions that follow Jupiter Perps mechanics, using test funds instead of real money. A useful paper setup marks positions to the live price, charges the same kinds of costs a live position pays (open and close fees, and hourly borrow fees), and shows the liquidation price before you confirm. It lets you practise leverage, liquidation distance, stop-loss and take-profit placement, and hold-time costs. Paper results are practice, not a prediction of live results. All numbers below are illustrative.

## 1. What paper trading perpetuals involves

A perpetual futures position has no expiry. You post collateral, choose leverage, and go long or short. Profit and loss depend on the price move multiplied by position size, and costs accrue while the position is open. Jupiter Perps differs from many order-book perpetual exchanges in one important way: instead of funding-rate payments between longs and shorts, traders pay an hourly **borrow fee** to the liquidity pool. See [Jupiter Perps borrow fees, funding, and liquidation mechanics](108-jupiter-perps-funding-borrow-fees-liquidation-devnet-paper-testing.html).

Paper trading perpetuals should therefore simulate at least:

| Element | Why it matters in practice |
|---|---|
| Mark price | PnL and liquidation depend on the price used to value the position |
| Position size and leverage | Size = collateral × leverage; leverage sets how close liquidation is |
| Open and close fees | Charged on position size, so they scale with leverage |
| Hourly borrow fee | Reduces remaining collateral over time and moves liquidation closer |
| Liquidation price | The price at which losses and costs consume the margin |
| Take-profit and stop-loss | Define exits before the position is opened |
| Long and short | Shorts need the same calculations mirrored |

## 2. Core formulas

<div class="formula">Position size = collateral × leverage<br>Quantity = position size ÷ entry price<br>Open fee = position size × open fee rate<br>Effective leverage = position size ÷ (collateral − open fee)<br>Long liquidation ≈ entry × (1 − 1 ÷ effective leverage + maintenance margin rate)<br>Short liquidation ≈ entry × (1 + 1 ÷ effective leverage − maintenance margin rate)<br>Borrow cost = position size × hourly borrow rate × hours held<br>Long PnL = quantity × (exit − entry);  Short PnL = quantity × (entry − exit)</div>

These are simplified educational formulas. The liquidation estimate ignores borrow accrued after opening; over time, borrow reduces remaining collateral and moves liquidation closer to the current price.

### Worked example: a 10x SOL long (illustrative)

- Collateral 100 test USDC, leverage 10x, entry 150.
- Position size = 100 × 10 = 1,000 USDC. Quantity = 1,000 ÷ 150 ≈ 6.667 SOL.
- Open fee at an assumed 0.06% = 1,000 × 0.0006 = 0.60 USDC.
- Effective leverage = 1,000 ÷ (100 − 0.60) ≈ 10.06x.
- With an assumed maintenance margin rate of 0.2%, long liquidation ≈ 150 × (1 − 1 ÷ 10.06 + 0.002) ≈ 135.39, about 9.7% below entry.
- Borrow at an assumed 0.001% per hour for 24 hours = 1,000 × 0.00001 × 24 = 0.24 USDC.
- If SOL rises to 156, price PnL ≈ 6.667 × 6 ≈ 40 USDC, before close fee and borrow.

Change leverage to 50x with the same collateral: position size 5,000, effective leverage about 51.5x, and liquidation ≈ 150 × (1 − 1 ÷ 51.5 + 0.002) ≈ 147.39, only about 1.7% below entry. The [Jupiter perps paper position and liquidation simulator](../tools/jupiter-perps-paper-position-simulator.html) runs these calculations for any inputs, entirely in the browser.

## 3. A practice plan for Jupiter perps paper trading

1. **Start with low leverage.** Open 2x to 5x positions and note how far the liquidation price sits from entry.
2. **Record the quote before opening.** Write down size, liquidation price, open fee, and borrow per hour, then compare with the result after closing.
3. **Place take-profit and stop-loss brackets.** Check that the stop-loss is well inside the liquidation price, allowing for slippage in fast markets.
4. **Test both directions.** Open shorts as well as longs to see mirrored liquidation prices.
5. **Hold positions over time.** Compare borrow cost after a few hours and after a few days, especially at high leverage.
6. **Raise leverage deliberately.** Try higher leverage only to observe how liquidation distance shrinks, not to chase results.
7. **Keep a journal.** Log entry, exit, leverage, fees, borrow, and the reason for each trade.

## 4. What paper trading does not reproduce

- Live execution can differ in fill price, fees at the moment of the trade, and transaction landing.
- Market conditions change; a strategy that behaved well in one period may not in another.
- Emotional pressure with real money is absent on paper.

For the differences between simulated and live fills in general, see [paper trading vs live execution](118-solana-paper-trading-vs-live-execution-slippage-latency-fill-gaps.html), and for a direct comparison of paper and live perpetuals, see [Jupiter Perps paper trading vs live perps](103-jupiter-perps-paper-trading-vs-live-perps-guide.html).

## 5. Where to practise Jupiter perps paper trading

OpenGrid offers free Solana Paper Leverage, a paper leverage system reverse-engineered from Jupiter Perps on Solana devnet. It supports SOL, ETH, and BTC longs and shorts up to 500x, positions are marked to the live price and use Jupiter's fee schedule on devnet, and a daily devnet faucet provides up to 10,000 test USDC or 100 test SOL. The quote preview shows size, liquidation price, open fee, borrow per hour, and leverage after fee, and take-profit/stop-loss brackets are supported. It is available at [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage).

AI agents can drive paper leverage through the Agent API with a `write:paper` key, using endpoints such as `/api/agent/devnet-perps/quote`, `/open`, `/close`, and `/positions`; details are in [free Solana paper leverage](92-free-solana-paper-leverage-jupiter-perps-devnet.html).

To check PnL on real Jupiter Perps positions by wallet, the unofficial read-only [Jupiter Perps PnL Checker](https://aidenrichtwitter-glitch.github.io/jup-perps-pnl/) built by OpenGrid is available.

## 6. Automating paper perpetuals: a paper trading bot

A Jupiter perpetuals paper trading bot applies rules instead of manual clicks: for example, open a position when a condition is met, attach brackets, and close on exit rules. The same discipline applies as for manual practice: log every decision, include fees and borrow, and compare planned liquidation distance with actual outcomes. Paper leverage grids apply grid-style rungs to devnet paper leverage positions.

## Related references

- [Free Solana paper leverage: Jupiter Perps devnet](92-free-solana-paper-leverage-jupiter-perps-devnet.html)
- [Jupiter Perps devnet simulator: setup and exercises](126-jupiter-perps-devnet-simulator-setup-test-funds-exercises.html)
- [Jupiter perps paper position and liquidation simulator](../tools/jupiter-perps-paper-position-simulator.html)
- [Perps borrow rate and hold-time cost simulator](../tools/perps-funding-borrow-simulator.html)
- [Solana perps and paper leverage liquidation calculator](../tools/perps-liquidation-calculator.html)
- [High-leverage perps in choppy markets](114-high-leverage-perps-choppy-markets-borrow-fees-liquidation.html)

## Frequently Asked Questions

### Is there a way to paper trade Jupiter perps?

Yes. A Jupiter perps paper trading setup simulates perpetual positions with test funds. OpenGrid offers free Solana Paper Leverage, reverse-engineered from Jupiter Perps on Solana devnet, for SOL, ETH, and BTC up to 500x.

### What test funds can I use for Jupiter perps paper trading on OpenGrid?

OpenGrid's daily devnet faucet provides up to 10,000 test USDC or 100 test SOL per day.

### How is the liquidation price of a leveraged position estimated?

A simplified estimate is entry × (1 − 1 ÷ effective leverage + maintenance margin rate) for a long, and entry × (1 + 1 ÷ effective leverage − maintenance margin rate) for a short, where effective leverage accounts for the open fee.

### Why do borrow fees matter for paper perpetuals?

Borrow fees accrue on position size every hour, so at high leverage they consume collateral faster relative to margin and move the liquidation price closer over time.

### Can a bot paper trade Jupiter perpetuals?

Yes. Rules-based paper trading can open, bracket, and close simulated positions. On OpenGrid, agents can use the Agent API paper leverage endpoints with a write:paper key, and paper leverage grids apply grid-style rungs to devnet positions.

### Does paper trading predict live results?

No. Paper trading is practice. Live fills, fees, and market conditions can differ, and nothing here is a performance claim.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
