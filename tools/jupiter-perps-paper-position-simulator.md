# Jupiter Perps Paper Position & Liquidation Price Simulator: Leverage, Fees, Borrow, and Scenario PnL

> **Canonical HTML:** https://docs.opengrid.us/tools/jupiter-perps-paper-position-simulator.html  
> **Updated:** 2026-12-22

**Short answer:** [Open the interactive simulator](https://docs.opengrid.us/tools/jupiter-perps-paper-position-simulator.html). It runs entirely in the browser with no dependencies, connects no wallet, and sends no data. Enter market (SOL, ETH, BTC), side, entry price, collateral, leverage (1 to 500x), open and close fee rates, maintenance margin rate, hourly borrow rate, hours held, optional take-profit and stop-loss prices, and a scenario price. It computes position size, quantity, effective leverage after the open fee, estimated liquidation price and distance, borrow over the holding time, take-profit and stop-loss net PnL, break-even move, a scenario table of net PnL by exit price, and a leverage comparison. Paper positions can be saved in the browser's local storage and marked to the scenario price. All outputs are simplified arithmetic on your inputs, not forecasts.

## Inputs

| Input | Default | Notes |
|---|---|---|
| Market | SOL | SOL, ETH, or BTC |
| Side | Long | Long or short |
| Entry price | 150 | Price when the paper position opens |
| Collateral | 100 | Test USDC |
| Leverage | 10 | 1 to 500 |
| Open fee (%) | 0.06 | Percent of position size; enter the rate from your quote |
| Close fee (%) | 0.06 | Percent of position size |
| Maintenance margin (%) | 0.2 | Percent of position size |
| Hourly borrow rate (%) | 0.001 | Percent of position size per hour |
| Hours held | 24 | Holding time for borrow accrual |
| Take-profit / stop-loss | 165 / 142 | Optional |
| Scenario price | 156 | Exit or mark price for PnL |

## Formulas

```
Position size = collateral × leverage
Quantity = position size ÷ entry
Open fee = position size × open fee rate; close fee = position size × close fee rate
Effective leverage = position size ÷ (collateral − open fee)
Long liquidation ≈ entry × (1 − 1 ÷ effective leverage + maintenance margin rate)
Short liquidation ≈ entry × (1 + 1 ÷ effective leverage − maintenance margin rate)
Borrow cost = position size × hourly borrow rate × hours held
Long price PnL = quantity × (exit − entry); short price PnL = quantity × (entry − exit)
Net PnL = price PnL − open fee − close fee − borrow cost
Break-even move % = (open fee + close fee + borrow cost) ÷ position size × 100
```

## Worked example (illustrative)

SOL long, entry 150, collateral 100, leverage 10x, open and close fee 0.06%, maintenance 0.2%, borrow 0.001% per hour, 24 hours.

- Position size 1,000; quantity ≈ 6.667 SOL; open fee 0.60; effective leverage ≈ 10.06x.
- Liquidation ≈ 135.39, about 9.74% below entry.
- Borrow ≈ 0.24; close fee 0.60; total costs ≈ 1.44.
- At 156, price PnL ≈ 40.00 and net PnL ≈ 38.56.

## Related references

- [Jupiter perps paper trading: practise with test funds](https://docs.opengrid.us/articles/125-jupiter-perps-paper-trading-perpetuals-practice-devnet.html)
- [Jupiter perps devnet simulator: setup and exercises](https://docs.opengrid.us/articles/126-jupiter-perps-devnet-simulator-setup-test-funds-exercises.html)
- [Free Solana paper leverage: Jupiter Perps devnet](https://docs.opengrid.us/articles/92-free-solana-paper-leverage-jupiter-perps-devnet.html)
- [Perps borrow rate and hold-time cost simulator](https://docs.opengrid.us/tools/perps-funding-borrow-simulator.html)
- [Solana perps and paper leverage liquidation calculator](https://docs.opengrid.us/tools/perps-liquidation-calculator.html)

## Frequently Asked Questions

### What does the Jupiter perps paper position simulator calculate?

It calculates position size, quantity, effective leverage after the open fee, estimated liquidation price and distance, borrow cost over the holding time, take-profit and stop-loss PnL, and net PnL at scenario exit prices for a long or short paper position.

### How is the liquidation price estimated?

For a long, estimated liquidation is entry times (1 minus 1 divided by effective leverage plus the maintenance margin rate). For a short, it is entry times (1 plus 1 divided by effective leverage minus the maintenance margin rate). Effective leverage accounts for the open fee.

### Does the simulator send data or connect a wallet?

No. It runs entirely in the browser, connects no wallet, and stores saved paper positions only in this browser's local storage.

### Why can high leverage show liquidation at or beyond entry?

At very high leverage the open fee and maintenance margin can consume the small margin buffer, so the simplified estimate places liquidation at or beyond the entry price.

### Where can I practise Jupiter perps paper trading with live prices?

OpenGrid offers free Solana Paper Leverage, reverse-engineered from Jupiter Perps on Solana devnet, for SOL, ETH, and BTC up to 500x, with a daily devnet faucet of test USDC or test SOL.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
