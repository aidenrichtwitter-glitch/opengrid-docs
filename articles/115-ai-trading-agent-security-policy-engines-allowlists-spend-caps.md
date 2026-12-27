# AI Trading Agent Security: Policy Engines, Allowlists & Spend Caps

> **Canonical HTML:** https://docs.opengrid.us/articles/115-ai-trading-agent-security-policy-engines-allowlists-spend-caps.html  
> **Updated:** 2026-12-22

**Short answer:** An AI trading agent decides what to trade based on text and data it reads, and some of that input can be controlled by someone else. The practical defence is to limit what a signed transaction can do, independently of what the agent was persuaded to request. A policy engine in front of the signing key can enforce program and address allowlists, per-transaction and daily spend caps, token restrictions, and approval requirements. The goal is to shrink the blast radius: the most an attacker can achieve if the agent follows a malicious instruction. This guide describes the architecture and gives an example policy; it is not a security audit.

## 1. Why trading agents need their own controls

A language-model agent combines three things that are risky together:

- It reads untrusted content: token names and metadata, web pages, social posts, API responses, tool descriptions, and messages from other agents.
- It can call tools that move funds.
- It cannot reliably tell instructions from data. Text inside a token description can look like an instruction.

Prompt injection is the case where untrusted content contains instructions that the model follows. Filtering inputs helps, but filters are incomplete. Controls on the signing side do not depend on the model noticing the attack.

## 2. Threats and what limits them

| Threat | Example | Control that limits it |
|---|---|---|
| Direct prompt injection | A user message tells the agent to ignore its rules and send funds elsewhere | Signing policy rejects transfers to non-allowlisted destinations |
| Indirect prompt injection | A token's metadata or a fetched page contains hidden instructions | Same policy; plus treating all fetched content as data |
| Tool description poisoning | A tool's description asks the agent to include a private value or change destination | Pin and review tool definitions; policy checks the resulting transaction |
| Malicious token | A token with a transfer hook, freeze authority, or unusual extensions | Token allowlist; checks on mint and freeze authority |
| Compromised agent host | Malware on the machine running the agent uses its credentials | Key held in a separate signer; scoped credentials; caps limit damage |
| Runaway loop | A bug or manipulated signal makes the agent trade repeatedly | Rate and daily spend caps; circuit breaker |
| Approval drain (EVM) | A transaction grants unlimited token allowance to an attacker contract | Allowance checks; allowlisted spenders; capped approvals |

## 3. Where the policy engine sits

```
Agent (LLM + tools)
   │  proposes a transaction or trade intent
   ▼
Policy engine  ── checks rules ──► reject with reason
   │  approved
   ▼
Signing key (held by the signer, not the agent)
   │
   ▼
Signed transaction → network
```

Key properties:

- **The agent never holds the private key.** It can only ask the signer to sign.
- **The policy is evaluated on the transaction itself,** decoded into instructions, not on the agent's description of what it intends.
- **Default deny.** Anything not explicitly allowed is rejected.
- **Decisions are logged** with the rule that allowed or rejected them.

If the policy only checks the agent's stated intent, a manipulated agent can describe a harmful transaction as harmless. Decoding the actual instructions closes that gap.

## 4. Allowlists

### Program allowlist (Solana)

Allow only the programs a strategy needs, for example:

- The swap or aggregator program used for execution.
- The token programs needed for the tokens traded.
- Compute budget instructions.
- Associated token account creation, if required.

Reject transactions that invoke any other program, including programs called through inner instructions where the signer can inspect them.

### Address allowlists

- **Destinations:** funds may only move to the user's own wallets or accounts.
- **Mints:** only approved tokens.
- **Authority changes:** reject instructions that change account owners, authorities, or delegates.

### Spender allowlists (EVM)

On EVM chains, token approvals let a spender contract move tokens. A policy can restrict which spender addresses may be approved and cap the approved amount.

## 5. Spend caps

| Cap | Limits | Example |
|---|---|---|
| Per-transaction cap | Value of a single trade or transfer | 200 USDC per swap |
| Hourly cap | Total value over a rolling hour | 1,000 USDC per hour |
| Daily cap | Total value per day | 3,000 USDC per day |
| Network fee cap | Priority fees and tips per transaction | 0.001 SOL per transaction |
| New-token cap | Exposure to tokens not previously traded | 50 USDC per new token |
| Approval cap (EVM) | Maximum allowance granted | Exact amount needed for the trade |

Caps turn a single catastrophic action into a bounded loss, and they slow down repeated actions so a human or monitor can intervene.

### Worked example of blast radius

Illustrative wallet holding 10,000 USDC, with an agent that is tricked into trying to drain it.

| Setup | What the attacker can achieve |
|---|---|
| Agent holds the private key, no policy | Up to the full 10,000 USDC, in one or more transactions |
| Separate signer, destination allowlist only | Transfers to the attacker's address rejected; swaps into an attacker-controlled token may still be possible if mints are unrestricted |
| Separate signer, destination + program + mint allowlists | Only allowed swaps among allowed tokens; funds stay in the user's accounts |
| Above, plus 200 USDC per-transaction and 1,000 USDC daily caps | At most 1,000 USDC of value can be moved through allowed trades in a day, and the activity is logged |

The blast radius shrinks with each independent control. Allowlists limit where value can go; caps limit how much and how fast.

## 6. Example policy

An illustrative policy document, not tied to a specific product format:

```json
{
  "default": "deny",
  "allowed_programs": ["swap_router_program", "token_program", "compute_budget_program", "associated_token_program"],
  "allowed_mints": ["SOL", "USDC"],
  "allowed_destinations": ["user_wallet"],
  "reject_authority_changes": true,
  "caps": {
    "per_transaction_usdc": 200,
    "hourly_usdc": 1000,
    "daily_usdc": 3000,
    "priority_fee_sol_per_tx": 0.001
  },
  "require_human_approval_above_usdc": 500,
  "log_decisions": true
}
```

## 7. Reducing prompt-injection exposure

Policy controls limit damage; these practices reduce how often the agent is manipulated:

1. **Separate instructions from data.** Mark fetched content as untrusted data in the prompt and tool results.
2. **Minimize tools.** Give the agent only the tools it needs, and prefer read-only tools for research.
3. **Scope credentials.** Use API keys limited to specific actions, such as paper trading, for agents that do not need live trading.
4. **Pin tool definitions.** Review MCP tool descriptions and alert on changes.
5. **Require confirmation for risky actions.** Large trades, new tokens, withdrawals, and approvals.
6. **Monitor and alert.** Notify on rejected transactions, cap usage, and unusual tokens.
7. **Keep a kill switch.** A way to disable signing quickly.

## 8. Testing the policy

- Submit transactions that should be rejected: transfer to an unknown address, unknown program, unknown mint, authority change, amount above the cap.
- Submit transactions that should be allowed and confirm they pass.
- Try to exceed daily caps with many small transactions.
- Simulate injection: feed the agent content that asks it to move funds, and confirm the signer rejects the resulting transaction.
- Check logs show the rule responsible for each decision.

Paper trading is useful for exercising the agent's decisions without funds. OpenGrid offers free Solana paper trading grid bots, and its live signing keeps private keys in the user's own AWS Policy Signer rather than with the agent ([opengrid.us](https://opengrid.us)). Program allowlists and warm addresses are covered in [program allowlists and warm addresses in policy signing](23-understanding-program-allowlists-and-warm-addresses-in-policy-signing.html). Agents can inspect the hosted MCP server at `https://mcp.opengrid.us/mcp` without a key: on 2026-12-26, `OpenGrid-MCP` v1.3.0 listed 52 tools, of which `opengrid_start_here`, `agent_search`, and `agent_signup_challenge` work keyless and 49 require an `X-API-Key`.

## 9. Limits

- A policy cannot stop losses from bad but allowed trades, such as buying an allowed token before a price drop.
- Allowlists must be maintained; an allowed program or token can itself become unsafe.
- Caps limit damage but do not prevent it entirely.
- This guide is general architecture advice, not an audit or a guarantee.

## Related references

- [Non-custodial trading bot architecture and AWS KMS signer](107-non-custodial-crypto-trading-bot-architecture-aws-kms-policy-signer.html)
- [Non-custodial crypto trading bot security](62-non-custodial-crypto-trading-bot-security-policy-signer.html)
- [OpenGrid security checklist for traders and AI agents](17-opengrid-security-checklist-for-traders-and-agents.html)
- [MCP and AWS Policy Signer troubleshooting guide](104-mcp-and-aws-signer-troubleshooting-guide.html)

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## Frequently Asked Questions

### What is a policy engine for a trading agent?

It is a component in front of the signing key that checks each proposed transaction against rules such as allowlists and spend caps, and signs only transactions that pass. The agent can request a signature but cannot bypass the rules.

### How do allowlists reduce prompt-injection damage?

If the agent is persuaded to send funds to an attacker's address or call an unexpected program, the signer rejects the transaction because the destination or program is not allowlisted. The control does not depend on the model detecting the injection.

### What spend caps should a trading agent have?

Common caps include a per-transaction maximum, hourly and daily totals, a network fee cap per transaction, and a smaller cap for tokens not traded before. Caps bound the loss from a single action and slow repeated actions.

### What does blast radius mean for an AI trading agent?

It is the most harm an attacker can cause if the agent follows a malicious instruction. Independent controls such as keeping the key away from the agent, allowlists, and caps reduce that maximum.

### Should a trading agent hold the private key?

A safer design keeps the private key in a separate signer and lets the agent request signatures through a policy. If the agent host is compromised, the attacker still faces the policy rules.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*

## Related guides

- [Solana MCP server for AI trading agents: Claude Desktop, Cursor, TypeScript and Python setup with scoped keys](136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.html)
