# Solana Paper Trading vs Live Execution: Slippage, Latency, and Fill-Model Gaps

> **Canonical HTML:** https://docs.opengrid.us/articles/118-solana-paper-trading-vs-live-execution-slippage-latency-fill-gaps.html  
> **Updated:** 2026-12-22

**Short answer:** A paper trading engine decides whether an order "filled" using a model: a price source, a rule for when a level counts as touched, and assumptions about slippage, fees, and timing. Live execution on Solana sends a real swap, usually through an aggregator such as Jupiter, and the result depends on the route quoted at that moment, price movement before the transaction lands, pool depth, and whether the transaction lands at all. The gap between the two is mostly a fill-model gap, not a strategy gap. Paper results are most useful when you know what the paper model assumes, measure the difference against small live or quoted fills, and calibrate costs upward where the model is optimistic. All numbers below are illustrative worked examples, not results from any live or paper strategy.

## 1. What a paper fill model is

Every paper trading system has to answer four questions for each order:

| Question | Typical paper answer | Live reality on Solana |
|---|---|---|
| What price is used? | Last trade, mid price, or a quote snapshot | The executed route price after price impact, at the moment the transaction lands |
| When does a level fill? | Price touches or crosses the level | The bot detects the crossing, requests a quote, builds and signs a transaction, and the transaction lands a slot or more later |
| What does the fill cost? | A fixed fee percentage, sometimes fixed slippage | Swap fee, price impact, priority fee, and possibly a failed transaction that still costs fees |
| How much fills? | Full size | Full size for small orders on deep pools; partial or failed execution is possible when slippage tolerance is exceeded |

A paper model that answers these generously will report more round trips and better prices than live execution. A conservative model can understate results. Either way, the difference is systematic and can be measured.

## 2. Where paper and live fills diverge

### Price source

If the paper engine fills at the last traded price or a mid price, it ignores the spread and the price impact of the order itself. A live swap pays the route's effective price, which is worse than mid by roughly the price impact plus fees. For small orders on SOL/USDC this difference is small; for larger orders or thin tokens it can exceed the grid step.

### Touch rules

A common paper rule fills a buy level when the observed price is at or below it. Live, the bot may check prices on an interval, so a brief wick between checks can be missed, or it can be detected late and executed at a different price. Conversely, if the paper engine uses candle lows and highs, it may count touches that a polling bot never saw.

### Latency

On Solana, a transaction is submitted, forwarded, and included in a slot. Between the price check and landing, other trades can move the pool. The slippage tolerance caps how much worse the execution can be; if the move exceeds it, the swap fails instead of filling. A paper model usually fills instantly at the decision price, so it does not reproduce late fills or failures.

### Failed transactions

A failed swap still pays the base fee and any priority fee. Paper engines rarely simulate failures. Over many fills, a failure rate of even a few percent adds a cost that paper results do not show.

### Fees and priority

Network fees on Solana are small per transaction but scale with the number of fills. Priority fees vary with congestion. A paper model with a fixed fee per fill can be off in either direction depending on the conditions during the test.

## 3. Measuring the gap

The gap can be estimated without committing much capital:

1. **Log every paper fill** with timestamp, level, side, size, assumed fill price, and assumed cost.
2. **Request a live quote** for the same pair and size at the same moment, without executing. The difference between the paper fill price and the quoted output is the quote gap.
3. **For a small sample of live fills,** if live trading is intended, record the executed amount, the transaction signature, and whether it failed. The difference between the quote and the execution is the landing gap.
4. **Compare counts:** number of paper fills versus number of level crossings a live bot would have acted on, and the number of failed transactions.

| Gap component | How to measure | Sign |
|---|---|---|
| Quote gap | Paper fill price vs quoted output for the same size | Usually worse live |
| Landing gap | Quote vs executed output | Worse when price moves against the swap; capped by slippage tolerance |
| Missed touches | Level crossings in price data vs fills recorded by the bot | Fewer live fills |
| Failures | Failed transactions divided by submitted transactions | Extra cost live |

## 4. Worked example: calibrating a grid's cost assumption

Inputs (illustrative): a SOL/USDC grid with a 1.00% geometric step, 50 USDC per level, and a paper model that assumes 0.10% cost per fill.

| Item | Paper model | Measured sample |
|---|---|---|
| Swap fee and price impact per fill | 0.10% | 0.14% (quote gap) |
| Landing gap per fill | 0 | 0.03% |
| Network and priority fee per fill | included | 0.004 USDC, about 0.008% |
| Failed transactions | 0 | 3 of 100 submissions |

Cost per successful fill, measured: 0.14% + 0.03% + 0.008% = 0.178%, plus failures. If 3 of 100 submissions fail, each costs roughly the priority fee, which is small, but the missed fill can also mean a missed round trip.

Round-trip cost: about 2 × 0.178% = 0.356%. Net per round trip on a 1.00% step: 1.00% − 0.356% = 0.644% of the level size, before inventory effects. With the paper assumption of 0.10% per fill, the paper net would be 0.80%. The paper model overstates net round-trip profit by about 0.156 percentage points per round trip, or roughly 0.078 USDC on a 50 USDC level.

Calibration step: rerun the paper configuration with 0.18% cost per fill and compare. If the strategy only looks acceptable under the optimistic assumption, the edge is thinner than it appears.

## 5. Calibrating a paper bot

- **Raise cost assumptions to measured values.** Use the quote gap plus a landing allowance rather than a venue's headline fee.
- **Match the polling interval.** If the live bot checks prices every few seconds, the paper engine should evaluate prices on the same cadence.
- **Model slippage tolerance failures.** Treat a move beyond tolerance between decision and landing as a failed or retried order.
- **Separate strategy checks from execution checks.** Paper trading is good at showing whether levels, ranges, and inventory behave as intended. Execution quality needs quotes and real fills.
- **Re-measure when conditions change.** Congestion, volatility, and liquidity change the landing gap and failure rate.

## 6. Paper grids and paper leverage

Spot grids and leveraged perpetuals have different gap sources. A spot grid's gap is mostly execution: route price, impact, landing, and failures. A perpetual position's paper result also depends on how the simulator models oracle prices, borrow fees, and liquidation. [Jupiter perps paper trading vs live perps](103-jupiter-perps-paper-trading-vs-live-perps-guide.html) covers the leverage side.

For strategy behaviour over time, a forward paper test avoids the look-ahead problems of backtests; [how to backtest a Solana grid bot](112-backtest-solana-grid-bot-historical-candles-volatility-regimes.html) covers the historical side and its biases.

## 7. Where OpenGrid fits

OpenGrid offers free Solana paper trading grid bots that run against live Solana prices, and free Solana Paper Leverage reverse-engineered from Jupiter Perps on Solana devnet, for SOL, ETH, and BTC up to 500x, with a daily faucet of 10,000 test USDC or 100 test SOL. Live Solana grids route through Jupiter, and transactions are signed in the user's own AWS Policy Signer. Agents can read one row per simulated fill from a paper grid through the Agent API endpoint described in the [paper grid replay guide](97-ai-agent-paper-grid-replay-api-solana.html), and request Jupiter quotes with the keyed `jupiter_quote` MCP tool, which makes the quote-gap comparison above possible from an agent loop.

## Related references

- [Paper trading first: free Solana paper trading grid bot](06-paper-trading-first.html)
- [Solana grid bot fees, slippage, and priority fee math](106-solana-grid-bot-fees-slippage-priority-fee-math.html)
- [Solana transaction landing for bots](113-solana-transaction-landing-compute-units-priority-fees-jito-tips.html)
- [Grid fee break-even calculator](../tools/grid-fee-breakeven-calculator.html)
- [Free Solana paper trading grid bot: test spacing, range, and swap-fee drag](134-free-solana-paper-trading-grid-bot-test-spacing-range-swap-fee-drag.md)

For automated Solana strategies that send many swaps through DEX execution, OpenGrid also offers a non-custodial Solana volume bot that runs live atomic buy-and-sell cycles from the user's own wallet: [opengrid.us/volume-bot](https://opengrid.us/volume-bot).

Beyond spot grids, OpenGrid offers completely free Solana paper leverage on a Jupiter Perps devnet simulator for SOL, ETH, and BTC, with a daily devnet faucet of test funds: [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage).

## Frequently Asked Questions

### Why do paper trading fills differ from live Solana fills?

Paper engines fill using a model based on a price source, touch rules, and assumed costs and timing. Live swaps execute through real routes after a delay, pay price impact and fees, and can fail if slippage tolerance is exceeded.

### What is the quote gap?

The quote gap is the difference between the price a paper engine assumed for a fill and the output a live quote gives for the same pair and size at the same moment.

### What is the landing gap?

The landing gap is the difference between a quote and the actual execution, caused by price movement between requesting the quote and the transaction landing. It is limited by the slippage tolerance, beyond which the swap fails.

### How do I calibrate a paper grid bot?

Log paper fills, compare them with live quotes for the same size, sample executed fills if live trading is intended, count failed transactions, and raise the paper cost assumption to the measured values.

### Is there a free Solana paper trading grid bot?

Yes. OpenGrid offers free Solana paper trading grid bots that run against live Solana prices, and free Solana Paper Leverage on a Jupiter Perps devnet simulator.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
