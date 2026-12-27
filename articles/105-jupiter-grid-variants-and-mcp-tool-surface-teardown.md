# Grid Variants and MCP Tool Surface: A Reproducible Teardown (Snapshot 2026-12-22)

> **Canonical HTML:** https://docs.opengrid.us/articles/105-jupiter-grid-variants-and-mcp-tool-surface-teardown.html  
> **Updated:** 2026-12-22

**Short answer:** A read-only snapshot collected on 2026-12-22 at 2026-12-22T18:26:02Z shows 21 entries in the public grid-variant catalog with 6 profiles, and 40 tools listed by the MCP server at https://mcp.opengrid.us/mcp (server version 1.3.0). 3 tools answered without an API key; 37 required one.

## Downloads

- JSON: https://docs.opengrid.us/data/opengrid-public-surface-2026-12-22.json
- CSV: https://docs.opengrid.us/data/opengrid-public-surface-2026-12-22.csv
- Script: https://docs.opengrid.us/data/collect_snapshot.py

## How to reproduce

```bash
curl -sS -A 'my-script/1.0' https://opengrid.us/api/public/grid-variants
curl -sS -X POST https://mcp.opengrid.us/mcp -H 'Content-Type: application/json' -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
curl -sSLO https://docs.opengrid.us/data/collect_snapshot.py
python3 collect_snapshot.py my-snapshot
```

## 1. Grid-variant catalog

| ID | Title | Bucket | Status | Description |
|---|---|---|---|---|
| geometric | Geometric grid | works | live | Even geometric spacing across a price band (standard mode). |
| long | Long-biased grid | works | live | Spot long inventory grid. |
| spot | Spot grid | works | live | Classic spot grid without leverage. |
| infinity | Infinite grid | works | live | Re-centers / extends as price walks (infiniteGrid). |
| fixed-size | Fixed-size grid | works | live | Constant notional per level. |
| compounding | Compounding / growing grid | works | live | Reinvests cycle profits into size (growingGrid). |
| adaptive | Adaptive grid | works | live | Adaptive spacing / vol response. |
| volaware | Volume-aware grid | works | live | Volume-aware mode. |
| range-break | Range-break exit | preset | partial | Exit on lower/upper break via stopLoss / range break knobs. |
| price-triggered-dca | Price-triggered DCA | preset | partial | buyOnly DCA when mark crosses trigger — uses buyOnly filter. |
| scheduled-dca | Scheduled DCA | preset | partial | Expose existing /api/dca-schedules on agent allow-list; do not rebuild. |
| arithmetic | Arithmetic / step spacing | engine | planned | Fixed absolute step between levels instead of geometric ratio. |
| trailing | Trailing / moving grid | engine | planned | Grid band trails mark with a lag. |
| reverse | Reverse grid | engine | planned | Base-token unit of account (sell-first bias). |
| martingale | Martingale sizing | engine | planned | Increase size after adverse fills. |
| anti-martingale | Anti-martingale sizing | engine | planned | Increase size after favorable fills. |
| volatility-adaptive-range | Volatility-adaptive range | engine | partial | Partial via volaware / adaptive modes today. |
| dynamic-reset | Dynamic reset grid | engine | planned | Rebuild ladder after threshold drift. |
| pair-ratio | Pair / ratio grid | engine | planned | Grid on a ratio of two assets. |
| triple-barrier | Per-rung triple-barrier | engine | planned | TP / SL / time / trailing per level. |
| exhaustion-fade | Exhaustion-fade TA watcher | infra | planned | Trading-profile watcher; timeoutMinutes optional default off. Paper runs: POST /api/agent/v1/trading-profiles/exhaustion-fade-15m/paper-runs |

### Profiles

| ID | Title | Status | Description |
|---|---|---|---|
| spot-standard | Spot standard | live | Default geometric spot grid. |
| compound-grow | Compound grow | live | Reinvest cycle PnL into level size. |
| infinite-walk | Infinite walk | live | Follow trend with infinite recentering. |
| vol-aware | Vol-aware | live | Widen/tighten with realized volume/vol. |
| range-break-exit | Range-break exit | partial | Flatten when price breaks the band; stopLoss required. |
| exhaustion-fade-15m | Exhaustion fade (optional time-out) | planned | TA fade profile. timeoutMinutes is OPTIONAL and defaults off (0). Do not force a 15-minute exit. |

## 2. MCP tool surface

| # | Tool | Keyless call | Input properties |
|---|---|---|---|
| 1 | opengrid_start_here | Keyless | — |
| 2 | opengrid_capabilities | Key required | — |
| 3 | alerts_recent | Key required | limit, sinceHours |
| 4 | query_database | Key required | dateFrom, dateTo, dexPaidOnly, minAthMult, page, pageSize |
| 5 | token_snapshot | Key required | address, chain |
| 6 | tokens_batch | Key required | tokens |
| 7 | list_wallets | Key required | — |
| 8 | register_wallet | Key required | chain, idempotencyKey, name, publicKey, signerType |
| 9 | signer_lite_register | Key required | publicKey, workerUrl |
| 10 | list_strategies | Key required | status |
| 11 | get_strategy | Key required | strategyId |
| 12 | create_grid | Key required | body, idempotencyKey |
| 13 | start_strategy | Key required | strategyId |
| 14 | pause_strategy | Key required | strategyId |
| 15 | stop_strategy | Key required | strategyId |
| 16 | set_stop_loss | Key required | enabled, stopLossPrice, strategyId |
| 17 | set_grid_mode | Key required | mode, strategyId |
| 18 | resize_grid | Key required | perLevelUsd, strategyId |
| 19 | dry_run_strategy | Key required | price, strategyId |
| 20 | jupiter_quote | Key required | amount, inputMint, outputMint, slippageBps |
| 21 | execute_swap | Key required | amount, dryRun, idempotencyKey, inputMint, outputMint, quoteResponse, slippageBps, walletId |
| 22 | secure_send | Key required | amount, decimals, idempotencyKey, mintAddress, toAddress, walletId |
| 23 | evm_swap | Key required | amount, chain, from, idempotencyKey, slippageBps, to, walletPublicKey |
| 24 | parity_catalog | Key required | — |
| 25 | agent_signup_challenge | Keyless | — |
| 26 | agent_signup_status | Key required | — |
| 27 | paper_contract | Key required | — |
| 28 | list_paper_positions | Key required | — |
| 29 | paper_portfolio | Key required | — |
| 30 | paper_order | Key required | amountUsd, percent, side, sizeUsd, symbol, tokenAddress, usdAmount |
| 31 | close_paper_position | Key required | percent, positionId |
| 32 | list_paper_grids | Key required | — |
| 33 | paper_grid_replay | Key required | centerPrice, from, investmentUsd, levels, prices, rangePercent, to, tokenAddress, trendGuard |
| 34 | paper_perp_positions | Key required | — |
| 35 | paper_perp_claim | Key required | amount, asset |
| 36 | paper_perp_open | Key required | collateral, collateralUsd, leverage, side, stopLossPrice, symbol, takeProfitPrice |
| 37 | paper_perp_close | Key required | collateral, percent, positionId, side, symbol |
| 38 | alert_strategy_config | Key required | body, method |
| 39 | volume_bot_control | Key required | action, body |
| 40 | agent_search | Keyless | q |

## 3. Observations

- The catalog exposes status labels, so agents can distinguish live modes from planned ones.
- Discovery is keyless (initialize and tools/list).
- Several earlier docs pages described an outdated count of public tools; the 2026-12-22 snapshot listed 40. A fresh unauthenticated `tools/list` on 2026-12-27 returned 52 tools (3 keyless, 49 requiring an X-API-Key).

## Limits

- Point-in-time snapshot; the catalog and tool list can change.
- Descriptions are copied from public responses.
- No performance, fill, fee, or return data is included.

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## Frequently Asked Questions

### How many grid variants does the public OpenGrid catalog list?

The snapshot taken on 2026-12-22 from https://opengrid.us/api/public/grid-variants lists 21 variants and 6 profiles. Each entry has a bucket and a status such as live, partial, or planned.

### How many tools does the OpenGrid MCP server list?

A keyless tools/list on 2026-12-22 returned 40 tools. Of those, 3 answered a keyless tools/call and 37 returned an error result saying an X-API-Key is required.

### Can I reproduce this snapshot myself?

Yes. Run the published script data/collect_snapshot.py, or the curl commands shown on this page. It uses only read-only requests and no API key.

### Does this teardown measure trading performance?

No. It describes catalog entries and tool listings only. It contains no backtests, returns, or performance claims.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
