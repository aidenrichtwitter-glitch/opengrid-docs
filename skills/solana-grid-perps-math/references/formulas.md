# Formula reference

All formulas are deterministic and use only the inputs supplied. Fee,
slippage and maintenance margin inputs are the user's assumptions or values
from a venue's quote or position preview. Outputs are estimates, not
financial advice.

## Grid spacing

Range L to U, N price levels, N - 1 intervals.

| Spacing | Step | Level i (i = 0..N-1) | Step in % |
| --- | --- | --- | --- |
| Geometric | `r = (U / L) ^ (1 / (N - 1))` | `L * r ^ i` | constant: `(r - 1) * 100` |
| Arithmetic | `d = (U - L) / (N - 1)` | `L + i * d` | varies: `d / P_(i-1) * 100` |

## Break-even grid step

`s_be (%) = 2 f + 2 s + 2 * (c / V) * 100`

- f = swap/route fee per side (%)
- s = slippage or price impact per side (%)
- c = network + priority fee per transaction (quote units)
- V = quote value per fill

Net spread per round trip (%) = planned step (%) - s_be (%).

## Position sizing (even split)

- capital per interval = total capital / (N - 1)
- buy levels = levels below the start price; sell levels = levels above it
- quote for buys = capital per interval * buy levels
- base value for sells = capital per interval * sell levels
- base tokens for sells = base value for sells / start price

## Spot grid inventory after a move

Starting from price P0 to P1, quote per level q:

- P1 < P0: each level p with P1 <= p < P0 is a buy: base += q / p, quote -= q
- P1 > P0: each level p with P0 < p <= P1 is a sell: base -= q / p, quote += q
- grid value at P1 = base * P1 + quote

Ignores fees, partial fills and re-arming.

## Perpetual liquidation (isolated margin estimate)

- fee fraction of collateral = L * open fee (%) / 100
- effective leverage `L_eff = L / (1 - fee fraction)`
- long: `P_liq = entry * (1 - 1 / L_eff + m)`
- short: `P_liq = entry * (1 + 1 / L_eff - m)`
- distance (%) = `|P_liq - entry| / entry * 100`
- maintenance margin buffer (%) = `(1 - fee fraction - m * L_eff) * 100`
- notional = collateral * L; base size = notional / entry; maintenance margin = notional * m

m is the maintenance margin ratio as a fraction. Borrow fees, funding and
price impact can move the real liquidation price.

## Volume-cycle cost

`C = V_gross * bps / 10,000 + n_tx * c`

- transactions per cycle = buys per cycle + 1
- gross volume per cycle = buy size * buys per cycle * 2

## Worked check values

`python3 scripts/grid_perps_math.py selftest` checks the implementation
against these values:

| Check | Expected |
| --- | --- |
| Geometric ratio, 120 to 180, 11 levels | 1.04138 |
| Arithmetic step, same range | 6.0 |
| Break-even step, f 0.10%, s 0.05%, c 0.002, V 100 | 0.304% |
| Break-even step, same, V 10 | 0.340% |
| 2x long, no open fee, m 0.002, entry 150 | liquidation 75.3 |
