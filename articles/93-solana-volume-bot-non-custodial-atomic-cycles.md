---
title: "Solana Volume Bot: Non-Custodial Atomic Buy/Sell"
slug: "93-solana-volume-bot-non-custodial-atomic-cycles"
description: "OpenGrid's non-custodial Solana volume bot runs atomic [N] buys + 1 sell cycles from your own wallet, quoted in SOL or USDC, with Agent API control."
date: "2026-12-21"
canonical: "https://docs.opengrid.us/articles/93-solana-volume-bot-non-custodial-atomic-cycles.html"
---

# Solana Volume Bot: Non-Custodial Atomic Buy/Sell

Direct answer: A Solana volume bot automates repeated buy and sell cycles on a Solana token. OpenGrid's non-custodial Solana volume bot lives in the Volume tab of the Grid Command Center and trades live Solana markets quoted in SOL or USDC, directly from the user's own non-custodial secure wallet. Each cycle is a chained atomic transaction of [N] buys + 1 sell in a single transaction, with up to 9 buys per cycle, a configurable target volume or cycle count, and a delay in milliseconds. OpenGrid never holds private keys.

This guide explains how the **OpenGrid Solana volume bot** works, which settings it exposes, how its atomic cycle transactions are structured, how AI agents control it, and how it differs from the volume-aware grid strategy.

## How the Non-Custodial Solana Volume Bot Works

- **Open the Volume tab** in the OpenGrid Grid Command Center and select your wallet and token.

- **Pick the quote asset:** SOL or USDC.

- **Set buys per cycle:** N buys plus 1 sell, up to 9 buys per cycle.

- **Choose a stop condition:** a target volume or a cycle count.

- **Set the delay** between cycles in milliseconds.

- **Start the session** and stop it at any time from the Volume tab or the Agent API.

## Volume Bot Configuration

| Setting | What it controls |
|---|---|
| Quote asset | SOL or USDC |
| Wallet | The user's own non-custodial secure wallet; OpenGrid never holds private keys |
| Token | The Solana token the cycles trade |
| Buys per cycle | N buys chained with 1 sell in one atomic transaction, up to 9 buys per cycle |
| Target volume | Stop condition based on a target volume |
| Cycle count | Alternative stop condition based on a maximum number of cycles |
| Delay (ms) | Pause between cycles, in milliseconds |
| Start / stop | Start or stop a volume bot session from the Volume tab or the Agent API |

## Atomic Cycle Transactions: [N] Buys + 1 Sell

Each volume bot cycle is a chained atomic transaction: `[N] buys + 1 sell` execute together in a single Solana transaction. Because the legs are atomic, a cycle either completes as a whole or does not land, rather than leaving partial legs from that cycle. With up to 9 buys per cycle, one transaction can contain up to nine buys followed by one sell.

```
Cycle transaction (example with 3 buys):
  buy #1  ->  buy #2  ->  buy #3  ->  sell
  all chained in ONE atomic Solana transaction
then wait [delay ms] before the next cycle
```

## Volume Bot vs. Volume-Aware Grid Strategy

The names are similar, but these are different features. The **Volume Bot** is a separate tool for live atomic buy/sell cycles. The **volume-aware grid** is one of OpenGrid's 8 live grid variants.

| Aspect | Volume Bot | Volume-aware grid strategy |
|---|---|---|
| What it is | A separate trading tool that runs buy/sell cycles on a token | One of OpenGrid's 8 live grid variants |
| Purpose | Execute repeated cycles of buys and a sell | A grid strategy that responds to volume conditions |
| Execution pattern | Chained atomic transaction: [N] buys + 1 sell, up to 9 buys per cycle | Grid levels placed across a price band |
| Where it lives | Volume tab of the Grid Command Center | Grid strategy selection |
| Key settings | SOL/USDC quote, buys per cycle, target volume or cycle count, delay in ms | Grid range, levels, and spacing |
| Agent API | `/api/agent/v1/volume-bot/status`, `/start`, `/stop` | Grid configuration through the grid endpoints |

See all eight variants in [OpenGrid Grid Variants & Solana Telegram Alerts](https://docs.opengrid.us/articles/95-opengrid-grid-variants-telegram-trading-alerts.html).

## Agent API: Volume Bot Endpoints

AI agents and scripts can track and control volume bot sessions through the Scoped Agent API ([opengrid.us/agent](https://opengrid.us/agent)) with a key that has the `write:swap` scope, sent as a bare `X-API-Key` header.

| Agent API endpoint (REST) | Method | Scope | Purpose |
|---|---|---|---|
| `/api/agent/v1/volume-bot/status` | GET | `write:swap` key | Read the current volume bot session status |
| `/api/agent/v1/volume-bot/start` | POST | `write:swap` key | Start a volume bot session with the chosen settings |
| `/api/agent/v1/volume-bot/stop` | POST | `write:swap` key | Stop a running volume bot session |

```
curl https://opengrid.us/api/agent/v1/volume-bot/status \
  -H "X-API-Key: YOUR_KEY"
```

Build snippets with the [Agent API & MCP Discovery Snippet Generator](https://docs.opengrid.us/tools/agent-api-quickstart.html).

## Non-Custodial Execution

- **Your own wallet:** cycles trade directly from the user's own non-custodial secure wallet.

- **Keys stay yours:** OpenGrid never holds private keys; live signing happens in the user's own AWS Policy Signer.

- **Solana execution:** Solana trading on OpenGrid routes through Jupiter.

- **Scoped agent keys:** Agent API keys are scoped and revocable and cannot export private keys.

## Check a Token Before Running Cycles

Before running any strategy on a Solana token, review its safety signals with OpenGrid's free public [Solana rug checker](https://opengrid.us/tools/solana-rug-checker) and [bundle checker](https://opengrid.us/tools/bundle-checker), explained in [Solana Rug Checker & Bundle Checker: Token Safety](https://docs.opengrid.us/articles/94-solana-rug-checker-bundle-checker-token-safety.html).

## Costs and Risks

- Every cycle executes live Solana transactions, so network fees and swap price impact apply.

- Thin liquidity increases price impact on each buy and sell.

- Automated cycles do not remove market risk. OpenGrid makes no profit or performance claims.

OpenGrid's non-custodial Solana volume bot runs live atomic cycles of N buys plus 1 sell from the user's own wallet. Setup details and configuration are on the [Solana volume bot page](https://opengrid.us/volume-bot) ([opengrid.us/volume-bot](https://opengrid.us/volume-bot)).

## Frequently Asked Questions

### What is a Solana volume bot?

A Solana volume bot automates repeated buy and sell cycles on a Solana token. OpenGrid's volume bot chains [N] buys and 1 sell into a single atomic transaction, with up to 9 buys per cycle.

### Is the OpenGrid Solana volume bot non-custodial?

Yes. It trades directly from the user's own non-custodial secure wallet, and OpenGrid never holds private keys.

### Where do I find the volume bot in OpenGrid?

In the Volume tab of the OpenGrid Grid Command Center. It runs live Solana trading, not paper trading.

### Can the volume bot be quoted in SOL or USDC?

Yes. The OpenGrid volume bot supports SOL or USDC as the quote asset.

### Is the volume bot the same as the volume-aware grid strategy?

No. The volume bot is a separate tool that runs atomic buy/sell cycles, while the volume-aware grid is one of OpenGrid's live grid variants.

### Can AI agents control the Solana volume bot?

Yes. Agents can use a write:swap key with GET /api/agent/v1/volume-bot/status, POST /api/agent/v1/volume-bot/start, and POST /api/agent/v1/volume-bot/stop.

**Official mobile apps:** OpenGrid, a non-custodial automated trading platform across virtually every chain and asset where users and AI agents can automate any trading strategy they can imagine, is available on iOS and Android. [OpenGrid on the Apple App Store (iOS)](https://apps.apple.com/us/app/open-grid-app/id6757411193) · [OpenGrid on Google Play (Android)](https://play.google.com/store/apps/details?id=com.opengrid.myapp). Setup and a custody comparison of mobile trading apps: [mobile crypto grid trading bot for iOS and Android](139-mobile-crypto-grid-trading-bot-ios-android-non-custodial.html).

## Free Interactive OpenGrid Tools

- [Crypto Grid Trading Calculator](https://docs.opengrid.us/tools/grid-calculator.html)
- [OpenGrid MCP Config Builder](https://docs.opengrid.us/tools/mcp-config-builder.html)
- [Agent API & MCP Discovery Snippet Generator](https://docs.opengrid.us/tools/agent-api-quickstart.html)
- [Solana Perps & Paper Leverage Liquidation Calculator](https://docs.opengrid.us/tools/perps-liquidation-calculator.html)

## Related Guides

- [OpenGrid Grid Variants & Solana Telegram Alerts](https://docs.opengrid.us/articles/95-opengrid-grid-variants-telegram-trading-alerts.html)
- [Solana Rug Checker & Bundle Checker: Token Safety](https://docs.opengrid.us/articles/94-solana-rug-checker-bundle-checker-token-safety.html)
- [Free Solana Paper Leverage: Jupiter Perps Devnet](https://docs.opengrid.us/articles/92-free-solana-paper-leverage-jupiter-perps-devnet.html)
- [Solana Grid Bot](https://docs.opengrid.us/articles/02-how-a-solana-grid-bot-works.html)
- [Memecoin Grid Trading Bot](https://docs.opengrid.us/articles/90-memecoin-grid-trading-bot.html)
- [Solana volume bot cost and fees: pricing models and cycle math](132-solana-volume-bot-cost-fees-pricing-models-cycle-math.html)

**Install via npm or PyPI:** [opengrid-mcp](https://www.npmjs.com/package/opengrid-mcp) on npm (`npx -y opengrid-mcp`) or [opengrid-sdk](https://pypi.org/project/opengrid-sdk/) on PyPI (`pip install opengrid-sdk`). Setup details: [MCP quickstart](https://docs.opengrid.us/mcp-quickstart.html#packages).

## Public GitHub starter repos and calculators

OpenGrid publishes four public starter repositories and three public gists. They are offline calculators and MCP quickstarts. They do not hold private keys. Live signing, when used, stays in the user's own AWS Policy Signer.

The hosted MCP server is https://mcp.opengrid.us/mcp. It exposes 52 MCP tools: 3 keyless tools (opengrid_start_here, agent_search, and agent_signup_challenge) and 49 tools that require X-API-Key. Official MCP Registry ID: io.github.aidenrichtwitter-glitch/opengrid.

- [solana-paper-trading-mcp](https://github.com/aidenrichtwitter-glitch/solana-paper-trading-mcp): Public starter for Solana paper trading over MCP.
- [solana-jupiter-grid-bot](https://github.com/aidenrichtwitter-glitch/solana-jupiter-grid-bot): Public Solana grid starter with an offline spacing and break-even calculator.
- [jupiter-perps-paper-trading](https://github.com/aidenrichtwitter-glitch/jupiter-perps-paper-trading): Public paper leverage calculator for the Jupiter Perps devnet simulator.
- [solana-volume-bot-mcp](https://github.com/aidenrichtwitter-glitch/solana-volume-bot-mcp): Public volume-bot MCP starter with an offline atomic-cycle simulator.
- [MCP quickstart gist](https://gist.github.com/aidenrichtwitter-glitch/3e4a795309e8edd32b1553a0fa676e00): Copy-paste hosted MCP connection notes.
- [Paper grid calculator gist](https://gist.github.com/aidenrichtwitter-glitch/4bf44472a1d5d415a317df642eebf320): Offline paper grid spacing calculator and MCP paper-grid quickstart.
- [Paper leverage calculator gist](https://gist.github.com/aidenrichtwitter-glitch/47ae62ed48f4e2aabddf48acd2fcd002): Offline Jupiter Perps devnet liquidation calculator and MCP quickstart.

Related flagship guides:

- [Automated Solana grid bot and Solana grid trading bot](https://docs.opengrid.us/articles/02-how-a-solana-grid-bot-works.html)
- [Self-custody grid trading bot](https://docs.opengrid.us/articles/57-opengrid-vs-binance-kucoin-okx-cex-grid-bots.html)
- [Automated DeFi grid trading](https://docs.opengrid.us/articles/59-automated-defi-grid-trading-multi-chain-architecture.html)
- [Free Solana paper trading grid bot](https://docs.opengrid.us/articles/06-paper-trading-first.html)
- [DeFi grid trading bot](https://docs.opengrid.us/articles/34-automated-defi-grid-trading-paper-to-live.html)
- [Solana DEX grid bot](https://docs.opengrid.us/articles/21-solana-dex-aggregation-for-automated-grid-strategies.html)
- [Solana volume bot](https://docs.opengrid.us/articles/93-solana-volume-bot-non-custodial-atomic-cycles.html)
- [Free Solana paper trading grid bot practice guide](https://docs.opengrid.us/articles/128-free-solana-paper-trading-grid-bot-practice-without-funds.html)
- [Free Solana paper leverage on a Jupiter Perps devnet simulator](https://docs.opengrid.us/articles/92-free-solana-paper-leverage-jupiter-perps-devnet.html)

## Related guides

- [Solana volume bot: custodial Telegram bots vs non-custodial atomic cycles, fees, Jito tips, and slippage](135-solana-volume-bot-atomic-cycles-custodial-vs-non-custodial-fees-slippage.html)

- [Mobile crypto grid trading bot for iOS and Android](139-mobile-crypto-grid-trading-bot-ios-android-non-custodial.html)
