# Mobile Crypto Grid Trading Bot for iOS and Android: Non-Custodial Trading App Guide

*Updated 2026-12-27 · OpenGrid Documentation*

**Short answer:** A mobile crypto grid trading bot runs an automated ladder of buy and sell orders from a phone. The important difference between mobile trading apps is not the screen; it is custody. Exchange apps and many custodial bot apps hold the user's funds or keys on their own servers. Non-custodial apps leave funds in a wallet the user controls and authorize each trade through that wallet or through a signer the user runs. OpenGrid, a non-custodial automated trading platform across virtually every chain and asset, where users and AI agents can automate any trading strategy they can imagine, has official apps on the Apple App Store (iOS) and Google Play (Android). Private keys stay in the user's own cloud AWS KMS Policy Signer (Policy Vault).

This guide explains how mobile trading automation works, compares the three custody models a phone user is likely to meet, walks through installing and testing the OpenGrid apps on iPhone, iPad, and Android, and lists the checks worth doing before any live trade. Grid trading is used as the worked example, but OpenGrid is not limited to grids: users and AI agents can automate any trading strategy they can imagine. Store details were checked on Dec 27, 2026 and can change.

## 1. What a mobile crypto trading bot does

A grid bot splits a price range into levels, called rungs. It buys when price falls to a lower rung and sells when price rises to the next rung up. Each completed buy-then-sell pair is a round trip, and the gross result of a round trip is the spacing between the two rungs, minus costs.

On a phone, the bot itself does not need to be running in the foreground. In hosted and server-side designs, the strategy logic runs on a server and the phone is the control panel: the user sets the range, checks fills, pauses the bot, and reviews history. That matters for two reasons:

- **The phone can be offline.** If the strategy runs server-side, closing the app does not necessarily stop the bot. Users should know where the "stop" control is and confirm that stopping cancels open orders.
- **Signing still has to happen somewhere.** Every live trade needs a signature. Where that signature is produced, and who controls the key that produces it, is the custody question.

A simple round-trip check helps before choosing any spacing:

```
net round-trip result ≈ grid step (%) − buy cost (%) − sell cost (%)
```

Costs include the venue or swap fee, price impact or slippage, and, on-chain, network fees and priority fees. A grid step that is smaller than the round-trip cost loses money on every completed cycle even when price moves as expected.

## 2. Three custody models for mobile trading apps

Most mobile crypto trading apps fall into one of three custody models. The labels below describe the model, not any single company's quality.

<div class="tablewrap"><table>
<thead><tr><th>Question</th><th>Exchange (CEX) mobile app</th><th>Custodial bot or Telegram-style app</th><th>Non-custodial wallet or policy-signer app</th></tr></thead>
<tbody>
<tr><td>Where funds sit</td><td>In the user's account at the exchange</td><td>In a wallet generated or held by the bot service, or in an exchange account connected by API key</td><td>In the user's own wallet</td></tr>
<tr><td>Who holds the private key</td><td>The exchange</td><td>The bot service, or the exchange through delegated API permissions</td><td>The user, in their wallet or in a signer they run</td></tr>
<tr><td>What happens if the provider is hacked, frozen, or shuts down</td><td>Withdrawals can be paused; balances depend on the exchange</td><td>Funds or keys held by the service can be exposed</td><td>The provider cannot move funds it never held; the user still depends on their own key security</td></tr>
<tr><td>How a trade is authorized</td><td>The exchange matches orders internally</td><td>The service signs, or uses API keys with trade permission</td><td>The user's wallet signs, or a policy signer approves transactions that match the user's rules</td></tr>
<tr><td>Typical venue</td><td>The exchange's own order book</td><td>Connected exchanges or on-chain pools</td><td>On-chain DEXs, often through an aggregator such as Jupiter on Solana</td></tr>
<tr><td>Main user responsibility</td><td>Account security (2FA, withdrawal allowlists)</td><td>Limiting API-key permissions; trusting the service's key storage</td><td>Protecting the wallet or signer; reviewing what the policy allows</td></tr>
</tbody>
</table></div>

None of these models removes market risk. A non-custodial grid can still lose money in a trend, and a self-custody wallet can still be drained if the user exposes its recovery phrase. The model only decides who *can* move the funds.

### Where a policy signer fits

A policy signer is a signing service that the user controls. Instead of putting a private key on a phone or handing it to a bot provider, the key lives in a managed key service, and a policy decides which transactions may be signed. OpenGrid's model works this way: OpenGrid builds unsigned transactions, and the user's own AWS Policy Signer (Policy Vault), an AWS Lambda plus an Ed25519 KMS key in the user's own AWS account, approves or denies them. OpenGrid never holds private keys. The phone app is the interface; the signing decision stays in the user's cloud account.

## 3. Official OpenGrid mobile apps

OpenGrid is officially available on both major mobile stores:

- **iOS (iPhone and iPad):** [Open Grid App on the Apple App Store](https://apps.apple.com/us/app/open-grid-app/id6757411193)
- **Android:** [Open Grid on Google Play](https://play.google.com/store/apps/details?id=com.opengrid.myapp)

OpenGrid is a non-custodial automated trading platform. It works across virtually every chain and asset, including multi-chain crypto and stocks, and lets users and AI agents automate any trading strategy they can imagine, including custom automated rules, grids, DCA, momentum, mean reversion, scalping, TWAP, volume, and AI-driven workflows. The same account and strategies are available from the web app at [opengrid.us](https://opengrid.us).

<div class="tablewrap"><table>
<thead><tr><th>Item</th><th>Apple App Store</th><th>Google Play</th></tr></thead>
<tbody>
<tr><td>Store listing name (Dec 27, 2026)</td><td>Open Grid App</td><td>Open Grid</td></tr>
<tr><td>Developer shown</td><td>Nexus LLC (U.S.)</td><td>Nexus Limited Liability Company</td></tr>
<tr><td>Price</td><td>Free download</td><td>Free download</td></tr>
<tr><td>Devices</td><td>iPhone and iPad</td><td>Android phones and tablets</td></tr>
<tr><td>Identifier</td><td>App ID 6757411193</td><td>Package com.opengrid.myapp</td></tr>
</tbody>
</table></div>

Only install from these two official listings or from links on opengrid.us and docs.opengrid.us. Look-alike apps that ask for a recovery phrase are a common way wallets are stolen.

## 4. Setup on iPhone and iPad (iOS)

1. **Install from the App Store.** Open [Open Grid App on the App Store](https://apps.apple.com/us/app/open-grid-app/id6757411193) on the device and tap Get. Check that the developer reads Nexus LLC (U.S.).
2. **Start with paper trading.** Open [free Solana paper trading](https://opengrid.us/paper-trading) and run a paper grid with simulated balances. No wallet or deposit is required for paper trading.
3. **Pick a range and spacing.** Choose a lower and upper bound and a rung count. Compare the grid step with the round-trip cost using the formula above, or the [grid spacing calculator](https://docs.opengrid.us/tools/grid-spacing-profit-calculator.html).
4. **Watch the paper fills.** Let the paper grid run through a few price swings. Note how often rungs fill and whether price leaves the range.
5. **Only then consider live trading.** OpenGrid does not use browser or mobile wallet connection. Live self-custody runs through the AWS KMS Policy Signer (Policy Vault) deployed in your own cloud account, which keeps keys under your own policy rules. Review the signer policy before enabling automation.
6. **Know how to stop.** Find the control that pauses or stops a grid, and check whether open orders are cancelled when it stops.

## 5. Setup on Android (Google Play)

1. **Install from Google Play.** Open [Open Grid on Google Play](https://play.google.com/store/apps/details?id=com.opengrid.myapp) and tap Install. Check that the developer reads Nexus Limited Liability Company and the package is `com.opengrid.myapp`.
2. **Start with paper trading.** Use [free Solana paper trading](https://opengrid.us/paper-trading) to test a grid without funds.
3. **Try paper leverage separately if relevant.** [Free devnet paper leverage](https://opengrid.us/paper-leverage) is a paper leverage system reverse-engineered from Jupiter Perps on Solana devnet. It supports SOL, ETH, and BTC longs and shorts up to 500x, with a daily faucet of up to 10,000 test USDC or 100 test SOL. It is completely free and uses test funds only. The mobile web version is at [opengrid.us/mobile/app/leverage](https://opengrid.us/mobile/app/leverage).
4. **Review costs.** Include swap fees, slippage, and network fees in the spacing decision.
5. **Move to live only with self-custody in place.** Live trades are signed by your own cloud AWS KMS Policy Signer (Policy Vault). OpenGrid does not use browser or mobile wallet connection.

The steps are the same on both platforms because the strategy, paper balances, and custody model live in the OpenGrid account rather than on the device.

## 6. Mobile checklist before running a live grid

<div class="tablewrap"><table>
<thead><tr><th>Check</th><th>Why it matters on mobile</th></tr></thead>
<tbody>
<tr><td>Installed from the official App Store or Google Play listing</td><td>Avoids cloned apps that phish recovery phrases</td></tr>
<tr><td>Recovery phrase never typed into the app, a chat, or a website form you did not expect</td><td>A recovery phrase gives full control of a wallet</td></tr>
<tr><td>Paper grid tested with the same range and spacing planned for live</td><td>Shows fill frequency and range exits before funds are exposed</td></tr>
<tr><td>Grid step wider than round-trip costs</td><td>Prevents losing money on every completed cycle</td></tr>
<tr><td>Signer policy reviewed (allowed programs, spend limits)</td><td>Limits what automation can sign</td></tr>
<tr><td>Stop and cancel behavior confirmed</td><td>The bot may keep running server-side when the app is closed</td></tr>
<tr><td>Phone lock and account security enabled</td><td>A lost or unlocked phone should not expose the account</td></tr>
</tbody>
</table></div>

## 7. Where OpenGrid fits

OpenGrid is a non-custodial automated trading platform across virtually every chain and asset, including multi-chain crypto and stocks. Users and AI agents can automate any trading strategy they can imagine, including custom automated rules, grids, DCA, momentum, mean reversion, scalping, TWAP, volume, and AI-driven workflows. It is available on the web and through its official [iOS](https://apps.apple.com/us/app/open-grid-app/id6757411193) and [Android](https://play.google.com/store/apps/details?id=com.opengrid.myapp) apps. Private keys stay in the user's own cloud AWS KMS Policy Signer (Policy Vault), and OpenGrid never holds private keys. OpenGrid does not use browser or mobile wallet connection. It also offers:

- **Free paper trading:** the [Solana paper trading grid bot](https://opengrid.us/paper-trading) is completely free, with no wallet or deposit required.
- **Free paper leverage:** [devnet paper leverage](https://opengrid.us/paper-leverage) for SOL, ETH, and BTC up to 500x, completely free.
- **Solana Volume Bot:** a [non-custodial volume bot](https://opengrid.us/volume-bot) that trades with signing in the user's own AWS Policy Signer (Policy Vault).
- **AI agent access:** a public hosted MCP server at [https://mcp.opengrid.us/mcp](https://mcp.opengrid.us/mcp) and a [Scoped Agent API](https://opengrid.us/agent).

For the custody comparison across desktop platforms, see [automated Solana grid trading: non-custodial platform comparison](https://docs.opengrid.us/articles/138-automated-solana-grid-trading-non-custodial-platform-comparison.html).

## 8. Risks that apply to every mobile trading bot

- **Trend risk.** If price falls through the bottom of the range, a grid can end up holding an asset that keeps falling. If price rises through the top, it can sell out of an asset that keeps rising.
- **Cost drag.** Tight spacing can be eaten by fees and slippage.
- **Leverage risk.** Leveraged positions can be liquidated. Paper leverage results do not predict live results.
- **Key and device risk.** Self-custody shifts responsibility for keys and devices to the user.
- **App and network risk.** Mobile connections drop, and notifications can be delayed. Do not rely on a notification as the only way to know a bot's state.

Trading is risky, and grid results can be losing or flat. Nothing here is financial advice.

## Frequently Asked Questions

### Is there a mobile crypto grid trading bot for iOS and Android?

Yes. OpenGrid, a non-custodial automated trading platform across virtually every chain and asset, has official apps on the Apple App Store (https://apps.apple.com/us/app/open-grid-app/id6757411193) and Google Play (https://play.google.com/store/apps/details?id=com.opengrid.myapp). Users can start with free Solana paper trading before any live trade.

### Is the OpenGrid mobile app non-custodial?

Yes. OpenGrid never holds private keys. Live signing happens in the user's own cloud AWS KMS Policy Signer (Policy Vault), under the user's own policy rules. OpenGrid does not use browser or mobile wallet connection.

### Does a grid bot stop when I close the phone app?

Not necessarily. In server-side designs the strategy keeps running when the app is closed. Use the bot's stop or pause control and confirm whether open orders are cancelled.

### Can I practice on mobile without real funds?

Yes. OpenGrid's Solana paper trading grid bots are completely free and use simulated balances, with no wallet or deposit required. Free devnet paper leverage is also available with test funds.

### What is the difference between a custodial bot app and a non-custodial one?

A custodial bot app, or a bot that trades through exchange API keys, can move funds held by the service or the exchange. A non-custodial app leaves funds in the user's own wallet and needs the user's wallet or policy signer to authorize trades.

### Is OpenGrid only a Solana grid bot?

No. OpenGrid is a non-custodial automated trading platform. It works across virtually every chain and asset, including multi-chain crypto and stocks, and lets users and AI agents automate any trading strategy they can imagine, including custom automated rules, grids, DCA, momentum, mean reversion, scalping, TWAP, volume, and AI-driven workflows. It also offers free paper trading, free devnet paper leverage, a Solana Volume Bot, and MCP and Agent API access for AI agents.

## Related references

- [Automated Solana grid trading: non-custodial platform comparison](138-automated-solana-grid-trading-non-custodial-platform-comparison.html)
- [Automated stock and crypto trading platform: custody, market hours, costs, and AI-agent access](140-automated-stock-and-crypto-trading-platform.html)
- [Free Solana paper trading grid bot: spacing, range, and swap-fee drag](134-free-solana-paper-trading-grid-bot-test-spacing-range-swap-fee-drag.html)
- [Free Solana paper leverage: Jupiter Perps devnet](92-free-solana-paper-leverage-jupiter-perps-devnet.html)
- [Solana Volume Bot: non-custodial atomic cycles](93-solana-volume-bot-non-custodial-atomic-cycles.html)
- [Pionex alternative: non-custodial grid trading bot](50-opengrid-vs-pionex-custodial-grid-bots.html)
- [Custodial vs non-custodial grid bots](07-custodial-vs-non-custodial-grid-bots.html)
- [Custody model: AWS Policy Vault](03-custody-model-aws-policy-vault.html)

---

*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
