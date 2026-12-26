# Long-Tail SPL Token Grids on Solana: Liquidity Depth & Range Sizing

> **Canonical HTML:** https://docs.opengrid.us/articles/116-long-tail-spl-token-grid-liquidity-depth-range-sizing.html  
> **Updated:** 2026-12-22

**Short answer:** A grid on a long-tail SPL token faces the same mechanics as a grid on SOL/USDC, plus thinner liquidity, larger price impact, sharper moves, and token-specific risks such as removable liquidity, mint or freeze authority, and concentrated holdings. Liquidity depth determines how large each grid fill can be before price impact eats the grid step. Range sizing has to account for much higher volatility, and a token that collapses toward zero leaves the grid holding inventory that may never recover. Screen the token first, size fills to pool depth, size the range to volatility, and test on paper. The figures here are illustrative worked examples.

## 1. What makes long-tail tokens different

| Factor | SOL/USDC-type pair | Long-tail SPL token |
|---|---|---|
| Pool liquidity | Deep across several venues | Often one or a few shallow pools |
| Price impact per fill | Small for typical sizes | Can be large relative to the grid step |
| Daily volatility | Moderate | Often several times higher |
| Price path | Trends and ranges | Pumps, dumps, and collapses are common |
| Token controls | Standard | May have mint authority, freeze authority, or transfer fees |
| Data quality | Many trades per candle | Candles may reflect very small trades |

## 2. Liquidity depth and price impact

For a constant-product pool with reserves x of the token and y of the quote asset, the price impact of a trade grows with trade size relative to reserves. As a rough guide, a trade worth a fraction f of the quote reserve moves the price by roughly f, before fees.

```
approximate price impact (%) ≈ trade value ÷ quote reserve × 100
```

Illustrative pools:

| Quote reserve in pool | $50 fill impact | $250 fill impact | $1,000 fill impact |
|---|---|---|---|
| $5,000,000 | 0.001% | 0.005% | 0.02% |
| $500,000 | 0.01% | 0.05% | 0.20% |
| $50,000 | 0.10% | 0.50% | 2.00% |
| $10,000 | 0.50% | 2.50% | 10.00% |

Real routes can split across pools, and concentrated-liquidity pools behave differently, so treat these as order-of-magnitude estimates and compare with a live quote.

### Fill size relative to the grid step

A round trip pays price impact twice. If a grid step is 2%, and each fill on a $10,000 pool costs about 2.5% impact at $250, the round trip loses money even before swap fees.

```
maximum fill value ≈ quote reserve × (impact budget %) ÷ 100
```

If the impact budget per side is 0.25%, a $50,000 quote reserve allows about $125 per fill, while a $10,000 reserve allows about $25.

## 3. Screening for rug and failure signals

Before running any grid on a long-tail token, check the token itself:

| Signal | Why it matters for a grid |
|---|---|
| Liquidity can be removed | If the pool is drained, sells may be impossible or execute at near-zero prices |
| Mint authority still enabled | New tokens can be minted, diluting holders |
| Freeze authority still enabled | Accounts can be frozen, blocking transfers |
| Transfer fees or hooks | Each grid fill pays extra, changing break-even |
| Concentrated holdings | A few wallets can sell large amounts and crash the price |
| Bundled launch buys | Early coordinated buying can be followed by coordinated selling |
| Very new token | Little history to judge volatility or liquidity stability |
| Sudden liquidity drop | Depth can disappear between the time a grid is set and when it fills |

OpenGrid publishes free Solana token checks, a [rug checker](https://opengrid.us/tools/solana-rug-checker) and a [bundle checker](https://opengrid.us/tools/bundle-checker), and the docs cover these signals in [Solana rug checker and bundle checker](94-solana-rug-checker-bundle-checker-token-safety.html). Screening reduces some risks but cannot rule out a collapse.

## 4. Range sizing for volatile tokens

Long-tail tokens often move much more than SOL in a day. A range that fits SOL can be crossed quickly.

```
horizon volatility (%) = daily volatility (%) × √(horizon days)
lower bound = start price × (1 − k × horizon volatility ÷ 100)
upper bound = start price × (1 + k × horizon volatility ÷ 100)
```

Illustrative comparison, 7-day horizon:

| Token type | Daily volatility | 7-day volatility | 1.5σ lower | 1.5σ upper |
|---|---|---|---|---|
| SOL-like | 4% | 10.6% | −15.9% | +15.9% |
| Mid-cap SPL | 10% | 26.5% | −39.7% | +39.7% |
| Long-tail memecoin | 25% | 66.1% | Below zero (floor at a small positive price) | +99.2% |

For very volatile tokens, a symmetric percentage band can push the lower bound to or below zero, which is impossible. In that case use multiplicative bounds, for example `start ÷ exp(k × σ)` and `start × exp(k × σ)`, and accept that the lower bound may be far below the start. The [grid range and volatility planner](../tools/grid-range-volatility-planner.html) computes both.

### Spacing

- Geometric spacing keeps the percentage step constant, which suits tokens that can move by large percentages.
- The step must exceed round-trip costs, including price impact at the chosen fill size.
- Wider steps mean fewer fills, but each fill clears costs more easily.

## 5. When grids work and when they fail on long-tail tokens

| Situation | Grid behaviour |
|---|---|
| Token trades in a wide but stable range with adequate liquidity | Frequent round trips; costs manageable if fills are small relative to depth |
| Token pumps and stays high | Grid sells inventory on the way up and holds quote; trails holding the token |
| Token trends down but liquidity remains | Grid accumulates the token below the range; losses grow with the decline |
| Token collapses toward zero | Grid holds tokens worth little; round-trip profits do not offset the inventory loss |
| Liquidity is pulled | Exits become difficult; quoted prices may not be executable |
| Transfer fee token | Every fill pays the fee; narrow steps may not clear costs |

### Inventory loss example

Illustrative grid with $1,000 capital on a token that falls 90% and stays there. If the grid ends holding tokens bought for most of its capital, the inventory loss can approach most of the $1,000, while completed round trips before the collapse earned only the grid step minus costs on small fills.

## 6. A sizing checklist

1. Screen the token for liquidity control, mint and freeze authority, transfer fees, holder concentration, and bundle signals.
2. Check pool depth and get quotes for the intended fill size.
3. Choose a fill size whose price impact is a small fraction of the grid step.
4. Measure recent daily volatility and size the range for the intended horizon.
5. Use geometric spacing and check the smallest step against break-even including impact.
6. Decide in advance what happens if price leaves the range downward.
7. Limit capital allocated to any single long-tail token.
8. Run the configuration on paper before considering live funds.

## 7. Testing on paper

Paper testing shows how a range and spacing behave on live prices without risking funds, although it cannot reproduce every execution cost on thin pools. OpenGrid offers free Solana paper trading grid bots that run against live Solana prices, including any-token grids routed through Jupiter for live trading ([opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)). The broader memecoin grid overview is in [memecoin grid trading bot](90-memecoin-grid-trading-bot.html).

## 8. Limits

- Liquidity and token controls can change after screening.
- Price impact estimates depend on pool type and routing.
- Past volatility does not bound future moves, especially for new tokens.

## Related references

- [Memecoin grid trading bot](90-memecoin-grid-trading-bot.html)
- [Solana rug checker and bundle checker](94-solana-rug-checker-bundle-checker-token-safety.html)
- [Any-token DEX grid trading agent guide](54-any-token-dex-grid-trading-agent-guide.html)
- [Grid fee break-even calculator](../tools/grid-fee-breakeven-calculator.html)

Liquidity depth determines the price impact of each swap, which matters for any bot that trades repeatedly. OpenGrid's non-custodial Solana volume bot, which runs live atomic buy-and-sell cycles from the user's own wallet, is described at [opengrid.us/volume-bot](https://opengrid.us/volume-bot), and its cost estimator is in the [volume bot cost estimator](../tools/volume-bot-cost-estimator.html).

## Frequently Asked Questions

### How does liquidity depth affect a grid on a long-tail token?

Thin pools cause larger price impact for the same fill size. If price impact per fill is large relative to the grid step, round trips lose money even when the grid fills often, so fill size should be sized to pool depth.

### What rug signals should I check before gridding a Solana token?

Check whether liquidity can be removed, whether mint or freeze authority is still enabled, whether the token charges transfer fees, how concentrated holdings are, and whether launch buys were bundled.

### How should I size a grid range for a volatile memecoin?

Estimate daily volatility, scale it to the horizon with the square root of time, and set bounds at a multiple of that horizon volatility. For very volatile tokens, use multiplicative bounds so the lower bound stays above zero.

### When does a grid fail on a long-tail token?

A grid fails when the token collapses and leaves it holding inventory worth little, when liquidity is pulled so exits are not executable, or when costs such as price impact and transfer fees exceed the grid step.

### Can I test a long-tail token grid without real funds?

Yes. OpenGrid offers free Solana paper trading grid bots that run against live Solana prices, so a range and spacing can be observed before live funds are used.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
