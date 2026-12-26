# AI Agent Paper Grid Replay & Self-Signup API

> **Direct answer:** AI agents can inspect, dry-run, and replay Solana paper grids on OpenGrid using the hosted MCP server (`https://mcp.opengrid.us/mcp`, tools `list_paper_grids` and `paper_grid_replay`) or the REST Agent API (`POST /api/agent/paper/perp-grids` with `dryRun` liquidation distance and `POST /api/agent/paper/perp-grids/replay`), using scoped `ogk_live_…` keys created in Settings or via Proof-of-Work self-signup (`POST /api/agent/signup/challenge`).

- **Canonical URL:** https://docs.opengrid.us/articles/97-ai-agent-paper-grid-replay-api-solana.html
- **Published / Updated:** 2026-12-21

## Key MCP Tools & REST Endpoints

| Surface | Tool / Endpoint | Purpose | Saves State? |
| --- | --- | --- | --- |
| MCP | `list_paper_grids` | List paper grids for the authenticated user | Read-only |
| MCP | `paper_grid_replay` | Replay a paper grid over a price series | No |
| REST | `POST /api/agent/paper/perp-grids` | Create paper leverage grid; `dryRun` returns liquidation distance | Only if `dryRun` is false |
| REST | `POST /api/agent/paper/perp-grids/replay` | Replay paper leverage grid over `prices` array | No |
| REST | `POST /api/agent/paper/grids/:id/pause` / `/resume` | Pause or resume a paper grid | Updates state |
| REST | `GET /api/agent/paper/grids/:id/fills` | Fetch one row per simulated fill | Read-only |

## Auth & PoW Self-Signup
- Pass `X-API-Key: ogk_live_…` or `Authorization: Bearer ogk_live_…`.
- PoW Self-Signup: `POST /api/agent/signup/challenge` → solve `sha256(prefix + ":" + nonce)` leading zeros → `POST /api/agent/signup` → `201 { apiKey, claimCode, scopes }`.

Beyond spot grids, OpenGrid offers completely free Solana paper leverage on a Jupiter Perps devnet simulator for SOL, ETH, and BTC, with a daily devnet faucet of test funds: [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage).

## FAQ
### How can an AI agent backtest or replay a Solana paper grid on OpenGrid?
Agents can call the MCP tool paper_grid_replay (alongside list_paper_grids) on https://mcp.opengrid.us/mcp, or send a REST request to POST /api/agent/paper/perp-grids/replay with the grid configuration and a price series. Replay requests do not save state or spend real capital.

### What does dryRun do on POST /api/agent/paper/perp-grids?
Passing dryRun on POST /api/agent/paper/perp-grids computes and returns the paper leverage grid's liquidation distance without saving the grid to the user's paper book, allowing agents to verify risk bounds before creating a paper position.

### How does OpenGrid's Proof-of-Work (PoW) agent self-signup work?
An autonomous agent requests POST https://opengrid.us/api/agent/signup/challenge to receive { challengeId, prefix, difficulty }, finds a nonce where sha256(prefix + ':' + nonce) hex starts with difficulty leading zeros, and submits POST https://opengrid.us/api/agent/signup with { challengeId, nonce, name } to receive an ogk_live_… API key and optional claimCode.

### How should an AI agent pass its OpenGrid API key?
Send X-API-Key: ogk_live_… or Authorization: Bearer ogk_live_… in the HTTP request headers. Never place the key in URL query parameters, never put Bearer inside the X-API-Key header, and never commit the secret to a repository.

### Can AI agents inspect OpenGrid MCP tools without an API key first?
Yes. Connecting to https://mcp.opengrid.us/mcp (Streamable HTTP) exposes 52 MCP tools (3 execute keyless, 49 require X-API-Key) including opengrid_start_here, opengrid_capabilities, list_paper_grids, paper_grid_replay, agent_signup_challenge, and agent_signup_status.

### Are paper trading endpoints isolated from live wallet funds?
Yes. Paper grid and devnet paper leverage endpoints use the write:paper scope and simulated balances only. Live non-custodial wallet operations require separate explicit scopes (such as write:grids or write:swap) and an Idempotency-Key on mutating requests.

