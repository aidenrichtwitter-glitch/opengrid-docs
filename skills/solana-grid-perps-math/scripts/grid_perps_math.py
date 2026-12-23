#!/usr/bin/env python3
"""Solana grid and perps math: offline calculator, standard library only.

Every result is a deterministic formula applied to the inputs you pass.
Nothing is fetched from the network, no files are read or written, and no
environment variables are used. Outputs are estimates, not quotes, forecasts
or financial advice.

Subcommands:
  levels      Arithmetic vs geometric grid levels for a price range
  breakeven   Break-even grid step after swap fees, slippage/impact, network fees
  sizing      Capital per grid level and estimated base/quote split at a start price
  inventory   Spot grid inventory after a price move across levels
  liquidation Perp liquidation price, distance and maintenance margin buffer
  cyclecost   Cost estimate for buy/sell volume cycles
  selftest    Check the formulas against fixed worked examples
"""
import argparse
import json
import sys


def geometric_levels(lower, upper, levels):
    ratio = (upper / lower) ** (1.0 / (levels - 1))
    return [lower * ratio ** i for i in range(levels)], ratio


def arithmetic_levels(lower, upper, levels):
    step = (upper - lower) / (levels - 1)
    return [lower + i * step for i in range(levels)], step


def breakeven_step_pct(swap_fee_pct, slippage_pct, network_fee_quote, value_per_fill_quote, sides=2):
    """Round-trip cost as a percent of the value traded per fill."""
    network_pct = network_fee_quote / value_per_fill_quote * 100.0
    return sides * (swap_fee_pct + slippage_pct + network_pct)


def liquidation(entry, leverage, mmr, side, open_fee_pct=0.0):
    """Isolated-margin estimate. mmr is a fraction (0.002 = 0.2%)."""
    fee_fraction = leverage * open_fee_pct / 100.0
    if fee_fraction >= 1.0:
        raise ValueError("open fee consumes all collateral at this leverage")
    eff = leverage / (1.0 - fee_fraction)
    if side == "long":
        liq = entry * (1.0 - 1.0 / eff + mmr)
        liq = max(liq, 0.0)
    else:
        liq = entry * (1.0 + 1.0 / eff - mmr)
    dist = abs(liq - entry) / entry * 100.0
    # Maintenance margin buffer: share of collateral left above maintenance
    # margin right after opening (before price moves, borrow fees or funding).
    buffer_pct = (1.0 - fee_fraction - mmr * eff) * 100.0
    return eff, liq, dist, buffer_pct


def inventory_after_move(level_prices, start_price, end_price, quote_per_level, base_start, quote_start):
    base, quote = base_start, quote_start
    buys = sells = 0
    if end_price < start_price:
        for p in [p for p in level_prices if end_price <= p < start_price]:
            base += quote_per_level / p
            quote -= quote_per_level
            buys += 1
    else:
        for p in [p for p in level_prices if start_price < p <= end_price]:
            base -= quote_per_level / p
            quote += quote_per_level
            sells += 1
    return base, quote, buys, sells


def emit(args, title, rows, table=None):
    if getattr(args, "json", False):
        out = {"title": title, "results": {k: v for k, v in rows}}
        if table:
            out["table"] = table
        print(json.dumps(out, indent=2))
        return
    print(title)
    for k, v in rows:
        if isinstance(v, float):
            v = f"{v:.6g}"
        print(f"  {k:<40} {v}")
    if table:
        print()
        header = list(table[0].keys())
        print("  " + " ".join(f"{h:>14}" for h in header))
        for row in table:
            cells = []
            for h in header:
                v = row[h]
                cells.append(f"{v:>14.4f}" if isinstance(v, float) else f"{v:>14}")
            print("  " + " ".join(cells))
    print()


def check_range(lower, upper, levels):
    if lower <= 0 or upper <= lower:
        raise ValueError("need 0 < lower < upper")
    if levels < 2:
        raise ValueError("levels must be at least 2")


def cmd_levels(a):
    check_range(a.lower, a.upper, a.levels)
    geo, r = geometric_levels(a.lower, a.upper, a.levels)
    ari, d = arithmetic_levels(a.lower, a.upper, a.levels)
    table = []
    for i in range(a.levels):
        table.append({
            "i": i,
            "geometric": geo[i],
            "arithmetic": ari[i],
            "arith_step_%": (ari[i] / ari[i - 1] - 1) * 100 if i else 0.0,
        })
    rows = [
        ("range", f"{a.lower} to {a.upper}"),
        ("levels (intervals)", f"{a.levels} ({a.levels - 1})"),
        ("geometric ratio per step", r),
        ("geometric step %", (r - 1) * 100),
        ("arithmetic step (price units)", d),
        ("arithmetic step % at bottom", (ari[1] / ari[0] - 1) * 100),
        ("arithmetic step % at top", (ari[-1] / ari[-2] - 1) * 100),
    ]
    emit(a, "Grid levels: geometric vs arithmetic", rows, table)


def cmd_breakeven(a):
    if a.value <= 0:
        raise ValueError("value per fill must be positive")
    be = breakeven_step_pct(a.swap_fee, a.slippage, a.network_fee, a.value)
    rows = [
        ("swap fee per side %", a.swap_fee),
        ("slippage/impact per side %", a.slippage),
        ("network+priority fee per tx (quote)", a.network_fee),
        ("value per fill (quote)", a.value),
        ("network fee as % of fill", a.network_fee / a.value * 100),
        ("break-even round-trip step %", be),
    ]
    if a.step is not None:
        rows.append(("planned grid step %", a.step))
        rows.append(("net step after round-trip costs %", a.step - be))
        rows.append(("planned step clears costs", "yes" if a.step > be else "no"))
        if a.step > 0:
            rows.append(("costs as % of one planned step", be / a.step * 100))
    emit(a, "Break-even grid step", rows)


def cmd_sizing(a):
    check_range(a.lower, a.upper, a.levels)
    if not (a.lower <= a.price <= a.upper):
        raise ValueError("start price must be inside the range")
    if a.capital <= 0:
        raise ValueError("capital must be positive")
    if a.spacing == "geometric":
        lv, _ = geometric_levels(a.lower, a.upper, a.levels)
    else:
        lv, _ = arithmetic_levels(a.lower, a.upper, a.levels)
    intervals = a.levels - 1
    per_interval = a.capital / intervals
    buys = [p for p in lv if p < a.price]
    sells = [p for p in lv if p > a.price]
    quote_needed = per_interval * len(buys)
    base_value_needed = per_interval * len(sells)
    rows = [
        ("spacing", a.spacing),
        ("capital (quote)", a.capital),
        ("intervals", intervals),
        ("capital per interval (quote)", per_interval),
        ("start price", a.price),
        ("buy levels below start", len(buys)),
        ("sell levels above start", len(sells)),
        ("quote to fund buy levels", quote_needed),
        ("base value to fund sell levels", base_value_needed),
        ("base tokens to fund sell levels", base_value_needed / a.price),
        ("levels", ", ".join(f"{p:.6g}" for p in lv)),
    ]
    emit(a, "Grid position sizing", rows)


def cmd_inventory(a):
    check_range(a.lower, a.upper, a.levels)
    lv, _ = (geometric_levels if a.spacing == "geometric" else arithmetic_levels)(a.lower, a.upper, a.levels)
    per = a.quote_per_level
    base0 = a.base_start if a.base_start is not None else 0.0
    quote0 = a.quote_start if a.quote_start is not None else 0.0
    base, quote, b, s = inventory_after_move(lv, a.start, a.end, per, base0, quote0)
    value = base * a.end + quote
    rows = [
        ("start price -> end price", f"{a.start} -> {a.end}"),
        ("buy fills", b),
        ("sell fills", s),
        ("base held", base),
        ("quote held", quote),
        ("grid value at end price", value),
        ("base share of value %", base * a.end / value * 100 if value else float("nan")),
    ]
    if base0 or quote0:
        rows.append(("starting inventory valued at end price", base0 * a.end + quote0))
    if quote < 0 or base < 0:
        rows.append(("warning", "inventory went negative: more levels filled than the starting balance funds"))
    emit(a, "Spot grid inventory after a move (fees ignored)", rows)


def cmd_liquidation(a):
    if a.entry <= 0 or a.leverage <= 0:
        raise ValueError("entry and leverage must be positive")
    if a.mmr < 0 or a.mmr >= 1:
        raise ValueError("mmr is a fraction, e.g. 0.002 for 0.2%")
    sides = ["long", "short"] if a.side == "both" else [a.side]
    levs = a.leverages or [a.leverage]
    table = []
    for lev in levs:
        for side in sides:
            eff, liq, dist, buf = liquidation(a.entry, lev, a.mmr, side, a.open_fee)
            row = {"leverage": lev, "side": side, "eff_leverage": eff,
                   "liq_price": liq, "distance_%": dist, "mm_buffer_%": buf}
            if buf < 0:
                row["note"] = "open fee + maintenance exceed collateral"
            if a.collateral is not None:
                notional = a.collateral * lev
                row["notional"] = notional
                row["size_base"] = notional / a.entry
                row["maint_margin"] = notional * a.mmr
            if a.stop is not None:
                stop_dist = abs(a.stop - a.entry) / a.entry * 100
                row["stop_dist_%"] = stop_dist
                row["stop_before_liq"] = "yes" if stop_dist < dist else "no"
            table.append(row)
    rows = [
        ("entry price", a.entry),
        ("maintenance margin ratio", a.mmr),
        ("open fee % of notional", a.open_fee),
        ("model", "isolated margin estimate; venue rules (borrow fees, impact) can move the real price"),
    ]
    emit(a, "Perp liquidation estimate", rows, table)


def cmd_cyclecost(a):
    tx_per_cycle = a.buys + 1
    gross_per_cycle = a.buy_size * a.buys * 2
    gross_total = gross_per_cycle * a.cycles
    swap_cost = gross_total * a.swap_impact_bps / 10000.0
    net_cost = tx_per_cycle * a.cycles * a.network_fee
    total = swap_cost + net_cost
    rows = [
        ("buys per cycle (+1 sell)", a.buys),
        ("buy size (quote)", a.buy_size),
        ("cycles", a.cycles),
        ("gross volume per cycle", gross_per_cycle),
        ("gross volume total", gross_total),
        ("swap fee + impact cost", swap_cost),
        ("network fees", net_cost),
        ("total estimated cost", total),
        ("cost as % of gross volume", total / gross_total * 100 if gross_total else float("nan")),
    ]
    emit(a, "Volume-cycle cost estimate", rows)


def cmd_selftest(a):
    geo, r = geometric_levels(120.0, 180.0, 11)
    ari, d = arithmetic_levels(120.0, 180.0, 11)
    checks = [
        ("geometric ratio", r, (180 / 120) ** 0.1),
        ("geometric top level", geo[-1], 180.0),
        ("arithmetic step", d, 6.0),
        ("arithmetic top level", ari[-1], 180.0),
        ("break-even at 100/fill", breakeven_step_pct(0.10, 0.05, 0.002, 100), 0.304),
        ("break-even at 10/fill", breakeven_step_pct(0.10, 0.05, 0.002, 10), 0.34),
    ]
    eff, liq, dist, buf = liquidation(150.0, 10, 0.002, "long", 0.06)
    checks.append(("10x long effective leverage", eff, 10 / (1 - 10 * 0.0006)))
    _, liq_s, _, _ = liquidation(150.0, 10, 0.002, "short", 0.06)
    checks.append(("long liq below entry", 1.0 if liq < 150 else 0.0, 1.0))
    checks.append(("short liq above entry", 1.0 if liq_s > 150 else 0.0, 1.0))
    _, liq2, d2, _ = liquidation(150.0, 2, 0.002, "long", 0.0)
    checks.append(("2x long no fee liq", liq2, 150 * (1 - 0.5 + 0.002)))
    _, liq500, d500, _ = liquidation(150.0, 500, 0.002, "long", 0.0)
    checks.append(("500x distance smaller than 2x", 1.0 if d500 < d2 else 0.0, 1.0))
    base, quote, b, s = inventory_after_move(geo, 150.0, 138.0, 100.0, 0.0, 1000.0)
    checks.append(("buys on drop 150->138", float(b), 2.0))
    failed = 0
    for name, got, want in checks:
        ok = abs(got - want) < 1e-9
        failed += 0 if ok else 1
        print(f"  {'ok  ' if ok else 'FAIL'} {name}: got {got:.6g}, expected {want:.6g}")
    print("selftest:", "passed" if not failed else f"{failed} failed")
    return 1 if failed else 0


def build_parser():
    p = argparse.ArgumentParser(description="Offline grid and perps math (formulas on your inputs).")
    sub = p.add_subparsers(dest="cmd", required=True)

    def common(sp):
        sp.add_argument("--json", action="store_true", help="print JSON instead of text")

    sp = sub.add_parser("levels", help="arithmetic vs geometric grid levels")
    sp.add_argument("--lower", type=float, required=True)
    sp.add_argument("--upper", type=float, required=True)
    sp.add_argument("--levels", type=int, required=True, help="number of price levels (intervals + 1)")
    common(sp); sp.set_defaults(func=cmd_levels)

    sp = sub.add_parser("breakeven", help="break-even grid step after costs")
    sp.add_argument("--swap-fee", type=float, required=True, help="swap/route fee per side, percent")
    sp.add_argument("--slippage", type=float, default=0.0, help="slippage or price impact per side, percent")
    sp.add_argument("--network-fee", type=float, default=0.0, help="network + priority fee per transaction, quote units")
    sp.add_argument("--value", type=float, required=True, help="quote value traded per fill")
    sp.add_argument("--step", type=float, default=None, help="planned grid step, percent (optional)")
    common(sp); sp.set_defaults(func=cmd_breakeven)

    sp = sub.add_parser("sizing", help="capital per level and base/quote split")
    sp.add_argument("--lower", type=float, required=True)
    sp.add_argument("--upper", type=float, required=True)
    sp.add_argument("--levels", type=int, required=True)
    sp.add_argument("--capital", type=float, required=True, help="total quote-denominated capital")
    sp.add_argument("--price", type=float, required=True, help="start price")
    sp.add_argument("--spacing", choices=["geometric", "arithmetic"], default="geometric")
    common(sp); sp.set_defaults(func=cmd_sizing)

    sp = sub.add_parser("inventory", help="spot grid inventory after a price move")
    sp.add_argument("--lower", type=float, required=True)
    sp.add_argument("--upper", type=float, required=True)
    sp.add_argument("--levels", type=int, required=True)
    sp.add_argument("--start", type=float, required=True)
    sp.add_argument("--end", type=float, required=True)
    sp.add_argument("--quote-per-level", type=float, required=True)
    sp.add_argument("--base-start", type=float, default=None)
    sp.add_argument("--quote-start", type=float, default=None)
    sp.add_argument("--spacing", choices=["geometric", "arithmetic"], default="geometric")
    common(sp); sp.set_defaults(func=cmd_inventory)

    sp = sub.add_parser("liquidation", help="perp liquidation price, distance, margin buffer")
    sp.add_argument("--entry", type=float, required=True)
    sp.add_argument("--leverage", type=float, default=1.0)
    sp.add_argument("--leverages", type=float, nargs="*", default=None, help="compare several leverages")
    sp.add_argument("--mmr", type=float, default=0.002, help="maintenance margin ratio as a fraction (default 0.002, an example)")
    sp.add_argument("--side", choices=["long", "short", "both"], default="both")
    sp.add_argument("--open-fee", type=float, default=0.0, help="open fee, percent of notional")
    sp.add_argument("--collateral", type=float, default=None)
    sp.add_argument("--stop", type=float, default=None, help="planned stop price, checked against liquidation")
    common(sp); sp.set_defaults(func=cmd_liquidation)

    sp = sub.add_parser("cyclecost", help="buy/sell volume-cycle cost estimate")
    sp.add_argument("--buys", type=int, required=True, help="buys per cycle (one sell closes the cycle)")
    sp.add_argument("--buy-size", type=float, required=True)
    sp.add_argument("--cycles", type=int, required=True)
    sp.add_argument("--swap-impact-bps", type=float, required=True)
    sp.add_argument("--network-fee", type=float, default=0.0)
    common(sp); sp.set_defaults(func=cmd_cyclecost)

    sp = sub.add_parser("selftest", help="check formulas against fixed examples")
    sp.set_defaults(func=cmd_selftest)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        rc = args.func(args)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return rc or 0


if __name__ == "__main__":
    sys.exit(main())
