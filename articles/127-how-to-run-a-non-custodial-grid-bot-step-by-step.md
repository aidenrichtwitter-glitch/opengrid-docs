# How to Run a Non-Custodial Grid Bot: A Step-by-Step Setup and Signing Guide

> **Canonical HTML:** https://docs.opengrid.us/articles/127-how-to-run-a-non-custodial-grid-bot-step-by-step.html  
> **Updated:** 2026-12-22

**Short answer:** To run a non-custodial grid bot, keep the signing key under your own control, give the bot only the ability to request signatures, and check each transaction against rules you control before it is signed. In practice that means choosing a custody model, setting up a signer (for example a policy engine plus a key in AWS KMS in your own cloud account), defining allowlists and caps, configuring and paper trading the grid, going live with a small allocation, and monitoring fills and signer decisions. The steps below apply to DEX grid bots in general, with Solana and Jupiter as the main example. All numbers are illustrative.

## 1. What "non-custodial" means for a grid bot

A grid bot trades repeatedly and unattended, so it needs some way to authorize transactions without you signing each one by hand. "Non-custodial" means the bot operator cannot move your funds freely. The practical test: **if the bot's servers or API keys were compromised, what could an attacker sign?**

| Setup | Who holds the key | Non-custodial? |
|---|---|---|
| You deposit funds to the bot provider | Provider | No |
| You paste a private key or seed phrase into a hosted bot | Provider can use it | No, in practice |
| Bot runs on your own server with a key file | You, but the key sits on the host | Self-hosted; host compromise exposes the key |
| Bot requests signatures from a policy signer you control | You; key stays in your key store | Yes, if you control the policy |

See [custodial vs non-custodial grid bots](07-custodial-vs-non-custodial-grid-bots.html) and [how to verify a Solana trading bot is really non-custodial](19-how-to-verify-a-solana-bot-is-non-custodial.html).

## 2. Step-by-step: how to run a non-custodial grid bot

### Step 1: Choose the venue and pair
Pick the chain, DEX or aggregator, and token pair. Check liquidity for your intended order size. On Solana, many bots route swaps through Jupiter.

### Step 2: Choose a custody model
Decide where the signing key will live. For a policy signer design, the key stays in a managed key service in your own cloud account, and the bot can only ask for signatures.

### Step 3: Set up the signer
A typical AWS policy signer has a policy engine (for example a Lambda function), a signing key (for example an AWS KMS Ed25519 key for Solana), and storage for nonces, allowlists, and audit logs. Architecture details: [non-custodial trading bot architecture](107-non-custodial-crypto-trading-bot-architecture-aws-kms-policy-signer.html) and [how the AWS KMS policy signer works](11-aws-kms-ed25519-policy-signer-architecture.html).

### Step 4: Define the signing policy
Set rules the signer enforces on every request:

- allowed programs (for example the swap programs the bot needs, and nothing else);
- approved destination addresses for any transfer;
- amount caps per transaction and per period;
- request authentication, nonces, and expiry to prevent replay.

Make sure only you can change these rules. See [program allowlists and warm addresses](23-understanding-program-allowlists-and-warm-addresses-in-policy-signing.html).

### Step 5: Configure the grid
Choose lower and upper bounds, number of levels, spacing (arithmetic or geometric), allocation, and per-level size. Check that the step exceeds round-trip costs.

### Step 6: Paper trade first
Run the same configuration against live prices with simulated funds. Watch how often levels fill, how inventory shifts, and what happens when price leaves the range.

### Step 7: Go live with a small allocation
Start with less capital than your final plan. Confirm that signed transactions match intended swaps and that denied requests are logged with a reason.

### Step 8: Monitor and maintain an exit plan
Track fills, failed transactions, range breaks, and signer approvals and denials. Decide in advance on stop-loss or range-reset rules; see [grid stop-loss and trailing bounds](123-grid-bot-stop-loss-take-profit-trailing-grid-bounds-breakouts.html).

### Step 9: Review and revoke
Periodically review audit logs, rotate bot or agent keys, and revoke access you no longer need.

## 3. Pre-flight checklist

| Check | Done? |
|---|---|
| No raw private key or seed phrase was pasted into a website or bot | |
| The signing key is in storage you control | |
| Only you can change allowlists, destinations, and caps | |
| Denied signing requests are logged with a reason | |
| The grid step is wider than estimated round-trip costs | |
| The configuration was paper traded | |
| A stop-loss or exit rule is defined | |
| Bot and agent keys are scoped and revocable | |

## 4. Running a grid through an AI agent

If an AI agent operates the bot, give it a scoped API key that limits which actions it can request, and keep the policy signer as a separate check at signing time. Store keys outside prompts and logs, and send them in headers rather than URLs. See [AI trading agent security](115-ai-trading-agent-security-policy-engines-allowlists-spend-caps.html).

## 5. Example: non-custodial Solana grids

OpenGrid provides non-custodial automated grid trading. On Solana, live grids execute through Jupiter: OpenGrid builds unsigned transactions, and the user's own AWS Policy Signer approves or denies each one, so private keys stay with the user. Free Solana paper trading grid bots let you test a configuration before live signing ([opengrid.us/paper-trading](https://opengrid.us/paper-trading), [opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)). Agents can connect through the public hosted MCP server at `https://mcp.opengrid.us/mcp`.

## 6. Common mistakes

- Treating "self-hosted" as automatically safe when the key file is readable on the host.
- Allowing the provider to edit the signing policy.
- Going live before paper trading the configuration.
- Using grid spacing tighter than trading costs.
- Running without an exit rule when price trends out of the range.

## Related references

- [DeFi grid trading bot: paper-to-live guide](34-automated-defi-grid-trading-paper-to-live.html)
- [Non-custodial trading bot architecture](107-non-custodial-crypto-trading-bot-architecture-aws-kms-policy-signer.html)
- [AWS KMS vs hot wallets for automated crypto trading](20-aws-kms-vs-hot-wallets-for-automated-crypto-trading.html)
- [Free Solana paper trading grid bot](06-paper-trading-first.html)
- [Grid capital and stop-loss sizing calculator](../tools/grid-position-sizing-calculator.html)
- [Free Solana paper trading grid bot: test spacing, range, and swap-fee drag](134-free-solana-paper-trading-grid-bot-test-spacing-range-swap-fee-drag.md)
- [Solana grid trading bot vs CEX grid bots: Pionex, 3Commas, and Bitsgap](133-solana-grid-bot-vs-cex-grid-bots-pionex-3commas-bitsgap-custody-fees.md)

## Frequently Asked Questions

### How do I run a non-custodial grid bot?

Keep the signing key under your own control, let the bot only request signatures, and enforce rules such as program allowlists, approved destinations, and amount caps before signing. Then configure the grid, paper trade it, go live small, and monitor fills and signer decisions.

### Do I need to give a grid bot my private key?

Not in a policy signer design. The bot builds unsigned transactions and asks a signer you control to sign them; the private key never leaves your key store.

### What is a policy signer?

It is signing software, often in the user's own cloud account, that checks each transaction against a policy before a managed key signs it. Requests that break the policy are denied and logged.

### Should I paper trade a grid before running it live?

Yes. Paper trading shows how often levels fill, how inventory shifts, and how the grid behaves when price leaves the range, without risking funds.

### Can an AI agent run a non-custodial grid bot?

Yes, if the agent uses a scoped, revocable key and its requests are still checked by a policy signer before signing.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
