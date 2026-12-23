# How to Run a Non-Custodial Grid Bot: Crypto Trading Bot Architecture with AWS KMS and Policy Signers

> **Canonical HTML:** https://docs.opengrid.us/articles/107-non-custodial-crypto-trading-bot-architecture-aws-kms-policy-signer.html  
> **Updated:** 2026-12-22

**Short answer:** To run a non-custodial grid bot, the signing key must stay under the user's control and the bot must only be able to request signatures that a policy approves. A non-custodial crypto trading bot can place trades automatically without the bot operator ever being able to move the user's funds freely. The usual architecture separates *requesting* a signature from *granting* one: the bot builds an unsigned transaction, and signing software controlled by the user checks it against a policy before a key held in the user's own key store, such as AWS KMS, signs it. Whether a bot is truly non-custodial depends on who can change that policy and who can export the key.

## 1. Custody models for automated trading bots

| Model | Where the signing key lives | Who can move funds | Main risk | Exchange API keys needed? |
|---|---|---|---|---|
| Custodial bot or exchange bot | The provider or exchange | The provider, within its own controls | Provider compromise, freeze, or insolvency | Sometimes; exchange bots trade inside the exchange account |
| API-key bot on a centralized exchange | The exchange holds the assets; the bot holds API keys | Anyone holding a key with withdrawal permission | Leaked keys with withdrawal rights | Yes |
| Hot-wallet bot on the user's machine or server | A key file or environment variable on a host | Anyone who can read that host | Host compromise exposes the raw key | No, for on-chain DEX trading |
| Delegated or session-key bot | User wallet plus a limited key granted to the bot | The bot, within the delegation's limits | Over-broad delegation; revocation gaps | No |
| Policy signer in the user's cloud account | A managed key service such as AWS KMS in the user's account | Only transactions the user's policy approves; key export depends on IAM | Weak policy, or IAM permissions that let others change it | No |

"Non-custodial" is not a single design. The useful question is: **if the bot operator, its servers, or its API keys were compromised, what could an attacker sign?**

## 2. The policy signer pattern

A policy signer puts the decision to sign inside infrastructure the user controls. A common AWS layout has three parts:

- **A policy engine**, for example an AWS Lambda function behind a Function URL, that receives unsigned transactions and decides whether to sign.
- **A managed signing key**, for example an AWS KMS asymmetric key. For Solana, that is an Ed25519 key. KMS performs the signature without returning the private key material to the caller.
- **State storage**, for example DynamoDB, holding nonces, approved destination lists, counters, and an audit log.

### Signing flow

```
1. Bot / strategy engine builds an unsigned swap transaction
2. Request -> user's policy signer endpoint
     headers: bearer token, nonce, expiry (TTL)
3. Signer authenticates the request and rejects replays (nonce) and stale requests (TTL)
4. Signer decodes the transaction and runs policy checks
5a. Approved -> KMS signs -> signed transaction returned -> broadcast
5b. Denied   -> structured audit reason returned, nothing signed
```

The strategy engine never needs the private key. It needs only permission to ask for a signature, and the signer decides.

## 3. Policy checks that matter

| Check | What it prevents | Failure if missing |
|---|---|---|
| Request authentication (bearer token) | Strangers submitting transactions to the signer | Anyone who finds the endpoint can request signatures |
| Nonce and TTL | Replaying an old approved request | A captured request could be resubmitted |
| Program allowlist | Invoking unexpected programs, such as token approvals or unknown contracts | A malicious payload could grant spending rights or call arbitrary code |
| Destination restrictions (warm addresses) | Sending funds to addresses the user never approved | Outbound transfers could drain funds to an attacker |
| Amount caps and anti-drain limits | A single request or a burst of requests moving too much value | Compromise of the request path could move large amounts quickly |
| Simulation before signing | Transactions whose actual effects differ from their stated intent | Hidden transfers or balance changes go unnoticed |
| Audit log of approvals and denials | Silent misuse | The user cannot see what was signed or refused, or why |

## 4. Who controls the policy?

A policy only protects the user if the bot operator cannot loosen it. In an AWS design, that comes down to IAM:

- The token the bot uses to request signatures should not be able to edit allowlists, destination lists, or caps.
- Changing those lists should require IAM permissions in the user's AWS account.
- KMS key policies should prevent exporting key material and restrict which roles can call sign.
- CloudTrail or equivalent logging should record KMS signing calls and IAM changes.

If the operator can change the policy, the setup behaves more like custody with extra steps, even if the key lives in the user's account.

## 5. Threat table

| Compromise | Hot-wallet bot | Policy signer in user's AWS account |
|---|---|---|
| Bot server breached | Raw key may be stolen; attacker can sign anything | Attacker can request signatures, but only for transactions the policy allows |
| Bot API key leaked | Depends on design; often full control | Requests possible within policy; key can be revoked |
| Malicious strategy or prompt injection against an AI agent | Agent with key access can sign arbitrary transactions | Agent requests are still checked against program, destination, and amount rules |
| User's AWS account compromised | Not applicable | Attacker with IAM control could change policy or key permissions; protect the AWS account itself |

No design removes all risk. A policy signer narrows what a compromised bot can do; it does not protect against a compromised user cloud account or a policy that is too permissive.

## 6. AI agents and signing

When an AI agent operates a bot, it usually authenticates with a scoped API key. Scopes limit which actions the agent can request, and a policy signer adds a second, independent check at signing time. Keys should be revocable, stored outside prompts and logs, and sent in headers rather than URLs.

## 7. Verification checklist: is a bot really non-custodial?

1. Where is the private key generated, and where is it stored?
2. Can the provider export, decrypt, or use the key without the user's policy?
3. Who can change the signing policy, allowlists, destination lists, and caps?
4. Are denied requests logged with a reason the user can read?
5. Can the user pause signing and revoke bot or agent keys?
6. Are withdrawals or outbound transfers restricted to user-approved destinations?
7. Does the bot need exchange API keys with withdrawal permissions?

## How to run a non-custodial grid bot with a policy signer

1. **Choose the venue and pair.** Pick the chain and token pair, and check liquidity for your order size.
2. **Set up the signer in your own account.** Use a policy engine and a managed signing key, such as AWS KMS, that you control.
3. **Define the policy.** Set allowed programs, approved destinations, and amount caps, and make sure only you can change them.
4. **Configure and paper trade the grid.** Set bounds, levels, spacing, and size, then run the configuration on paper.
5. **Go live small and monitor.** Start with a small allocation, review signed and denied requests, and keep an exit plan.

A fuller walkthrough is in [how to run a non-custodial grid bot, step by step](127-how-to-run-a-non-custodial-grid-bot-step-by-step.html). For the paper-to-live workflow, see [the DeFi grid trading paper-to-live guide](34-automated-defi-grid-trading-paper-to-live.html).

## 8. A reference implementation

OpenGrid uses this pattern for non-custodial automated grid trading: OpenGrid builds unsigned transactions, and the user's own AWS Policy Signer, a policy-bound Lambda with an Ed25519 KMS key in the user's AWS account, approves or denies each one. Solana execution is live via Jupiter; EVM DEX execution is gated on the user's own AWS EVM signer. The architecture is described in [how the OpenGrid Policy Signer works](11-aws-kms-ed25519-policy-signer-architecture.html), and signer setup errors are covered in the [MCP and AWS Policy Signer troubleshooting guide](104-mcp-and-aws-signer-troubleshooting-guide.html).

## Related references

- [How to verify a Solana trading bot is really non-custodial](19-how-to-verify-a-solana-bot-is-non-custodial.html)
- [AWS KMS vs hot wallets for automated crypto trading](20-aws-kms-vs-hot-wallets-for-automated-crypto-trading.html)
- [Program allowlists and warm addresses in policy signing](23-understanding-program-allowlists-and-warm-addresses-in-policy-signing.html)
- [Custodial vs non-custodial grid bots](07-custodial-vs-non-custodial-grid-bots.html)
- [OpenGrid comparison page](https://opengrid.us/compare)

## Frequently Asked Questions

### What makes a crypto trading bot non-custodial?

The bot operator cannot move the user's funds freely. In a policy signer design, the bot builds unsigned transactions and signing software in the user's own environment checks each one against a policy before a key the user controls signs it.

### Does AWS KMS expose the private key to the trading bot?

KMS performs signing operations without returning private key material to the caller. Whether anyone can export or change the key depends on the KMS key policy and IAM permissions in the user's AWS account.

### Do non-custodial DEX trading bots need exchange API keys?

Not for on-chain DEX trading. Exchange API keys apply to centralized exchanges, where withdrawal permissions on a leaked key are a common risk. On-chain bots instead depend on how transactions are signed.

### Can an AI agent drain a wallet through a policy signer?

A scoped API key limits what an agent can request, and the signer separately checks program allowlists, destinations, and amount caps. A permissive policy or a compromised user cloud account can still create risk.

### How can I check who controls a bot's signing policy?

Ask who can edit allowlists, approved destinations, and caps, and whether that requires permissions in the user's own account. If the provider can loosen the policy, the protection is weaker than it appears.

### How do I run a non-custodial grid bot?

Keep the signing key in storage you control, let the bot request signatures rather than hold the key, enforce a policy of allowed programs, destinations, and caps before signing, paper trade the grid configuration, and monitor signed and denied requests.

### Can a grid bot trade automatically without holding my private key?

Yes. The bot can build unsigned transactions and send them to a policy signer in your own environment, which signs only transactions that pass your policy.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
