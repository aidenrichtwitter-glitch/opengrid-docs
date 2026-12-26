# Crypto Grid Capital & Stop-Loss Sizing Calculator: Risk Budget, Per-Level Size, and Drawdown

> **Canonical HTML:** https://docs.opengrid.us/tools/grid-position-sizing-calculator.html  
> **Updated:** 2026-12-22

**Short answer:** [Open the interactive calculator](https://docs.opengrid.us/tools/grid-position-sizing-calculator.html). It runs entirely in the browser with no dependencies. Enter total portfolio, max risk % per bot, grid spacing, lower and upper bounds, start price, stop-loss price (at or below the lower bound), grid levels, exit cost, and paper-test share. It models a spot grid that fills its buy levels down to the lower bound and is closed at the stop, then computes the worst-case loss fraction, the maximum safe bot allocation within the risk budget, per-level order size, worst-case drawdown, and a smaller paper-test size. All outputs are arithmetic on your inputs, not forecasts.

## Inputs

| Input | Default | Notes |
|---|---|---|
| Total portfolio | 10,000 | Quote |
| Max risk per bot (%) | 2 | Largest portfolio loss accepted if the stop is hit |
| Grid spacing | Arithmetic | Or geometric |
| Lower bound | 130 | Bottom of range |
| Upper bound | 170 | Top of range |
| Start price | 150 | Between bounds |
| Stop-loss price | 124 | At or below lower bound |
| Grid levels | 11 | 3 to 200 |
| Exit cost at stop (%) | 0.3 | Cost to close base at the stop |
| Paper-test share (%) | 10 | Share of max allocation to rehearse on paper |

## Presets

SOL/USDC arithmetic grid, SOL/USDC geometric grid, BTC/USDC wider stop, long-tail SPL token deep stop, and small portfolio with 1% risk.

## Formulas

```
Per-interval capital c = allocation / intervals
Buy levels = levels below start; sell levels = levels above start
Start quote = c x buy levels; start base = c x sell levels / start price
Base at lower bound = start base + sum over buy levels of c / level price
Value at stop = base at lower bound x stop x (1 - exit cost)
Loss fraction f = 1 - value at stop / allocation
Max bot allocation = min(portfolio, portfolio x max risk % / f)
Per-level order size = allocation / intervals
Paper-test allocation = allocation x paper-test share
```

## Outputs

- Risk budget, worst-case loss at stop (% of bot capital), max safe bot allocation, per-level order size, worst-case drawdown, paper-test allocation.
- Position breakdown at the max allocation.
- Value path at start, lower bound, and stop.
- Stop distance sensitivity table.
- Copyable JSON and text summary.

## Related

- [Stop-loss, take-profit, and trailing grid bounds](https://docs.opengrid.us/articles/123-grid-bot-stop-loss-take-profit-trailing-grid-bounds-breakouts.html)
- [Stablecoin and LST pair grid calculator](https://docs.opengrid.us/tools/correlated-pair-grid-calculator.html)
- [Solana grid range and volatility planner](https://docs.opengrid.us/tools/grid-range-volatility-planner.html)
- [Free Solana paper trading grid bots](https://opengrid.us/solana-grid-bot)

Beyond spot grids, OpenGrid offers completely free Solana paper leverage on a Jupiter Perps devnet simulator for SOL, ETH, and BTC, with a daily devnet faucet of test funds: [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage).

## Frequently Asked Questions

### How is the maximum safe bot allocation calculated?

The calculator finds the worst-case loss as a fraction of bot capital if the grid fills its buy levels down to the lower bound and is closed at the stop, including exit costs. It then divides the portfolio risk budget by that fraction and caps the result at the total portfolio.

### Why must the stop-loss be at or below the lower bound?

A stop inside the range would trigger while the grid is still active and only partly filled. Placing it at or below the lower bound models the common case of stopping after price leaves the range downward.

### How is the per-level order size computed?

The maximum bot allocation is divided equally across the grid intervals, where intervals equal levels minus one.

### Does the worst-case loss include fees?

It includes the exit cost entered for closing the base position at the stop. Fees paid on earlier grid fills are not included.

### Can I paper test the sized grid first?

Yes. OpenGrid offers free Solana paper trading grid bots that run against live Solana prices, so the range, levels, and sizing can be rehearsed before live signing.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
