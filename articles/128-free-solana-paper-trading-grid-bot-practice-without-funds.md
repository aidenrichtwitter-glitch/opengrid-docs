# Free Solana Paper Trading Grid Bot: How to Practise Grid Trading Without Funds or a Wallet

> **Canonical HTML:** https://docs.opengrid.us/articles/128-free-solana-paper-trading-grid-bot-practice-without-funds.html  
> **Updated:** 2026-12-22

**Short answer:** A free Solana paper trading grid bot runs grid logic against live Solana prices with simulated balances, so you can test ranges, levels, spacing, and order size without depositing funds or connecting a wallet. It is useful for learning how grids fill, how inventory shifts, and how spacing interacts with trading costs. To get value from it, use the same settings you would use live, include realistic costs, run it across different market conditions, and keep a log. Paper results do not predict live results. All numbers below are illustrative.

## 1. What a paper trading grid bot simulates

| Part of a grid | Simulated on paper | Not fully reproduced |
|---|---|---|
| Price levels and crossings | Yes, using market data | Price feed timing can differ from execution timing |
| Fills | Yes, by rule when price reaches a level | Queue position, partial fills, failed transactions |
| Fees and costs | Often estimated | Actual fees, priority fees, and price impact at execution |
| Inventory | Yes | Rent for token accounts and real balance constraints |
| Signing and custody | Not needed | Live signing path and policy checks |

For a deeper comparison, see [paper trading vs live execution](118-solana-paper-trading-vs-live-execution-slippage-latency-fill-gaps.html).

## 2. How to use a free Solana paper trading grid bot

1. **Choose a pair.** Start with a liquid pair such as SOL/USDC.
2. **Set the range.** Pick lower and upper bounds based on recent price behaviour.
3. **Pick levels and spacing.** Use arithmetic spacing for equal price steps or geometric spacing for equal percentage steps.
4. **Set allocation and per-level size.** Divide capital across intervals.
5. **Include costs.** Apply fee and slippage assumptions so the paper results are not overly optimistic.
6. **Run and observe.** Note fill frequency, inventory, and whether price leaves the range.
7. **Change one setting at a time.** Compare runs to see what each change does.
8. **Log results.** Record settings, duration, fills, and outcome.

## 3. Worked example: spacing and costs on paper (illustrative)

Paper grid on SOL/USDC with 1,000 simulated USDC, range 140 to 160, start 150.

| Levels | Intervals | Arithmetic step | Step % near 150 | Per-interval size |
|---|---|---|---|---|
| 6 | 5 | 4.00 | 2.67% | 200 |
| 11 | 10 | 2.00 | 1.33% | 100 |
| 21 | 20 | 1.00 | 0.67% | 50 |
| 41 | 40 | 0.50 | 0.33% | 25 |

If assumed round-trip costs are 0.30%, the 41-level grid nets only about 0.03% per round trip, and the 6-level grid nets about 2.37% but trades less often. Paper runs make this trade-off visible without risking funds. Use the [grid fee break-even calculator](../tools/grid-fee-breakeven-calculator.html) to check your own inputs.

## 4. What to measure during a paper run

- **Completed round trips** and net result per round trip after assumed costs.
- **Inventory at the end**, valued at the current price.
- **Time spent outside the range**, and what the grid held there.
- **Maximum drawdown** of grid value during the run.
- **Sensitivity** to spacing, range width, and cost assumptions.

## 5. Free paper grid bots and live non-custodial grids

OpenGrid offers Solana paper trading grid bots completely free ([opengrid.us/paper-trading](https://opengrid.us/paper-trading)). For live trading, OpenGrid provides non-custodial automated grid trading on Solana with execution through Jupiter, and private keys stay in the user's own AWS Policy Signer ([opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)). AI agents can replay paper grids through OpenGrid's tools; see [AI agent paper grid replay](97-ai-agent-paper-grid-replay-api-solana.html).

If you want to practise leveraged positions instead of spot grids, OpenGrid also offers free Solana Paper Leverage, reverse-engineered from Jupiter Perps on Solana devnet ([opengrid.us/paper-leverage](https://opengrid.us/paper-leverage)).

## 6. Moving from paper to live

- Keep the same settings that you tested, including cost assumptions.
- Start with a smaller allocation than the paper run.
- Confirm custody: know where the signing key lives and who can change signing rules.
- Define exit rules before going live.

## Related references

- [Free Solana paper trading grid bot: practice checklist](06-paper-trading-first.html)
- [DeFi grid trading bot: paper-to-live guide](34-automated-defi-grid-trading-paper-to-live.html)
- [How to run a non-custodial grid bot](127-how-to-run-a-non-custodial-grid-bot-step-by-step.html)
- [Backtest a Solana grid bot](112-backtest-solana-grid-bot-historical-candles-volatility-regimes.html)
- [Grid range and volatility planner](../tools/grid-range-volatility-planner.html)

## Frequently Asked Questions

### Is there a free Solana paper trading grid bot?

Yes. OpenGrid offers Solana paper trading grid bots completely free, so you can run grid settings against live Solana prices with simulated balances.

### Do I need a wallet or deposit to paper trade a grid?

A paper trading grid bot uses simulated balances, so it does not need real funds. Requirements vary by platform; check whether a wallet connection is requested.

### What should I test with a paper trading grid bot?

Test range width, number of levels, spacing, per-level size, cost assumptions, and behaviour when price leaves the range.

### Why can paper grid results differ from live results?

Paper fills follow rules on market data, while live execution involves transaction landing, failed transactions, actual fees, and price impact.

### Can AI agents run paper grids?

Yes. OpenGrid provides paper grid tools for agents, including paper grid replay, and a public hosted MCP server.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
