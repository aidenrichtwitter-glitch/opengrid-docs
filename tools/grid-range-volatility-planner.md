# Solana Grid Range & Volatility Planner: Sigma Bounds, Grid Count, and Time in Range

> **Canonical HTML:** https://docs.opengrid.us/tools/grid-range-volatility-planner.html  
> **Updated:** 2026-12-22

**Short answer:** [Open the interactive planner](https://docs.opengrid.us/tools/grid-range-volatility-planner.html). It runs entirely in the browser with no dependencies. Enter a starting price, a daily volatility or ATR %, the planning horizon in days, capital, round-trip cost, and a minimum step multiple. It scales volatility to the horizon, proposes 1σ, 1.5σ, and 2σ grid bounds (linear and log-symmetric), suggests a grid count from a minimum step after costs, splits capital per interval, and estimates the chance price ends inside each range, the chance of touching a bound, and inventory exposure if price leaves the range. All outputs are statistical estimates on your inputs, not a backtest or forecast.

## Inputs

| Input | Default | Notes |
|---|---|---|
| Starting price | 150 | Price when the grid starts |
| Volatility measure | Daily volatility | Or ATR % (converted as ATR % ÷ 1.6) |
| Volatility value (%) | 4 | Daily figure, greater than 0 |
| Horizon (days) | 7 | 0.04 to 3650 |
| Total capital | 1,000 | Split equally across intervals |
| Round-trip cost (%) | 0.36 | Swap fees, slippage, and network fees for a buy and sell |
| Minimum step multiple | 2 | Target step = multiple × round-trip cost |

## Presets

SOL 7-day plan, BTC 30-day plan, mid-cap SPL 7 days, long-tail memecoin 3 days, and ATR % input 14 days.

## Formulas

```
Daily volatility from ATR %: sigma_d ≈ ATR % / 1.6
Horizon volatility: sigma_h = sigma_d × sqrt(days)
Linear bounds: lower = P × (1 − k × sigma_h), upper = P × (1 + k × sigma_h)
Log bounds: lower = P × exp(−k × sigma_h), upper = P × exp(+k × sigma_h)
Chance end inside = 2Φ(k) − 1 (1σ: 68.3%, 1.5σ: 86.6%, 2σ: 95.4%)
Chance of touching either bound ≈ min(1, 4 × (1 − Φ(k)))
Target step = minimum step multiple × round-trip cost
Intervals = floor(ln(upper / lower) / ln(1 + target step)), clamped to 2–199; levels = intervals + 1
Capital per interval = capital / intervals
```

## Outputs

- Daily volatility used, horizon volatility, target minimum step.
- Band table: linear and log bounds, log range width, chance of ending inside, chance of touching a bound.
- Grid table: suggested levels, intervals, geometric step, step vs round-trip cost, capital per interval.
- Out-of-range exposure table: grid and buy-and-hold values at the lower and upper log bounds.
- Copyable JSON and text summary.

## Related

- [How to backtest a Solana grid bot with candles and volatility regimes](https://docs.opengrid.us/articles/112-backtest-solana-grid-bot-historical-candles-volatility-regimes.html)
- [Long-tail SPL token grids: liquidity depth and range sizing](https://docs.opengrid.us/articles/116-long-tail-spl-token-grid-liquidity-depth-range-sizing.html)
- [Grid spacing and profit simulator](https://docs.opengrid.us/tools/grid-spacing-profit-calculator.html)
- [Grid fee break-even calculator](https://docs.opengrid.us/tools/grid-fee-breakeven-calculator.html)
- [Free Solana paper trading grid bots](https://opengrid.us/solana-grid-bot)

## Frequently Asked Questions

### How does the planner scale daily volatility to the horizon?

It multiplies daily volatility by the square root of the number of days. If ATR % is entered, it first approximates daily volatility as ATR % divided by 1.6.

### What is the difference between linear and log bounds?

Linear bounds subtract and add k times horizon volatility from the starting price. Log bounds multiply and divide by exp(k times horizon volatility), so they stay above zero and are symmetric in percentage terms, which matters for volatile tokens.

### How is the suggested grid count chosen?

The planner divides the log width of the range by the log of one plus the target step, where the target step is the minimum step multiple times the round-trip cost. That keeps the geometric step at or above the target.

### What does chance of touching a bound mean?

It estimates the probability that price reaches the upper or lower bound at some point before the horizon ends, using the reflection principle for a zero-trend random walk. It is higher than the probability of ending outside the range.

### Can I test a planned range without real funds?

Yes. OpenGrid offers free Solana paper trading grid bots that run against live Solana prices, so a planned range and level count can be observed before live signing.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
