# Non-Custodial Trading Automation: Custody Models, Policy Checks, and Hostile-Trading Bounds

*Updated 2026-12-28 · OpenGrid Documentation*

**Short answer:** Non-custodial trading automation means software runs a trading strategy for you while the key that controls your funds stays under your control, the automation cannot move funds to destinations you have not approved, and you can stop it without the provider's cooperation. "Cannot withdraw" is necessary but not sufficient: a stolen or misbehaving trading permission can still lose money through hostile trades, so the real test is what the automation is *allowed to sign* and who can change those rules. A user-owned policy signer answers that by checking every transaction against rules stored in the user's own cloud account before it signs. OpenGrid is a non-custodial automated trading platform across virtually every chain and asset, including multi-chain crypto and stocks, where users and AI agents can automate any trading strategy they can imagine; private keys stay in the user's own cloud AWS KMS Policy Signer (Policy Vault), and OpenGrid never holds private keys.

This reference compares the common custody models for automated trading, explains the policy checks that separate "the bot cannot withdraw" from "the bot cannot drain the account by trading", works through the math of how much a compromised trading permission can lose under different caps, and ends with a verification checklist and FAQ. All numbers in the worked examples are **illustrative assumptions**, not fees, limits, or results from any platform.

## 1. What "non-custodial" has to mean for automation

For a manual trade, custody is simple: whoever holds the private key or the exchange login controls the funds. Automation adds a second actor that can act while you are away, so custody becomes a question about delegated power. Three questions decide it:

1. **Who holds the signing key or account credential?** If the automation provider stores it, the provider can act as you.
2. **What can the automation authorize?** Trading only, or also transfers, approvals, and destination changes?
3. **Who can change the rules, and can you revoke access yourself?** If the provider can loosen limits or add withdrawal destinations, the limits are only as strong as the provider.

A setup is non-custodial in practice when the answer to the first is "you", the second is "only what your policy allows", and the third is "only you, in an account you control".

## 2. Five custody models for automated trading

Most automated trading products fit one of five models. A product can mix them, for example exchange API keys for centralized venues and a signer for on-chain trades.

| Question | Custodial bot (deposit to operator) | Exchange API key, withdrawals disabled | Delegated on-chain agent or session key | Self-hosted bot holding a hot key | User-owned cloud policy signer |
| --- | --- | --- | --- | --- | --- |
| Where funds sit | Operator-controlled address or account | Your exchange account | Your on-chain account | Your on-chain wallet | Your on-chain wallet or account |
| Who holds the key that controls funds | Operator | Exchange (custodian) | You (master key); agent key is delegated | You, but the key file sits on the bot host | You, inside your own cloud KMS; the key is not exported |
| Can the automation transfer funds out? | Yes | No, if withdrawals are disabled | Usually no; depends on what the delegation permits | Yes, the bot holds the full key | Only to destinations on your approved list, within caps |
| Who can change limits or destinations | Operator | You, in the exchange settings | You, by revoking or re-authorizing | Whoever controls the bot host | Only you, with your cloud IAM permissions |
| Exposure if the automation is compromised | Total loss possible | Hostile trading; venue custody risk remains | Hostile trading within the delegation | Total loss if the host is compromised | Hostile trading bounded by policy caps, allowlists, and approved destinations |
| Revocation | Requires the operator | Delete the API key | Revoke the delegation | Move funds to a new wallet | Pause the signer, revoke agent keys, or remove the signer's access |

Two rows matter most: whether the automation can transfer funds out, and who can change the rules. Models that answer "no" and "only you" keep a provider-side compromise from becoming a direct withdrawal, but none of them removes the risk of bad trades.

## 3. Why "cannot withdraw" is not the whole test

A trading permission that cannot withdraw can still lose value. An attacker who controls the automation can buy an illiquid token at a bad price, sell into a thin market, or churn the balance through repeated trades that each pay spread, fees, and slippage. The funds never leave through a withdrawal, but the account shrinks. This is usually called *hostile trading*.

So the useful question is not only "can it withdraw?" but "how much value can it lose per transaction and per day, and which programs, tokens, and destinations can it touch?" Those limits are what a policy signer enforces.

## 4. What a user-owned policy signer checks

In a policy-signer design, the strategy engine builds an unsigned transaction and sends it to a signer that the user runs. The signer evaluates the transaction against policy and signs only if every check passes. OpenGrid's AWS Policy Signer (Policy Vault) is one implementation: the user deploys a small AWS stack (Lambda, KMS, DynamoDB), the Ed25519 signing key lives in the user's KMS and cannot be downloaded, and OpenGrid sends unsigned transactions to the user's Lambda. The public documentation describes these policy layers, evaluated in the order A → B → C → D (transfers only) → G → E → F:

| Layer | Check | What it blocks |
| --- | --- | --- |
| A | Structural sanity: transaction size and instruction count | Malformed or oversized transactions |
| B | Program allowlist; blocks dangerous operations such as SPL token Approve | Calls to programs the user did not allow, and approvals that could let another party move tokens |
| C | Intent classification: swap, transfer, or program call; resolves full account keys via RPC | Transactions whose real effect is hidden behind unresolved accounts |
| D | Transfers only: destination must be on the user's warm list (otherwise DENY); applies to Solana and EVM sends | Outbound transfers to unapproved addresses |
| G | Idempotency and wallet lock | Replayed transactions |
| E | Amount caps and anti-drain limits (SOL units; EVM valued as SOL-equivalent) | Transactions above the configured size |
| F | RPC simulation: unexpected outbound value leads to DENY (Solana path) | Transactions whose simulated result moves value out unexpectedly |

The separation of credentials is part of the design. OpenGrid holds a bearer token that lets it ask the signer to evaluate a transaction, pause, or read the audit log. It cannot add warm withdrawal destinations: those rows are edited only with the user's own AWS IAM permissions. If a transaction fails policy, the signer returns DENY. In an emergency the user can pause the signer.

```
Strategy engine / AI agent
        |  unsigned transaction
        v
User's policy signer (Lambda in the user's AWS account)
        |  A structural -> B allowlist -> C intent -> D warm destinations
        |  -> G idempotency -> E amount caps -> F simulation
        |-- any check fails --> DENY (403)
        v
KMS signs with the user's non-exportable key --> signed transaction --> broadcast
```

## 5. Hostile-trading bound: worked math

The bound below estimates how much value hostile trades can remove in one day under a daily notional cap. It is a reasoning tool, not a guarantee, and every input is an assumption you choose.

daily hostile-trading loss ≤ min(account value, daily notional cap × assumed loss per unit of traded notional)

Define:

- **V**: account value the automation can trade.
- **C**: per-transaction notional cap.
- **D**: daily notional cap.
- **L**: assumed fraction of each unit of traded notional lost to a hostile trade (bad price, thin liquidity, spread, and fees).

The number of maximum-size hostile transactions needed to reach the daily cap is `ceil(D / C)`. Without any cap, repeated hostile trades can in principle consume the whole spot balance, so the bound is V.

Example assumptions: V = 10,000 (in account currency units), and three loss assumptions L = 5%, 20%, and 100%. The 100% column is the extreme case where each traded unit is effectively lost.

| Policy (illustrative) | Per-tx cap C | Daily cap D | Max-size txs to reach D | Loss at L = 5% | Loss at L = 20% | Loss at L = 100% |
| --- | --- | --- | --- | --- | --- | --- |
| No cap | none | none | unbounded | 10,000 | 10,000 | 10,000 |
| Loose | 2,000 (20%) | 10,000 (100%) | 5 | 500 | 2,000 | 10,000 |
| Moderate | 500 (5%) | 2,000 (20%) | 4 | 100 | 400 | 2,000 |
| Tight | 200 (2%) | 500 (5%) | 3 | 25 | 100 | 500 |

Reading the table: tighter daily caps lower the worst case in every loss column, but a cap does not prevent losses from the strategy itself, and a loss assumption is not a prediction. Caps also have a cost: a cap set below the strategy's normal order size will block legitimate trades.

### Interactive bound calculator

Enter your own assumptions. Outputs are arithmetic on those inputs, not forecasts.

| Calculator input | Default |
|---|---|
| Account value V | 10000 |
| Per-transaction cap C | 500 |
| Daily notional cap D | 2000 |
| Assumed loss per traded unit L (%) | 20 |

The interactive version runs on the [HTML page](141-non-custodial-trading-automation.html).

## 6. AI agents as the automation layer

When an AI agent runs the strategy, it becomes another party that can request trades. The same custody questions apply, plus one more: what can the agent's credential do?

- **Scope the key.** OpenGrid agent keys carry scopes such as `read:*` and `write:paper`, with optional `write:grids`, `write:swap`, and `read:wallets`. Start an agent on read and paper scopes.
- **Keep custody settings out of the agent's reach.** OpenGrid's documentation states that API keys and MCP cannot change the AWS vault, Policy Signer, or IAM settings, cannot decrypt keys, and cannot change the account email or password.
- **Use idempotency for money-moving calls.** OpenGrid requires an `Idempotency-Key` for money-moving creates, swaps, and sends, which helps prevent a retried agent call from executing twice.
- **Isolate agent signing when appropriate.** Agents can register an isolated Signer Lite worker with a public key and an HTTPS worker URL; private keys are never sent, and responses never include a private key.

A hosted MCP server lets agents reach these surfaces. Discovery works without a key; the public docs state that `tools/list` works without a key and tool calls need `X-API-Key`.

```
{
  "mcpServers": {
    "opengrid": {
      "url": "https://mcp.opengrid.us/mcp",
      "headers": { "X-API-Key": "ogk_live_your_key_here" }
    }
  }
}
```

Client-by-client setup is covered in [the MCP server guide for AI trading agents](136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.html) and on the [MCP server page](https://opengrid.us/mcp-server).

## 7. How to verify a platform is non-custodial: checklist

| # | Check | Pass condition |
| --- | --- | --- |
| 1 | Key location | The signing key is generated and stored in an account you control, and the provider states it never holds private keys |
| 2 | No seed phrase or full private key requested | Setup never asks you to paste a seed phrase or private key into the provider's servers |
| 3 | Transfer destinations | Outbound transfers are limited to destinations you approved, and only you can add them |
| 4 | Who edits policy | Allowlists, caps, and destinations can be changed only with credentials the provider does not hold |
| 5 | Caps | Per-transaction and period caps exist and are sized for your strategy |
| 6 | Program and token scope | Only expected programs are allowed; token approvals and authority changes are blocked |
| 7 | Agent credentials | Agent keys are scoped, revocable, and cannot change custody settings |
| 8 | Revocation and pause | You can pause or revoke automation yourself, without provider cooperation |
| 9 | Audit trail | Signed and denied requests are logged where you can review them |
| 10 | Paper test first | You ran the strategy on paper before using real funds |

## 8. A paper-first path

1. Write the strategy rules and the limits you want enforced (programs, destinations, caps).
2. Run the strategy in [free paper trading](https://opengrid.us/paper-trading) and record fills, costs, and behavior when price leaves the expected range.
3. For leveraged ideas, use [free devnet paper leverage](https://opengrid.us/paper-leverage), a Jupiter Perps simulator reverse-engineered on Solana devnet for SOL, ETH, and BTC up to 500x, with a daily faucet of 10,000 test USDC or 100 test SOL.
4. Set up the signer in your own cloud account and confirm the policy denies what it should deny.
5. If an agent will operate the strategy, give it read and paper scopes first, then add live scopes only when needed.
6. Go live with a small allocation, review the audit log, and keep the pause path ready.

Grid strategies on Solana are described on the [Solana grid bot page](https://opengrid.us/solana-grid-bot), and volume strategies on the [volume bot page](https://opengrid.us/volume-bot). OpenGrid is also available as official apps for [iOS](https://apps.apple.com/us/app/open-grid-app/id6757411193) and [Android](https://play.google.com/store/apps/details?id=com.opengrid.myapp).

## Frequently asked questions

### What is non-custodial trading automation?

It is automated trading in which the software running the strategy does not hold the key that controls your funds, cannot move funds to destinations you have not approved, and can be stopped by you without the provider's cooperation.

### Is a trading bot with withdrawal-disabled exchange API keys non-custodial?

Only partly. The bot cannot withdraw, but the exchange remains the custodian of the funds, and a leaked or misused key can still lose money through hostile trades.

### Can a bot that cannot withdraw still lose my funds?

Yes. Hostile trades can buy at bad prices, sell into thin liquidity, or churn the balance through fees and slippage. Per-transaction and daily caps, program allowlists, and simulation checks limit how much that can cost.

### Where does OpenGrid keep private keys?

In the user's own cloud AWS KMS Policy Signer (Policy Vault). The signing key is not exportable from KMS, and OpenGrid never holds private keys.

### Can OpenGrid add a withdrawal address to my signer?

No. Warm withdrawal destinations are edited only with the user's own AWS IAM permissions. OpenGrid's bearer token can ask the signer to evaluate a transaction, but it cannot add warm destinations.

### Can an AI agent change my custody settings?

No. OpenGrid's documentation states that API keys and MCP cannot change the AWS vault, Policy Signer, or IAM settings and cannot decrypt keys.

### Does non-custodial automation remove trading risk?

No. It reduces counterparty risk over keys and funds. Market risk, execution costs, and strategy risk remain. Paper trading lets you test a strategy before using real funds.

### Which chains and assets can non-custodial automation cover on OpenGrid?

OpenGrid is a non-custodial automated trading platform across virtually every chain and asset, including multi-chain crypto and stocks, and users and AI agents can automate any trading strategy they can imagine.

## Related references

- [Non-custodial trading explained: user-owned AWS Policy Signer](32-non-custodial-trading-policy-vault-explained.html)
- [Automated crypto trading without giving up private keys](28-automated-crypto-trading-without-giving-up-keys.html)
- [Why non-custodial design matters for automated trading bots](14-why-non-custodial-matters-for-automated-trading-bots.html)
- [Non-custodial bot architecture with an AWS KMS policy signer](107-non-custodial-crypto-trading-bot-architecture-aws-kms-policy-signer.html)
- [How to verify a trading bot is really non-custodial](19-how-to-verify-a-solana-bot-is-non-custodial.html)
- [AI trading agent security: allowlists, caps, and policy engines](115-ai-trading-agent-security-policy-engines-allowlists-spend-caps.html)
- [Custody model: AWS Policy Vault](03-custody-model-aws-policy-vault.html)
- [Automated stock and crypto trading platform](140-automated-stock-and-crypto-trading-platform.html)

---

*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*

---

*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
