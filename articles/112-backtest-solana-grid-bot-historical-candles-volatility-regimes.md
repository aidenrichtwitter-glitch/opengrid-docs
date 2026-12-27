# How to Backtest a Solana Grid Bot with Candles and Volatility Regimes

> **Canonical HTML:** https://docs.opengrid.us/articles/112-backtest-solana-grid-bot-historical-candles-volatility-regimes.html  
> **Updated:** 2026-12-22

**Short answer:** A grid backtest replays historical candles through a simulated grid and records fills, fees, inventory, and the value of the grid at each step. Its usefulness depends less on the headline return and more on how the test was built: candle resolution and the assumed path inside each candle, fees and slippage on every fill, separation between the data used to pick parameters and the data used to judge them, and results split by market regime. A backtest is evidence about how a configuration behaved on past data, not a forecast. All numbers below are illustrative worked examples, not results from any live or paper strategy.

## 1. What a grid backtest measures

A spot grid places buy orders below the current price and sell orders above it. When price crosses a level, the order at that level fills, and the opposite order one step away becomes active. A backtest reproduces that process on historical prices and should report more than a single profit figure:

| Output | Why it matters |
|---|---|
| Completed round trips | Shows how often the grid actually cycled, which depends on spacing and volatility |
| Realized round-trip profit after costs | Shows whether spacing cleared swap fees, slippage, and network fees |
| Inventory at the end | Shows how much base the grid accumulated or sold |
| Mark-to-market grid value | Realized profit plus the current value of inventory |
| Comparison with buy-and-hold | Shows whether the grid beat simply holding the starting inventory |
| Time and share of bars outside the range | Shows how exposed the grid was to out-of-range moves |
| Maximum mark-to-market drawdown | Shows the worst point for capital during the test |

Realized round-trip profit alone can look good while the grid's total value trails holding, because inventory shift moves value against the grid when price trends.

## 2. Choosing and checking candle data

### Resolution

A candle records open, high, low, and close for a time window. Inside that window the order of the high and the low is unknown. With daily candles, a grid with 1% steps may have been crossed many times in one candle, and the backtest cannot see those crossings. With 1-minute candles, most crossings of a moderately spaced grid are visible, but the data is larger and small gaps between trades still hide some movement.

A practical rule: choose a resolution where the typical candle range (high minus low) is smaller than the grid step. If a typical candle spans several steps, the simulation has to guess how many levels were crossed and in what order.

### Data quality checks

- **Gaps:** missing candles around outages or low-activity periods. Decide whether to skip them or treat them as flat, and record the choice.
- **Outliers:** bad prints, such as a single wick far outside neighbouring prices, can trigger fills that never happened at an executable price.
- **Source consistency:** prices from a centralized exchange, a DEX pool, and an aggregator can differ. Use a source close to where the bot would execute.
- **Thin tokens:** for long-tail SPL tokens, candle prices may come from very small trades, so simulated fills can be optimistic.

## 3. The path inside a candle

Because the candle does not say whether the high or the low came first, a backtest needs a convention. Common choices:

| Convention | Assumed path | Bias |
|---|---|---|
| Open → low → high → close | Price fell first, then rose | Tends to favour grids, because it completes down-then-up round trips |
| Open → high → low → close | Price rose first, then fell | Also completes round trips, in the opposite order |
| Pick the path that is worse for the grid | Conservative | Understates results |
| Close-only | Ignores high and low | Understates fills when candles are wide relative to the step |

Report which convention was used. Running both ordered conventions and showing the range between them is more informative than a single number.

### Fill assumptions

- **Fill price:** assume the fill happens at the grid level, or at a worse price by the expected slippage.
- **Partial fills:** most simple backtests assume full fills. For large orders on thin pools, this overstates results.
- **Order type:** a grid that swaps when price crosses a level behaves like a market order triggered by price, so it pays taker-style swap fees and price impact rather than resting as a limit order.

## 4. Costs on every fill

Apply costs to each simulated fill, not only to completed round trips:

```
cost per fill = fill value × (swap fee % + slippage %) ÷ 100 + base fee + priority fee
```

Illustrative example: fill value $50, swap fee 0.10%, slippage 0.05%, base fee 0.000005 SOL, priority fee 0.0001 SOL, SOL at $150.

```
percentage cost = 50 × 0.0015 = $0.075
network cost = (0.000005 + 0.0001) × 150 = $0.01575
cost per fill = $0.09075, or about 0.1815% of fill value
```

A round trip pays this twice, so the step has to exceed roughly 0.363% before it clears costs at these inputs. The [grid fee break-even calculator](../tools/grid-fee-breakeven-calculator.html) works through this for arithmetic and geometric grids.

## 5. Setting the range and spacing from volatility

### ATR and realized volatility

Two common volatility measures:

```
True range = max(high − low, |high − previous close|, |low − previous close|)
ATR(n) = average true range over n periods
ATR % = ATR ÷ close × 100

Realized daily volatility = standard deviation of daily log returns × 100
```

ATR % measures the typical bar range; realized volatility measures the dispersion of closes. They are related but not equal, so state which one a range rule uses.

### Range from volatility and horizon

If volatility scales roughly with the square root of time, the expected move over a horizon of D days is about:

```
horizon volatility (%) = daily volatility (%) × √D
```

A range of ±k horizon volatilities around the starting price covers a wider band for longer horizons and more volatile tokens. The [grid range and volatility planner](../tools/grid-range-volatility-planner.html) computes 1σ, 1.5σ, and 2σ bounds, a suggested grid count, and capital per level from these inputs.

### Spacing

- Too narrow: many fills, but each round trip may not clear costs.
- Too wide: few fills, so the grid spends long periods idle.
- Geometric spacing keeps the percentage step constant across the range, which matters for volatile tokens.

## 6. Splitting results by volatility regime

A single backtest over a long period mixes very different conditions. Splitting the test into regimes shows where a configuration works and where it does not.

| Regime | How to label it (example rule) | What a grid tends to experience |
|---|---|---|
| Low-volatility range | ATR % in the bottom third of the sample, price inside range | Few fills; costs matter less because there are fewer trades, but idle capital earns nothing from cycling |
| High-volatility range | ATR % in the top third, price mostly inside range | Many round trips; fees and slippage accumulate |
| Uptrend | Close ends well above the start, higher highs | Grid sells base on the way up and may end holding mostly quote, trailing hold |
| Downtrend | Close ends well below the start, lower lows | Grid buys base on the way down and may end holding mostly base below the range |
| Breakout or crash | Large single-direction move beyond the range | Grid goes fully to one side and stops cycling |

Example labelling: compute a 14-period ATR %, rank periods, and mark trend periods where the absolute price change over the window exceeds two horizon volatilities. The thresholds are choices; write them down so the test can be repeated.

## 7. Out-of-range risk

When price leaves the range:

- **Below the lower bound:** every buy level has filled, and the grid holds base bought at prices above the current price. No sell fills happen until price returns into the range.
- **Above the upper bound:** every sell level has filled, and the grid holds quote. The grid misses further upside that holding the base would have captured.

In a backtest, record for each configuration:

```
out-of-range share = bars with price outside [lower, upper] ÷ total bars
worst out-of-range excursion = largest move beyond a bound, as % of that bound
```

A configuration with many round trips but long out-of-range periods can still trail buy-and-hold.

## 8. Avoiding overfitting

Testing many ranges and level counts on the same data and picking the best one finds the parameters that fit that particular history, including its noise.

| Practice | What it does |
|---|---|
| In-sample / out-of-sample split | Choose parameters on an earlier period, then evaluate unchanged on a later period |
| Walk-forward testing | Repeat the split across several consecutive windows |
| Parameter sensitivity | Check neighbouring parameters; a result that collapses with a small change is fragile |
| Regime holdout | Evaluate on a regime that was rare in the selection period |
| Report all runs | Showing only the best run hides how many configurations failed |

## 9. Common backtest biases

| Bias | How it enters | How to reduce it |
|---|---|---|
| Look-ahead | Using the full sample to set the range, including future highs and lows | Set the range only from data available at the start |
| Survivorship | Testing only tokens that still trade today | Include tokens that lost liquidity or failed, where data exists |
| Optimistic fills | Assuming fills at the level with zero slippage on thin pools | Add slippage that grows with order size relative to pool depth |
| Ignored failed transactions | Assuming every triggered swap lands | Include a failed-transaction rate and its fees |
| Path convention | Always using the path that completes the most round trips | Report both conventions |

## 10. From backtest to paper test

A backtest uses historical prices and assumed execution. A forward paper test runs the configuration against live prices as they arrive, which removes look-ahead and reveals live quoting and routing behaviour, while still using no real funds.

A simple sequence:

1. Backtest a small set of configurations on in-sample data, with costs on every fill.
2. Evaluate the chosen configuration unchanged on out-of-sample data and by regime.
3. Run the same configuration as a forward paper grid for a period that covers different conditions.
4. Compare paper fills, costs, and inventory with the backtest assumptions, and note differences.
5. Only then decide whether any live capital is appropriate, and size it with the out-of-range exposure in mind.

OpenGrid offers free Solana paper trading grid bots that run against live Solana prices ([opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)), which fits step 3. AI agents can reach the same surface through the hosted MCP server at `https://mcp.opengrid.us/mcp`: on 2026-12-26 it reported `OpenGrid-MCP` v1.3.0 with 52 tools in `tools/list`, of which 3 (`opengrid_start_here`, `agent_search`, `agent_signup_challenge`) work without a key and 49 require an `X-API-Key`. For replaying historical grid behaviour through an API, see the [paper grid replay guide](97-ai-agent-paper-grid-replay-api-solana.html).

## 11. Limits of backtesting

- Historical candles do not include the order book or pool state at each moment, so execution costs are estimates.
- Past volatility regimes do not guarantee similar future regimes.
- A backtest cannot capture how a trader reacts to losses, such as widening a range or adding capital after a breakdown.
- Results are specific to the data, costs, and conventions used.

## Related references

- [Crypto range trading and sideways market grid strategy](80-crypto-range-trading-sideways-market-bot.html)
- [Solana grid bot fees, slippage, and priority fee math](106-solana-grid-bot-fees-slippage-priority-fee-math.html)
- [Grid spacing, rungs, and batch settlement on Solana](13-grid-spacing-rungs-and-batch-settlement-on-solana.html)
- [Grid spacing and profit simulator](../tools/grid-spacing-profit-calculator.html)
- [Free Solana paper trading grid bot: test spacing, range, and swap-fee drag](134-free-solana-paper-trading-grid-bot-test-spacing-range-swap-fee-drag.md)

Beyond spot grids, OpenGrid offers completely free Solana paper leverage on a Jupiter Perps devnet simulator for SOL, ETH, and BTC, with a daily devnet faucet of test funds: [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage).

## Frequently Asked Questions

### What candle resolution should a grid bot backtest use?

Use a resolution where the typical candle range is smaller than the grid step, so most level crossings are visible. Daily candles can hide many crossings of a narrow grid, while 1-minute candles show them but still miss movement between trades.

### Why does the path inside a candle matter?

A candle does not record whether its high or low came first. Assuming open, low, high, close completes down-then-up round trips, so it can favour a grid. Reporting both ordered paths shows how sensitive the result is to that assumption.

### How do I choose a grid range from volatility?

Estimate daily volatility or ATR %, scale it to the intended horizon by multiplying by the square root of the number of days, and set bounds at a chosen multiple such as 1, 1.5, or 2 horizon volatilities around the starting price.

### What is regime-based backtesting?

It splits historical data into conditions such as low-volatility ranges, high-volatility ranges, trends, and breakouts, then reports grid results separately for each, so one favourable period does not hide weak behaviour in others.

### Is a grid backtest the same as paper trading?

No. A backtest replays past candles with assumed execution. A paper test runs the configuration forward against live prices without real funds, which avoids look-ahead and shows live quoting behaviour.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
