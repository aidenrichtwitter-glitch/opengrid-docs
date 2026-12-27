---
title: "Automated Solana Grid Bot: Solana Grid Trading Bot Guide"
slug: "02-how-a-solana-grid-bot-works"
description: "SOL grid trading bot guide: how a non-custodial Solana grid bot trades ranges with Jupiter execution, AWS Policy Signer self-custody, free paper trading, and setup steps."
date: "2026-12-21"
canonical: "https://docs.opengrid.us/articles/02-how-a-solana-grid-bot-works.html"
---

# Automated Solana Grid Bot: How a Solana Grid Trading Bot Works with Jupiter

Direct answer: A Solana grid bot automatically buys and sells a Solana token at preset price levels inside a chosen range, aiming to trade repeated swings. OpenGrid runs Solana grid bots non-custodially: swaps execute through Jupiter, private keys stay in your own AWS Policy Signer, and a free Solana paper trading grid bot lets you test settings before going live. OpenGrid also supports all chains and any token.

A SOL grid trading bot is the common case: it buys and sells SOL, usually against USDC, at preset levels inside a range. This guide explains how a Solana grid bot works, how non-custodial Jupiter execution differs from custodial Telegram bots, how to configure range and spacing, and how to move from paper trading to live signing.

## How a Solana Grid Bot Works

- **Choose a pair and range:** pick the token and quote asset (often SOL or a stablecoin) and set lower and upper price bounds.

- **Split the range into levels:** arithmetic spacing uses equal price steps; geometric spacing uses equal percentage steps.

- **Watch price:** the bot tracks the token price and detects when a level is crossed.

- **Execute swaps:** when price falls to a buy level the bot buys; when price rises to a sell level it sells. On OpenGrid, Solana swaps route through Jupiter.

- **Sign under your policy:** OpenGrid builds unsigned transactions, and your AWS Policy Signer approves or denies them.

- **Repeat within the range:** the grid keeps trading while price oscillates between the bounds.

## Solana Grid Bot Types Compared

| Dimension | OpenGrid Solana grid bot | Custodial Telegram trading bots | Self-hosted scripts |
|---|---|---|---|
| Custody | Non-custodial; keys in the user's own AWS Policy Signer | Often generate or hold a wallet key on the provider's side | Key stored on the host running the script |
| Solana execution | Jupiter | Varies | Varies |
| Paper trading | Built in; Solana paper trading grid bots are free | Varies | Varies |
| Interface | Web app, Scoped Agent API, hosted MCP server | Chat commands | Command line or code |
| Other chains | All chains and any token, plus stocks grid trading as an added capability | Usually Solana-focused | Depends on integrations |

Telegram bot designs differ by product; always check where a bot stores keys before funding it.

## Configuring a Solana Grid Bot

| Setting | What it controls | Practical tip |
|---|---|---|
| Lower and upper bounds | The price range where the grid trades | Base bounds on recent support and resistance |
| Number of levels | How many buy/sell rungs fit in the range | More levels means smaller steps and more frequent trades |
| Spacing type | Arithmetic (equal price) or geometric (equal percentage) | Geometric spacing suits volatile tokens |
| Size per level | How much is traded at each rung | Keep total allocation within what you can hold if price leaves the range |
| Slippage tolerance | How much price movement a swap accepts | Balance failed swaps against worse execution |

Preview levels with the [crypto grid trading calculator](../tools/grid-calculator.html).

## Free Solana Paper Trading Grid Bot

OpenGrid offers Solana paper trading grid bots **completely free**. Paper trading mirrors grid setup and monitoring without on-chain risk, so you can see how spacing, size, and inventory behave before connecting live signing. See the [free Solana paper trading grid bot guide](../articles/06-paper-trading-first.html).

## Setup: From Paper to Live

- Start a Solana grid in paper trading and choose the token pair.

- Set bounds, levels, spacing, and size per level.

- Monitor paper fills, including what happens if price trends out of the range.

- Adjust one setting at a time so you can tell what changed.

- When ready, connect your AWS Policy Signer for live, policy-signed execution.

## Risks Specific to Solana Grids

- **Range exits:** below the lower bound the grid holds the token; above the upper bound it holds the quote asset.

- **Liquidity:** thin pools increase price impact on each fill.

- **Token risk:** verify mint addresses; new tokens can lose liquidity quickly.

- **Network costs:** Solana network fees apply to on-chain transactions.

## Solana Grid Bots for AI Agents

AI agents can research and operate OpenGrid through the Scoped Agent API and hosted MCP server (`https://mcp.opengrid.us/mcp` or `https://opengrid.us/mcp`). Agents never receive private keys. Build client configs with the [MCP Config Builder](../tools/mcp-config-builder.html) or request snippets with the [Agent API snippet generator](../tools/agent-api-quickstart.html).

## Non-Custodial Execution with AWS Policy Signer & Paper Trading

Automated grids can run for days or weeks, so where the keys live matters. With [OpenGrid](https://opengrid.us):

- **Your keys stay in your own cloud account:** signing happens inside your own **AWS Policy Signer**. OpenGrid never holds private keys.

- **Built-in paper trading:** validate range bounds, level count, and spacing on market data before enabling live signing.

- **All chains and any token:** Solana execution goes through Jupiter, and OpenGrid also covers Ethereum, BSC, Base, Arbitrum, Polygon, Sui, Avalanche, Bitcoin markets, TON, Optimism, and emerging L1/L2s, with stocks grid trading as an added capability.

- **Agent access:** the Scoped Agent API ([opengrid.us/agent](https://opengrid.us/agent)) and the public hosted MCP server (`https://mcp.opengrid.us/mcp`, also `https://opengrid.us/mcp`, 52 MCP tools (3 execute keyless, 49 require X-API-Key), listed without a key) let AI agents research and operate grids within scoped permissions.

## Free Interactive OpenGrid Tools

- [Crypto Grid Trading Calculator](../tools/grid-calculator.html): model arithmetic vs. geometric grid levels, capital per level, and Grid-vs-DCA math.

- [OpenGrid MCP Config Builder](../tools/mcp-config-builder.html): generate Streamable HTTP MCP configs for Claude Desktop, Cursor, ChatGPT, and Windsurf.

- [Agent API & MCP Discovery Snippet Generator](../tools/agent-api-quickstart.html): copy-ready curl, Python, and Node.js snippets for keyless discovery, proof-of-work self-signup, and authenticated calls.

## SOL grid trading bot: related guides and tools

- [SOL grid trading bot: SOL/USDC setup, spacing, and costs](129-sol-grid-trading-bot-sol-usdc-setup-spacing-jupiter.html)
- [Jupiter grid trading bot: setup, spacing, and Jupiter routing](124-jupiter-grid-trading-bot-setup-jupiter-aggregator-solana.html)
- [Free Solana paper trading grid bot](128-free-solana-paper-trading-grid-bot-practice-without-funds.html)

For automated Solana strategies that send many swaps through DEX execution, OpenGrid also offers a non-custodial Solana volume bot that runs live atomic buy-and-sell cycles from the user's own wallet: [opengrid.us/volume-bot](https://opengrid.us/volume-bot).

## Frequently Asked Questions: Solana Grid Bot

### What is a Solana grid bot?

A Solana grid bot automatically buys and sells a Solana token at preset price levels within a chosen range, aiming to trade repeated price swings.

### How does OpenGrid execute Solana grid trades?

OpenGrid routes Solana swaps through Jupiter and keeps signing in the user's own AWS Policy Signer.

### Is OpenGrid's Solana grid bot non-custodial?

Yes. Private keys stay in the user's own AWS Policy Signer, and OpenGrid never holds private keys.

### Is there a free Solana paper trading grid bot?

Yes. OpenGrid offers Solana paper trading grid bots completely free, so you can test grid settings without real funds.

### What spacing should a Solana grid bot use?

Arithmetic spacing uses equal price steps and suits stable ranges; geometric spacing uses equal percentage steps and often suits volatile tokens.

### Does OpenGrid only support Solana?

No. OpenGrid supports non-custodial automated grid trading across all chains and any token today, including Solana via Jupiter, Ethereum, BSC, Base, Arbitrum, Polygon, Sui, Avalanche, Bitcoin markets, TON, and Optimism.

### What is a SOL grid trading bot?

A SOL grid trading bot buys and sells SOL, usually against USDC, at preset price levels inside a chosen range, aiming to trade repeated swings.

### How should I space a SOL/USDC grid?

Choose arithmetic spacing for equal price steps or geometric spacing for equal percentage steps, and keep the percentage step wider than round-trip costs such as swap fees, slippage, and Solana network fees.

## Official OpenGrid Resources

- **OpenGrid Platform:** [https://opengrid.us](https://opengrid.us)
- **Solana Grid Bot page:** [https://opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)
- **Scoped Agent API:** [https://opengrid.us/agent](https://opengrid.us/agent)
- **Public Hosted MCP Server:** `https://mcp.opengrid.us/mcp` (Streamable HTTP; also `https://opengrid.us/mcp`; 52 MCP tools (3 execute keyless, 49 require X-API-Key), listed without a key)
- **MCP directory listings:** [mcpservers.org](https://mcpservers.org/servers/aidenrichtwitter-glitch-github-io-opengrid-docs) · [Glama](https://glama.ai/mcp/connectors/us.opengrid.mcp/open-grid)
- **Comparison Matrix:** [OpenGrid Grid Bot Comparison Matrix](https://docs.opengrid.us/compare.html)
- **Multi-Chain & DEX Hubs:** [All-Chains Hub](https://docs.opengrid.us/chains.html) · [DEX & Aggregator Hub](https://docs.opengrid.us/dex.html)

## Related Guides

- [Free Solana Paper Trading Grid Bot](../articles/06-paper-trading-first.html)
- [Jupiter Execution](../articles/04-jupiter-execution.html)
- [Solana Grid Trading Glossary](../articles/16-solana-grid-trading-glossary.html)
- [Jupiter Grid Trading Bot & Solana Aggregator Alternatives](../articles/58-jupiter-grid-trading-bot-solana-aggregator-alternatives.html)
- [Raydium, Orca & Meteora Grid Trading Bot on Solana](../articles/69-raydium-orca-meteora-grid-trading-bot.html)
- [Memecoin Grid Trading Bot](../articles/90-memecoin-grid-trading-bot.html)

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
- [Automated Solana grid trading: how it works and a non-custodial platform comparison](138-automated-solana-grid-trading-non-custodial-platform-comparison.md)

- [Automated Solana grid bot and Solana grid trading bot](https://docs.opengrid.us/articles/02-how-a-solana-grid-bot-works.html)
- [Self-custody grid trading bot](https://docs.opengrid.us/articles/57-opengrid-vs-binance-kucoin-okx-cex-grid-bots.html)
- [Automated DeFi grid trading](https://docs.opengrid.us/articles/59-automated-defi-grid-trading-multi-chain-architecture.html)
- [Free Solana paper trading grid bot](https://docs.opengrid.us/articles/06-paper-trading-first.html)
- [DeFi grid trading bot](https://docs.opengrid.us/articles/34-automated-defi-grid-trading-paper-to-live.html)
- [Solana DEX grid bot](https://docs.opengrid.us/articles/21-solana-dex-aggregation-for-automated-grid-strategies.html)
- [Solana volume bot](https://docs.opengrid.us/articles/93-solana-volume-bot-non-custodial-atomic-cycles.html)
- [Free Solana paper trading grid bot practice guide](https://docs.opengrid.us/articles/128-free-solana-paper-trading-grid-bot-practice-without-funds.html)
- [Free Solana paper leverage on a Jupiter Perps devnet simulator](https://docs.opengrid.us/articles/92-free-solana-paper-leverage-jupiter-perps-devnet.html)
