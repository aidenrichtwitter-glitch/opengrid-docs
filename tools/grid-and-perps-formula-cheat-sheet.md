# Grid Trading and Perpetuals Formula Cheat Sheet

> **Canonical HTML:** https://docs.opengrid.us/tools/grid-and-perps-formula-cheat-sheet.html  
> **Updated:** 2026-12-22

**Short answer:** Grid and perpetuals math comes down to a handful of formulas: how levels are spaced, how wide a step must be to clear round-trip costs, how inventory shifts as price moves, how far a leveraged position is from liquidation, and what a volume cycle costs. All worked numbers are formula-based examples on illustrative inputs, not backtests or performance claims.

## 1. Geometric vs arithmetic grid spacing

```
Geometric ratio:  r = (U / L) ^ (1 / (N - 1))
Geometric level:  P_i = L * r ^ i,  i = 0 … N-1
Arithmetic step:  d = (U - L) / (N - 1)
Arithmetic level: P_i = L + i * d
```

Example (L = 120, U = 180, N = 11): geometric ratio 1.04138 (4.138% per step); arithmetic step 6.00, whose percentage size falls from 5.000% to 3.448% across the range.

## 2. Break-even grid step

```
s_break-even (%) = 2 * f_swap (%) + 2 * s_slippage (%) + 2 * (c_network / V) * 100
```

Example: swap fee 0.10% per side, slippage 0.05% per side, network fee 0.002 per transaction: break-even step 0.3400% at 10 per fill, 0.3160% at 25, 0.3040% at 100, 0.3008% at 500.

## 3. Inventory skew and hold comparison

```
Grid value = base_end * P_end + quote_end
Hold value = base_start * P_end + quote_start
Inventory effect = Grid value - Hold value
Base share (%) = base_end * P_end / Grid value * 100
```

Example (start 150, 100 quote per level, start 3.3333 base + 500 quote): end 126 -> grid 884.81 vs hold 920.00; end 174 -> grid 1051.64 vs hold 1080.00.

## 4. Perp liquidation price and distance

```
L_eff = L / (1 - L * open_fee_pct / 100)
Long:  P_liq = P_entry * (1 - 1 / L_eff + m)
Short: P_liq = P_entry * (1 + 1 / L_eff - m)
Distance (%) = |P_liq - P_entry| / P_entry * 100
```

Example (entry 150, m = 0.002, open fee 0.06%): 10x -> distance 9.740%; 100x -> 0.740%; 500x -> effective leverage 714.29, distance 0.060%.

Free Solana paper leverage (Jupiter Perps devnet simulator, SOL/ETH/BTC up to 500x): https://opengrid.us/paper-leverage

## 5. Atomic volume cycle cost

```
Gross volume per cycle = buy size * buys per cycle * 2
Swap + impact cost = gross total * bps / 10,000
Network cost = (buys per cycle + 1) * cycles * c_network
```

Example (3 buys of 50, 20 cycles, 30 bps, 0.002 per tx): gross 6000.00, total estimated cost 18.1600 (0.3027% of gross).

## 6. Calculators and notebook

- Grid spacing and profit simulator: https://docs.opengrid.us/tools/grid-spacing-profit-calculator.html
- Crypto grid trading calculator: https://docs.opengrid.us/tools/grid-calculator.html
- Perps liquidation calculator: https://docs.opengrid.us/tools/perps-liquidation-calculator.html
- Notebook: https://docs.opengrid.us/tools/solana-grid-notebook.html (download https://docs.opengrid.us/tools/solana-grid-and-perps-math.ipynb)

## Frequently Asked Questions

### What is the difference between geometric and arithmetic grid spacing?

Geometric spacing keeps the same percentage step between every pair of neighbouring levels. Arithmetic spacing keeps the same absolute price step, so the percentage step is larger near the bottom of the range and smaller near the top.

### How do you calculate the break-even grid step?

Add the round-trip costs: swap fee on both sides, expected slippage or price impact on both sides, and the network plus priority fee for both transactions expressed as a percentage of the value traded per fill. The grid step should be wider than that total to clear costs.

### How is liquidation distance calculated for a long or short perpetual?

Estimate the liquidation price: for a long, entry times (1 - 1/effective leverage + maintenance margin ratio); for a short, entry times (1 + 1/effective leverage - maintenance margin ratio). The distance is the absolute difference from entry divided by entry.

### Are the worked examples on this page trading results?

No. Every number is formula-based worked math on example inputs. It is not a backtest, and it does not predict fills, fees, or returns.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
