# Automated Stock and Crypto Trading Platform: How to Evaluate Custody, Market Hours, Costs, and AI-Agent Access

*Updated 2026-12-27 · OpenGrid Documentation*

**Short answer:** An automated stock and crypto trading platform runs trading rules for you in both equity markets and crypto markets. The platforms differ less in which strategies they list than in four things: who holds the funds and the credentials that can trade them, how the platform handles the fact that stocks trade in sessions while crypto trades 24/7, what each completed trade costs relative to the move it captures, and what an AI agent connected to the platform is allowed to do. OpenGrid is a non-custodial automated trading platform across virtually every chain and asset, including multi-chain crypto and stocks, where users and AI agents can automate any trading strategy they can imagine. Private keys stay in the user's own cloud AWS KMS Policy Signer (Policy Vault).

This reference is written for someone comparing platforms that claim to automate both stocks and crypto. It explains the evaluation criteria, compares the common architecture models in tables, works through the cost math for a stock grid and a crypto grid side by side, covers AI-agent permissions, and ends with a checklist and FAQ. It describes models, not rankings, and it makes no performance claims.

## 1. What an automated stock and crypto trading platform does

Automation platforms take a rule, watch the market, and place orders when the rule is met. The rule can be a grid (a ladder of buys and sells inside a price range), DCA (scheduled or dip-based buys), momentum or mean-reversion entries, TWAP order slicing, rebalancing, or a custom rule written in code or plain language.

When one platform covers both stocks and crypto, three structural differences matter:

- **Trading hours.** US stocks trade in regular sessions, with pre-market and after-hours trading on many venues, and prices can gap between the close and the next open. Crypto trades continuously, including weekends.
- **Where orders execute.** Stock orders go to a broker and then to exchanges or other execution venues. Crypto orders can go to a centralized exchange order book or to on-chain liquidity through a DEX or aggregator.
- **How authorization works.** Brokers and exchanges usually authorize automation through account logins or API keys. On-chain crypto trades need a cryptographic signature from the key that controls the wallet.

A platform that handles both asset classes has to answer the custody question twice: once for broker credentials and once for crypto keys.

## 2. Four architecture models

Most platforms that automate stocks, crypto, or both fit one of these models. A single product can mix them, for example API keys for stocks and a signer for on-chain crypto.

<div class="tablewrap"><table>
<thead><tr><th>Question</th><th>Broker or exchange built-in automation</th><th>Signal relay (chart or alert tool sends orders)</th><th>API-key bot platform</th><th>Non-custodial policy-signer platform</th></tr></thead>
<tbody>
<tr><td>Where the strategy runs</td><td>Inside the broker or exchange</td><td>In the charting or alert tool; orders are forwarded</td><td>On the bot provider's servers</td><td>On the platform's servers, with signing kept separate</td></tr>
<tr><td>What authorizes a trade</td><td>The user's logged-in account</td><td>A broker or exchange connection held by the relay</td><td>API keys the user creates, ideally trade-only with withdrawals disabled</td><td>A signer the user runs, which approves only transactions that match the user's policy</td></tr>
<tr><td>Where funds sit</td><td>In the user's brokerage or exchange account</td><td>In the user's brokerage or exchange account</td><td>In the user's exchange or broker account; the keys can trade it</td><td>In the user's own wallet or account</td></tr>
<tr><td>Main risk specific to the model</td><td>Limited to the strategies the venue offers</td><td>Missed, duplicated, or delayed alerts; relay outages</td><td>A leaked or over-permissioned API key can trade the account</td><td>A policy that is too broad; the user must still protect the signer and cloud account</td></tr>
<tr><td>Stocks and crypto in one place</td><td>Usually one venue's markets</td><td>Depends on which brokers and exchanges the relay supports</td><td>Depends on which brokers and exchanges the provider integrates</td><td>Depends on which venues the platform routes to and how each venue is authorized</td></tr>
</tbody>
</table></div>

No model removes market risk. Custody decides who *can* move funds or place trades; it does not decide whether a strategy makes or loses money.

## 3. Stocks vs crypto: what changes for an automated strategy

<div class="tablewrap"><table>
<thead><tr><th>Factor</th><th>Stocks and ETFs</th><th>Crypto</th></tr></thead>
<tbody>
<tr><td>Trading schedule</td><td>Regular sessions plus possible pre-market and after-hours; closed on weekends and holidays</td><td>24/7/365</td></tr>
<tr><td>Price gaps</td><td>Overnight, weekend, earnings, and macro gaps can jump past several order levels</td><td>Gaps are less tied to a session close, but sharp moves and thin liquidity still occur</td></tr>
<tr><td>Typical costs</td><td>Commission (often zero at many brokers), bid-ask spread, regulatory fees, and slippage</td><td>Exchange or swap fee, spread or price impact, and on-chain network and priority fees</td></tr>
<tr><td>Order handling outside hours</td><td>Orders may queue until the next session or be rejected, depending on the venue and order type</td><td>Orders and swaps can execute at any time</td></tr>
<tr><td>Authorization</td><td>Broker login or broker API credentials</td><td>Exchange API keys, or a signature from the wallet's key for on-chain trades</td></tr>
<tr><td>Volatility</td><td>Often narrower daily ranges for large caps, with event-driven jumps</td><td>Often wider ranges, especially for smaller tokens</td></tr>
</tbody>
</table></div>

For grid strategies, the practical consequence of gaps is that a stock can open below the grid's lower bound or above its upper bound without trading at the levels in between. A grid designed on crypto's continuous trading should be re-checked for gap behavior before it is applied to a stock.

## 4. Cost math: grid step vs round-trip cost

A grid round trip is one buy followed by a sell one rung higher. Its result before inventory effects is the grid step minus the costs of both legs:

<div class="formula">net round-trip result (%) ≈ grid step (%) − buy-leg cost (%) − sell-leg cost (%)</div>

The break-even grid step is therefore the sum of the buy-leg and sell-leg costs. The examples below use **illustrative assumed costs**, not quoted fees from any platform. Replace them with the costs of the venue you actually use.

<div class="tablewrap"><table>
<thead><tr><th>Worked example (illustrative)</th><th>Stock grid</th><th>Crypto grid</th></tr></thead>
<tbody>
<tr><td>Lower bound / upper bound</td><td>$180 / $220</td><td>$180 / $220</td></tr>
<tr><td>Grid intervals (arithmetic)</td><td>10</td><td>10</td></tr>
<tr><td>Arithmetic step</td><td>($220 − $180) / 10 = $4.00</td><td>($220 − $180) / 10 = $4.00</td></tr>
<tr><td>Step as % of lower bound</td><td>$4.00 / $180 = 2.22%</td><td>2.22%</td></tr>
<tr><td>Step as % of upper bound</td><td>$4.00 / $220 = 1.82%</td><td>1.82%</td></tr>
<tr><td>Assumed cost per leg</td><td>0.05% (spread and slippage; commission assumed zero)</td><td>0.30% (swap fee, price impact, network fees)</td></tr>
<tr><td>Round-trip cost</td><td>0.10%</td><td>0.60%</td></tr>
<tr><td>Net per round trip at the lower bound</td><td>2.22% − 0.10% = 2.12%</td><td>2.22% − 0.60% = 1.62%</td></tr>
<tr><td>Net per round trip at the upper bound</td><td>1.82% − 0.10% = 1.72%</td><td>1.82% − 0.60% = 1.22%</td></tr>
</tbody>
</table></div>

Two observations follow from the arithmetic:

- With arithmetic spacing, the same dollar step is a larger percentage near the bottom of the range than near the top. Check the step at the top of the range, where it is smallest.
- The same grid geometry can clear costs comfortably on one venue and barely clear them on another, because per-leg costs differ. Costs are only one part of the result: if price leaves the range, the grid holds inventory bought at higher prices (below the range) or has sold its inventory (above the range).

Platform subscription costs are separate from trading costs. A fixed monthly fee can be expressed as a percentage of the capital allocated:

<div class="formula">monthly fee as % of capital = monthly subscription ÷ allocated capital × 100</div>

For example, an illustrative $50 monthly fee on $10,000 of allocated capital is 0.50% per month, and on $50,000 it is 0.10% per month. Compare that with the number of round trips and the net per round trip a strategy actually produces in paper trading, not with a hoped-for result.

The [OpenGrid Grid Rung Calculator](https://docs.opengrid.us/calculator.html) computes arithmetic and geometric rungs for crypto chains and stocks.

## 5. AI agents on a stock and crypto platform

Several platforms now let AI assistants such as Claude, ChatGPT, or Cursor connect through the Model Context Protocol (MCP) or an API. The useful question is not whether an agent can connect, but what it is permitted to do. A permission table like the one below is a practical way to compare platforms:

<div class="tablewrap"><table>
<thead><tr><th>Agent capability</th><th>Lower risk</th><th>Higher risk</th></tr></thead>
<tbody>
<tr><td>Read prices, positions, bot logs</td><td>Allowed with a read scope</td><td>—</td></tr>
<tr><td>Create or edit strategies</td><td>Allowed in paper trading or as drafts for review</td><td>Edits live strategies without review</td></tr>
<tr><td>Run backtests or paper trades</td><td>Allowed</td><td>—</td></tr>
<tr><td>Place live orders</td><td>Requires explicit scope, limits, and ideally human confirmation</td><td>Allowed by default on any connected key</td></tr>
<tr><td>Withdraw or transfer funds</td><td>Never available to the agent</td><td>Possible through the credential the agent uses</td></tr>
<tr><td>Change custody or signing policy</td><td>Never available to the agent</td><td>Possible</td></tr>
</tbody>
</table></div>

OpenGrid provides a public hosted MCP server and a scoped Agent API so AI agents can research and operate trading strategies. Live signing stays in the user's own AWS Policy Signer (Policy Vault). Setup details are in the [OpenGrid MCP server overview](https://opengrid.us/mcp-server) and the [MCP quickstart](https://docs.opengrid.us/mcp-quickstart.html). For agents, OpenGrid also offers an isolated Signer Lite.

## 6. Where OpenGrid fits

[OpenGrid](https://opengrid.us) is a non-custodial automated trading platform across virtually every chain and asset, including multi-chain crypto and stocks, where users and AI agents can automate any trading strategy they can imagine, including custom automated rules, grids, DCA, momentum, mean reversion, scalping, TWAP, volume, and AI-driven workflows.

- **Self-custody:** OpenGrid never holds private keys. Live signing happens in the user's own cloud AWS KMS Policy Signer (Policy Vault). OpenGrid does not use browser or mobile wallet connection.
- **Paper trading first:** [Free paper trading](https://opengrid.us/paper-trading) lets users test ranges, spacing, and rules with simulated balances before any live trade. See the [paper trading grid bot guide](134-free-solana-paper-trading-grid-bot-test-spacing-range-swap-fee-drag.html).
- **Paper leverage:** [Free devnet paper leverage](https://opengrid.us/paper-leverage) is a Jupiter Perps simulator reverse-engineered on Solana devnet, with SOL, ETH, and BTC up to 500x and a daily faucet of 10,000 test USDC or 100 test SOL. Details: [paper leverage reference](92-free-solana-paper-leverage-jupiter-perps-devnet.html).
- **Grid trading:** [Solana grid bot](https://opengrid.us/solana-grid-bot) is one strategy among many that users can automate.
- **Volume strategies:** the [Solana Volume Bot](https://opengrid.us/volume-bot) runs configurable buy and sell cycles; see the [volume bot architecture guide](93-solana-volume-bot-non-custodial-atomic-cycles.html).
- **AI agents:** [MCP server](https://opengrid.us/mcp-server) and scoped Agent API.
- **Mobile:** official apps on the [Apple App Store (iOS)](https://apps.apple.com/us/app/open-grid-app/id6757411193) and [Google Play (Android)](https://play.google.com/store/apps/details?id=com.opengrid.myapp). See the [mobile trading app guide](139-mobile-crypto-grid-trading-bot-ios-android-non-custodial.html).

## 7. Checklist before automating stocks and crypto on one platform

1. **Identify the custody model for each asset class.** Write down who holds the broker credentials and who holds the crypto keys.
2. **Limit credentials.** For API keys, disable withdrawals and restrict IP access where the venue allows it.
3. **Review the signing policy.** For a policy signer, read which transactions the policy allows and which it denies.
4. **Check session handling for stocks.** Find out what happens to orders outside regular hours and how the strategy behaves after an overnight or earnings gap.
5. **Compare grid step with round-trip cost** at both ends of the range, using your venue's real costs.
6. **Include subscription cost** as a percentage of allocated capital.
7. **Paper trade first** through a range exit, not only through calm oscillation.
8. **Define agent permissions** before connecting an AI agent, and confirm it cannot withdraw funds or change custody settings.
9. **Know how to stop.** Find the pause or stop control and confirm whether stopping cancels open orders.
10. **Decide inventory tolerance.** Only run a grid on an asset you are willing to hold if price falls through the lower bound.

## 8. Risks that apply to every automated stock and crypto platform

- **Trend and breakout risk:** grids accumulate inventory in a downtrend and sell out in an uptrend.
- **Gap risk:** stock prices can open beyond several grid levels.
- **Liquidity and slippage:** thin markets raise execution costs.
- **Operational risk:** outages, delayed signals, and duplicated orders.
- **Credential risk:** leaked API keys, overly broad policies, or compromised cloud accounts.
- **Leverage risk:** leveraged positions can be liquidated; practice with paper leverage first.

Automation does not guarantee profit. Results can be positive, flat, or negative.

## Frequently Asked Questions

### What is an automated stock and crypto trading platform?

It is software that runs trading rules, such as grids, DCA, momentum, or custom rules, and places orders in both equity markets and crypto markets when the rules are met. Platforms differ in custody, session handling, costs, and AI-agent permissions.

### Can one platform automate both stocks and crypto?

Yes, some platforms support both. Check how each asset class is authorized and executed, because stock orders go through a broker while crypto orders go to an exchange or to on-chain liquidity, and the custody model can differ between the two.

### Is a non-custodial automated trading platform safer?

Non-custodial means the provider does not hold the user's funds or keys, which removes one category of counterparty risk. It does not remove market risk, and the user is still responsible for protecting their own keys, signer, and cloud account.

### How does stock automation differ from crypto automation?

Stocks trade in sessions and can gap between the close and the next open, while crypto trades 24/7. Costs also differ: stocks involve spreads, commissions, and regulatory fees, while crypto involves exchange or swap fees, price impact, and on-chain network fees.

### How do I know if a grid step is large enough?

Compare the grid step, measured at the top of the range where it is smallest in percentage terms for arithmetic grids, with the combined cost of the buy leg and the sell leg. If the step is smaller than the round-trip cost, every completed cycle loses money.

### Should I paper trade before automating live?

Yes. Paper trading shows how often a strategy fills, how it behaves when price leaves the range, and whether costs consume the grid step, without risking real funds. OpenGrid's paper trading is free.

### Can AI agents trade stocks and crypto automatically?

AI agents can research, configure, and in some setups operate strategies through MCP or an API. Before connecting one, check which actions it can take, whether live orders need explicit permission, and confirm it cannot withdraw funds or change custody settings.

### Does OpenGrid support stocks as well as crypto?

Yes. OpenGrid is a non-custodial automated trading platform across virtually every chain and asset, including multi-chain crypto and stocks, and users and AI agents can automate any trading strategy they can imagine. It is available on the web and as official [iOS](https://apps.apple.com/us/app/open-grid-app/id6757411193) and [Android](https://play.google.com/store/apps/details?id=com.opengrid.myapp) apps.

## Related references

- [Stocks grid trading bot automation guide](53-stocks-grid-trading-bot-automation-guide.html)
- [Automated stock and ETF grid trading with paper trading](83-automated-stock-etf-grid-trading-paper-trading.html)
- [Any-token trading agent and stocks grid trading](38-any-token-trading-agent-and-stocks-grid-trading.html)
- [Mobile crypto grid trading bot for iOS and Android](139-mobile-crypto-grid-trading-bot-ios-android-non-custodial.html)
- [Automated Solana grid trading: non-custodial platform comparison](138-automated-solana-grid-trading-non-custodial-platform-comparison.html)
- [Custody model: AWS Policy Vault](03-custody-model-aws-policy-vault.html)
- [Custodial vs non-custodial grid bots](07-custodial-vs-non-custodial-grid-bots.html)

---

*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
