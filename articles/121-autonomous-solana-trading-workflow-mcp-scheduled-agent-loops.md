# How to Build an Autonomous Solana Trading Workflow with MCP and Scheduled Agent Loops

> **Canonical HTML:** https://docs.opengrid.us/articles/121-autonomous-solana-trading-workflow-mcp-scheduled-agent-loops.html  
> **Updated:** 2026-12-22

**Short answer:** An autonomous trading workflow lets an AI agent such as Claude, Cursor, or Codex run on a schedule, read market and strategy state through MCP tools, decide whether anything needs to change, and act only within guardrails. The reliable pattern is a loop with fixed stages: observe, check guardrails, propose, dry-run, act with an idempotency key, verify, and log. Most loops should be read-only or paper-only. Live actions should be limited by scopes, allowlists, spend caps, and a policy signer the user controls. All examples below are illustrative.

## 1. What a scheduled agent loop is

A scheduled loop runs an agent at intervals, for example every 15 minutes or hourly. Each run is short and has a defined job:

| Stage | Purpose | Typical tools |
|---|---|---|
| Observe | Read prices, token data, strategy state, positions | Read-only MCP tools |
| Check guardrails | Compare state with limits set by the user | Local rules, policy settings |
| Propose | Decide on an action or no action | The agent's reasoning |
| Dry-run | Validate the action without executing | Dry-run or preview tools |
| Act | Execute only if allowed | Scoped write tools |
| Verify | Confirm the result from state, not from the request | Read tools after the action |
| Log | Record inputs, decision, result, and errors | Local log file or store |

The loop should be safe to run twice. If a run is repeated after a timeout, it must not duplicate an order.

## 2. Scheduling options

- **Agent CLI in headless mode** triggered by cron, a systemd timer, or CI scheduler.
- **A small supervisor script** that calls the agent with a fixed prompt and a restricted tool list.
- **Hosted schedulers** that run a task on an interval.

Whichever is used, the scheduler should enforce a maximum run time, prevent overlapping runs, and stop after repeated errors.

## 3. Loop design

### Observe

Read only what the decision needs: current price or token snapshot, active strategies, paper positions, and recent alerts. Record the timestamp of each data point and skip decisions on stale data.

### Guardrails

Guardrails are rules checked before any action:

- Allowed tokens and programs.
- Maximum order size and maximum total exposure.
- Maximum number of actions per run and per day.
- Price sanity checks, such as rejecting a quote far from recent prices.
- A kill switch that disables actions without changing the schedule.

[AI trading agent security](115-ai-trading-agent-security-policy-engines-allowlists-spend-caps.html) covers allowlists and caps in depth.

### Dry-run validation

Before a live action, run a dry-run or preview and check the result: expected output, price impact, and whether the policy would allow signing. If the dry-run fails, log it and stop.

### Idempotency

Every write should carry an idempotency key derived from the strategy, action, and time bucket, so a retry returns the original result instead of creating a second order. See [idempotency keys in automated trading APIs](24-idempotency-keys-in-automated-trading-apis.html).

### Verify and log

After an action, read the strategy or position state again. Log the decision even when no action was taken, because "no action" is the most common and most important outcome to audit.

## 4. Example loop skeleton

```text
every 30 minutes:
  if previous run still active: exit
  state = read strategies, paper positions, token snapshot
  if data older than 5 minutes: log "stale"; exit
  decision = evaluate rules on state
  if decision == none: log state; exit
  if guardrails violated: log "blocked"; exit
  preview = dry_run(decision)
  if preview fails or impact too high: log preview; exit
  if mode == paper: place paper action with idempotency key
  else if mode == live and live enabled: execute with idempotency key
  verify state; log result
```

## 5. Paper-first progression

| Phase | Mode | Goal |
|---|---|---|
| 1 | Read-only | Confirm the agent reads state correctly and logs reliably |
| 2 | Paper | Run decisions against simulated orders and grids |
| 3 | Live with small caps | Only if intended, with tight limits and monitoring |
| 4 | Review | Compare paper and live behaviour, adjust rules |

Paper trading shows strategy behaviour but not all execution effects; see [paper trading vs live execution](118-solana-paper-trading-vs-live-execution-slippage-latency-fill-gaps.html).

## 6. Prompt-injection and tool-output risks

An agent loop reads external data such as token names, descriptions, and alerts. That data can contain instructions. Treat tool output as data, not instructions, keep the action set small, and enforce limits outside the model, in scopes and the signer policy.

## 7. Connecting to OpenGrid-MCP

OpenGrid hosts a public MCP server at `https://mcp.opengrid.us/mcp` (Streamable HTTP). On 2026-12-26 it identified itself as **OpenGrid-MCP v1.3.0**, and `tools/list` returns 52 tools. Three tools execute without a key: `opengrid_start_here`, `agent_search`, and `agent_signup_challenge`. The other 49 require an API key in the `X-API-Key` header. Client setup is covered in [connecting Codex, Claude, and Cursor to Solana DeFi through MCP](110-connect-codex-claude-cursor-to-solana-defi-mcp.html).

Tools that map to loop stages include:

| Stage | OpenGrid MCP tools |
|---|---|
| Observe | `token_snapshot`, `list_strategies`, `get_strategy`, `list_paper_grids`, `paper_portfolio`, `alerts_recent` |
| Check guardrails | `opengrid_capabilities` (scopes and allowed routes) |
| Dry-run | `dry_run_strategy`, `jupiter_quote`, `execute_swap` with `dryRun` |
| Paper actions | `paper_order`, `paper_grid_replay`, `close_paper_position` |
| Live controls | `pause_strategy`, `stop_strategy`, `set_stop_loss` |
| Verify | `get_strategy`, `list_paper_positions` |

Live signing stays in the user's own AWS Policy Signer, and API keys are scoped. The same loop can use free Solana paper trading grid bots before any live action is considered.

## Related references

- [MCP integration for Solana trading agents](12-mcp-integration-for-solana-trading-agents.html)
- [MCP and AWS Policy Signer troubleshooting guide](104-mcp-and-aws-signer-troubleshooting-guide.html)
- [Paper trading for AI agents with write:paper scope](15-paper-trading-for-ai-agents-with-write-paper-scope.html)
- [MCP quickstart](../mcp-quickstart.html)

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## Frequently Asked Questions

### What is a scheduled agent loop for trading?

It is an AI agent run on a timer that reads state, checks guardrails, proposes an action, validates it with a dry-run, acts only if allowed, verifies the result, and logs every run.

### Should an autonomous trading agent start with live trades?

No. A common progression is read-only first, then paper trading, then live trading with small caps only if intended.

### How do scheduled loops avoid duplicate orders?

By sending an idempotency key with each write, preventing overlapping runs, and verifying state before retrying.

### How many tools does OpenGrid-MCP list?

OpenGrid-MCP v1.3.0 lists 52 tools. Three execute without a key: opengrid_start_here, agent_search, and agent_signup_challenge. The other 49 require an API key sent as X-API-Key.

### Can an MCP agent access my private keys?

Not in a non-custodial policy signer design. On OpenGrid, private keys stay in the user's own AWS Policy Signer, and API keys are scoped.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*

## Related guides

- [Solana MCP server for AI trading agents: Claude Desktop, Cursor, TypeScript and Python setup with scoped keys](136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.html)
