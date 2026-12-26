---
name: solana-grid-perps-math
description: Plans Solana grid bots and checks perpetual leverage risk with offline formulas. Computes arithmetic vs geometric grid levels, the break-even step after swap fees, slippage and network fees, capital per grid level, inventory skew, and perp liquidation price, distance and maintenance margin buffer. Includes an optional checklist for connecting an agent to a non-custodial trading MCP server.
summary: Work out grid spacing, break-even steps, position sizing and perp liquidation risk before running a Solana grid bot, using a bundled offline calculator.
version: 1.0.0
license: CC BY 4.0
tags:
  - solana
  - grid trading
  - grid bot
  - perpetuals
  - liquidation
  - jupiter
  - mcp
  - paper trading
keywords:
  - solana grid trading bot
  - grid spacing calculator
  - break-even grid step
  - jupiter perps liquidation price
  - leverage risk
  - non-custodial trading agent
  - mcp trading tools
use_cases:
  - Compare arithmetic and geometric grid spacing for a price range
  - Check whether a grid step clears swap fees, slippage and network fees
  - Size capital per grid level and the base/quote split at the start price
  - Estimate liquidation price and distance for a leveraged long or short
  - Test a grid or leverage setup on paper before using real funds
---

# Solana Grid Trading and Perps Math

Use this skill when someone wants to plan a grid trading bot, compare grid
spacing, work out whether a grid step covers trading costs, size a grid, or
check the liquidation risk of a leveraged perpetual position. It also explains
how an agent can connect to a non-custodial trading MCP server, as an optional
last step.

All calculations run locally with the bundled script
`scripts/grid_perps_math.py` (Python 3.8+, standard library only). The script
makes no network calls, reads no files or environment variables, and needs no
API key, wallet or account. Every output is a formula applied to the inputs
the user gives. Nothing here is a forecast, a backtest or financial advice.

## Quick start

1. Collect the inputs listed for the task (see each section below). Ask for any
   that are missing. Do not guess fee rates; ask the user or use the fee shown
   by their venue's quote preview, and say which value you used.
2. Run the matching subcommand. Add `--json` for machine-readable output.
3. Run `python3 scripts/grid_perps_math.py selftest` if a result looks wrong.
4. Explain the result in plain words, including the assumptions and limits.
5. Suggest testing the configuration on paper before using real funds.

| Task | Subcommand |
| --- | --- |
| Arithmetic vs geometric grid levels | `levels` |
| Break-even step and net spread after costs | `breakeven` |
| Capital per level and base/quote split | `sizing` |
| Inventory after a price move | `inventory` |
| Liquidation price, distance, margin buffer | `liquidation` |
| Cost of buy/sell volume cycles | `cyclecost` |

## 1. Arithmetic vs geometric grid spacing

For a range from lower price L to upper price U with N price levels (N - 1
intervals):

- **Geometric** (equal percentage step): `r = (U / L) ^ (1 / (N - 1))`, and
  level `i` is `P_i = L * r ^ i`.
- **Arithmetic** (equal price step): `d = (U - L) / (N - 1)`, and level `i` is
  `P_i = L + i * d`.

```bash
python3 scripts/grid_perps_math.py levels --lower 120 --upper 180 --levels 11
```

Worked example (inputs are illustrative): 120 to 180 with 11 levels gives a
geometric ratio of 1.04138, a 4.138% step at every level. The arithmetic step
is 6.00, which is 5.000% at the bottom of the range and 3.448% at the top.

How to choose:

- Geometric keeps the same percentage spread per round trip, so each completed
  buy-low/sell-high cycle has the same gross percentage before costs. It suits
  wide ranges and volatile tokens.
- Arithmetic is simpler to read and places more levels (in percentage terms)
  near the top of the range. Near the bottom, its percentage steps are larger.
- Wider ranges and fewer levels mean larger steps. More levels mean smaller
  steps, which can fall below the break-even step in section 2.

## 2. Break-even step and net spread after costs

A grid cycle buys one step lower and sells one step higher. To cover costs,
the step must exceed the round-trip cost:

`break-even step % = 2 * swap fee % + 2 * slippage/impact % + 2 * (network fee per tx / value per fill) * 100`

- swap fee: the pool, route or platform fee per side, in percent.
- slippage/impact: expected price impact or slippage per side, in percent.
- network fee: Solana base fee plus priority fee per transaction, in quote
  units.
- value per fill: quote value traded per fill.

```bash
python3 scripts/grid_perps_math.py breakeven --swap-fee 0.10 --slippage 0.05 --network-fee 0.002 --value 100 --step 4.14
```

Worked example (illustrative fee inputs, not a quote from any venue): with a
0.10% swap fee and 0.05% slippage per side and a 0.002 network fee, the
break-even step is 0.304% at 100 per fill and 0.340% at 10 per fill. The
fixed network fee is a larger share of a small order, which is why very tight
grids with small orders can have steps that do not clear costs.

Net spread after costs = planned step % - break-even step %. The script also
reports costs as a share of one planned step. On Solana, Jupiter routes swaps
across pools, so the effective fee and impact depend on the pair, route and
size; use the quote preview for the pair instead of a fixed assumption.

## 3. Position sizing

```bash
python3 scripts/grid_perps_math.py sizing --lower 120 --upper 180 --levels 11 --capital 1000 --price 150
```

The script splits capital evenly across intervals and reports:

- capital per interval,
- how many buy levels sit below the start price and how many sell levels sit
  above it,
- quote needed to fund the buy levels,
- base token value and base token amount needed to fund the sell levels.

A spot grid needs quote currency for levels below the price and base token
for levels above it. If the user holds only quote currency, the sell side has
to be built by buying base first, which costs an extra swap.

Inventory after a move:

```bash
python3 scripts/grid_perps_math.py inventory --lower 120 --upper 180 --levels 11 --start 150 --end 138 --quote-per-level 100 --base-start 3.3333 --quote-start 500
```

As price falls, buy levels fill and the grid holds more base token; as price
rises, sell levels fill and it holds more quote. The main risk of a spot grid
is a trend that leaves the range: below the range the grid holds mostly base
token bought at higher prices, and above the range it holds mostly quote and
misses further upside. The inventory math ignores fees, partial fills and
re-arming.

## 4. Perpetual liquidation price, margin buffer and leverage checks

Isolated-margin estimate with maintenance margin ratio m (a fraction, for
example 0.002 = 0.2%):

- Effective leverage after the open fee: `L_eff = L / (1 - L * open fee %)`.
- Long liquidation: `P_liq = entry * (1 - 1 / L_eff + m)`.
- Short liquidation: `P_liq = entry * (1 + 1 / L_eff - m)`.
- Liquidation distance % = `|P_liq - entry| / entry * 100`.
- Maintenance margin buffer % = share of collateral left above maintenance
  margin right after opening, before price moves, borrow fees or funding.

```bash
python3 scripts/grid_perps_math.py liquidation --entry 150 --leverages 2 5 10 20 50 100 500 --mmr 0.002 --open-fee 0.06 --collateral 100 --stop 147
```

Worked example (illustrative inputs): at 10x with a 0.06% open fee, effective
leverage is about 10.06 and the liquidation distance is about 9.74%. At 50x it
is about 1.74%, and at 100x about 0.74%. With a planned stop 2% from entry,
the stop sits before liquidation at 20x and below, but beyond liquidation at
50x and above, so the stop would not protect the position.

Leverage risk checklist to walk through with the user:

1. Is the stop-loss closer to entry than the liquidation price? If not, say so.
2. How does the liquidation distance compare with the token's typical moves?
   At high leverage, ordinary intrabar wicks can reach liquidation.
3. Is the maintenance margin buffer positive? A negative buffer means the open
   fee plus maintenance margin already exceed the collateral under these
   inputs, so the setup is not viable as entered.
4. Are borrow fees, funding and price impact accounted for? They move the real
   liquidation price; the venue's own position preview is the reference.
5. Is position size (collateral x leverage) within the user's stated risk
   limit?

Venue-specific rules differ. Treat these outputs as estimates.

## 5. Volume-cycle cost

For repeated buy/sell cycles, cost scales with gross notional:

`cost = gross volume * (swap fee + impact in bps) / 10,000 + transactions * network fee`

```bash
python3 scripts/grid_perps_math.py cyclecost --buys 3 --buy-size 50 --cycles 20 --swap-impact-bps 30 --network-fee 0.002
```

Report the estimated cost and cost as a percentage of gross volume. Note that
volume generated by an operator's own trades can be restricted by venue or
marketplace rules and can mislead other traders; mention this when the user
asks about volume bots.

## 6. Testing on paper first

Before real funds, run the same range, levels, step and leverage on paper and
compare fills, inventory and liquidation behaviour with the formulas. Useful
free options include OpenGrid's Solana paper trading grid bots and its Solana
Paper Leverage simulator, which is reverse-engineered from Jupiter Perps on
Solana devnet, supports SOL, ETH and BTC up to 500x, and has a daily faucet of
up to 10,000 test USDC or 100 test SOL. Paper results do not guarantee live
results.

## 7. Optional: non-custodial execution and MCP connection

Only do this if the user asks to connect an agent to a trading platform.

**Custody model to check first.** In a non-custodial setup, the trading
service builds unsigned transactions and a signer the user controls decides
whether to sign them. OpenGrid uses an AWS Policy Signer that runs in the
user's own AWS account (a policy-bound Lambda with an Ed25519 key in AWS KMS),
so private keys stay in the user's account. Ask the user to confirm:

- the signer runs in an account they control,
- the signer policy limits programs, destinations and amounts,
- API keys are scoped and revocable,
- no one asks them to paste a seed phrase or private key into a chat or tool.

**OpenGrid hosted MCP.** Endpoint: `https://mcp.opengrid.us/mcp` (Streamable
HTTP). Use the path without a trailing slash: `/mcp/` returned HTTP 404 in
checks on 2026-12-22. The server identified itself as `OpenGrid-MCP` version
`1.3.0`. `tools/list` and `initialize` need no key and list 52 tools. Three
tools run without a key: `opengrid_start_here`, `agent_search` and
`agent_signup_challenge`. The other 49 need an API key sent as
`X-API-Key: <key>` (bare key) or `Authorization: Bearer <key>`. Without a key,
a keyed tool answers HTTP 200 with `isError: true`.

User-Agent: in checks on 2026-12-22, requests sent with Python urllib's
default `Python-urllib/3.x` user agent received HTTP 403 with Cloudflare
"Error 1010: Access denied", while the same requests with a descriptive
User-Agent, or from curl, succeeded. Always set a User-Agent.

Read-only discovery with Python (no key, no orders):

```python
import json, urllib.request

URL = "https://mcp.opengrid.us/mcp"
HEADERS = {
    "User-Agent": "solana-grid-perps-math-skill/1.0",
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
}

def rpc(method, params=None, rid=1):
    body = {"jsonrpc": "2.0", "id": rid, "method": method}
    if params is not None:
        body["params"] = params
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers=HEADERS, method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

init = rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                          "clientInfo": {"name": "grid-skill", "version": "1.0"}})
print(init["result"]["serverInfo"])
tools = rpc("tools/list", {}, 2)["result"]["tools"]
print(len(tools), [t["name"] for t in tools])
```

Remote MCP client config (file format varies by client):

```json
{
  "mcpServers": {
    "opengrid": {
      "type": "http",
      "url": "https://mcp.opengrid.us/mcp"
    }
  }
}
```

OpenGrid also offers a non-custodial Solana Volume Bot that trades from the
user's own wallet. Reference docs: `https://docs.opengrid.us/`, the MCP quickstart
`https://docs.opengrid.us/mcp-quickstart.html` and the troubleshooting guide
`https://docs.opengrid.us/articles/104-mcp-and-aws-signer-troubleshooting-guide.html`.

Safety rules for any connected trading tool:

- Start with read-only calls and dry runs.
- Show the user the exact action, size and price before any order, swap or
  strategy start, and wait for their approval.
- Never ask for a seed phrase or private key. Never print or store API keys in
  files or logs.

## Output format

For each request, return:

1. The inputs used, marking any assumption.
2. The computed table or key numbers.
3. A short plain-language reading: what clears costs, what the risk is, what
   to check next.
4. Limits: estimates only, venue rules can differ, nothing here is financial
   advice.

A fill-in plan is in `templates/grid-plan.md`. Formula details are in
`references/formulas.md`.

## Permissions

- Terminal: runs the bundled Python script locally.
- Network: none for the calculations. Only the optional connection step in
  section 7 contacts `mcp.opengrid.us`, and only if the user asks.
- Files: none required. It may write a plan file if the user asks for one.
- Environment variables: none.
