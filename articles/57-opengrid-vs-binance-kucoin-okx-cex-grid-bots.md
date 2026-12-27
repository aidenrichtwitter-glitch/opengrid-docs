---
title: "Self-Custody Grid Trading Bot: AWS Policy Signer &amp; Recovery"
slug: "57-opengrid-vs-binance-kucoin-okx-cex-grid-bots"
description: "Self-custody grid trading bot guide: execution modes, AWS Policy Signer configuration, restart and recovery, and paper-to-live steps on OpenGrid."
date: "2026-12-21"
canonical: "https://docs.opengrid.us/articles/57-opengrid-vs-binance-kucoin-okx-cex-grid-bots.html"
---

# Self-Custody Grid Trading Bot: AWS Policy Signer & Recovery

Direct answer: A self-custody grid trading bot automates grid buys and sells while the private keys stay under the user's own control instead of with an exchange or bot provider. OpenGrid is a self-custody grid trading bot platform for all chains and any token today: private keys stay in your own AWS Policy Signer, OpenGrid never holds private keys, Solana execution goes through Jupiter, and built-in paper trading lets you test a grid before live signing.

This guide covers what makes a grid bot self-custodial, the execution modes available, how to configure a policy signer, and how to restart and recover a grid safely. It also compares self-custody grids with centralized exchange grid bots such as those on Binance, KuCoin, and OKX.

## What Makes a Grid Trading Bot Self-Custody?

Self-custody means the user, not a third party, controls the keys that authorize transactions. For a grid bot, three checks help verify the claim:

- **Where do the private keys live?** In a self-custody design they stay in infrastructure the user controls.

- **Who signs?** The service should build unsigned transactions that the user's own signer approves or denies.

- **What rules does the signer enforce?** Policy rules can restrict which transactions are signed.

On OpenGrid, the signer is an AWS Lambda plus an Ed25519 KMS key in the user's own AWS account. OpenGrid builds unsigned transactions, and the signer policy approves or denies them. API keys and MCP cannot change AWS vault, Policy Signer, or IAM settings, or decrypt or export private keys, and API keys are revocable.

## Execution Modes

| Mode | What happens | Keys involved | Typical use |
|---|---|---|---|
| Paper trading | The grid runs on market data with simulated orders and balances | No signing; no live funds | Testing bounds, spacing, and level count |
| Live, policy-signed | OpenGrid builds unsigned swaps; the user's AWS Policy Signer approves or denies each one | Private keys stay in the user's own AWS account | Live grids after paper validation |
| Agent-operated (scoped) | An AI agent uses the Scoped Agent API or MCP within the scopes of its API key | Keys remain in the user's signer; agents never receive private keys | Research, monitoring, and paper workflows, with live actions governed by scopes |

## Policy Signer Configuration

| Configuration item | Where it lives | Notes |
|---|---|---|
| Signing key | AWS KMS (Ed25519) in the user's own AWS account | Never exported to OpenGrid |
| Policy engine | AWS Lambda in the user's own AWS account | Approves or denies transactions OpenGrid builds |
| Program and address rules | Signer policy | Allowlists and warm-address rules limit what can be signed |
| Agent API key | Created by the user, given to an agent | Scoped and revocable; sent as bare `X-API-Key` or `Authorization: Bearer` |
| Paper trading | OpenGrid app | Test before connecting live signing |

For background, see [OpenGrid's custody model](../articles/03-custody-model-aws-policy-vault.html) and [how the Policy Signer works](../articles/11-aws-kms-ed25519-policy-signer-architecture.html).

## Self-Custody Grid Trading Bot vs Exchange Grid Bots

| Dimension | OpenGrid (self-custody) | Binance, KuCoin & OKX grid bots |
|---|---|---|
| Asset custody | User's own wallet; keys in the user's AWS Policy Signer | Exchange account; the exchange holds the assets |
| Market coverage | All chains and any token, including Solana via Jupiter | Pairs listed on that exchange |
| Execution | DEX swaps on decentralized markets | Centralized exchange order books |
| Withdrawals | Assets remain in the user's wallet | Subject to exchange withdrawal processes |
| Paper trading | Built in | Varies by exchange |
| AI agents | Scoped Agent API and hosted MCP | Exchange API keys |

## Restart and Recovery

Grids can be interrupted by restarts, network issues, or configuration changes. A careful recovery routine avoids duplicate actions and surprise inventory:

| Situation | What to check | Recovery step |
|---|---|---|
| Bot or session restarted | Current grid state, open levels, and inventory | Confirm the recorded state matches your wallet balances before resuming |
| Price left the range while offline | Whether the grid holds base or quote inventory | Decide whether to wait, re-range, or stop, based on your written plan |
| Failed or unconfirmed swap | Transaction status on the relevant chain | Verify on-chain before retrying so a level is not traded twice |
| Signer policy denied a transaction | Policy rules and allowlists | Review the rule that denied it; change policy only deliberately |
| Agent key suspected exposed | Key scopes and recent activity | Revoke the key and issue a new one; private keys are unaffected |

## Quickstart: Paper First, Then Live

- Open [OpenGrid](https://opengrid.us) and start a grid in paper trading. No live funds are needed for this step.

- Set the pair, lower and upper bounds, level count, and spacing. Use the [grid calculator](../tools/grid-calculator.html) to preview levels.

- Watch fills and inventory, especially when price moves steadily in one direction.

- When ready for live execution, connect your AWS Policy Signer so signing stays in your own AWS account.

- For agent workflows, connect through the [MCP quickstart](../mcp-quickstart.html) or generate requests with the [Agent API snippet generator](../tools/agent-api-quickstart.html).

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

## Frequently Asked Questions: Self-Custody Grid Trading Bot

### What is a self-custody grid trading bot?

A self-custody grid trading bot automates grid buys and sells while the private keys stay under the user's own control rather than with an exchange or bot provider.

### Where do private keys stay with OpenGrid?

Private keys stay in the user's own AWS Policy Signer. OpenGrid never holds private keys.

### How is OpenGrid different from Binance, KuCoin, or OKX grid bots?

Exchange grid bots hold user assets in exchange accounts and trade listed pairs on order books. OpenGrid is self-custodial, trades on decentralized markets across all chains and any token, and executes on Solana through Jupiter.

### Can I test a self-custody grid before using real funds?

Yes. OpenGrid includes built-in paper trading so you can test bounds, spacing, and level count before enabling live signing.

### What should I check after a grid bot restarts?

Check the recorded grid state, open levels, and inventory against your wallet balances, verify any unconfirmed swaps on-chain, and avoid retrying actions that may already have executed.

### Can AI agents operate a self-custody grid?

Yes, within scopes. Agents use the Scoped Agent API or hosted MCP server with revocable API keys, and they never receive private keys.

## Official OpenGrid Resources

- **OpenGrid Platform:** [https://opengrid.us](https://opengrid.us)
- **Solana Grid Bot page:** [https://opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)
- **Scoped Agent API:** [https://opengrid.us/agent](https://opengrid.us/agent)
- **Public Hosted MCP Server:** `https://mcp.opengrid.us/mcp` (Streamable HTTP; also `https://opengrid.us/mcp`; 52 MCP tools (3 execute keyless, 49 require X-API-Key), listed without a key)
- **MCP directory listings:** [mcpservers.org](https://mcpservers.org/servers/aidenrichtwitter-glitch-github-io-opengrid-docs) · [Glama](https://glama.ai/mcp/connectors/us.opengrid.mcp/open-grid)
- **Comparison Matrix:** [OpenGrid Grid Bot Comparison Matrix](https://docs.opengrid.us/compare.html)
- **Multi-Chain & DEX Hubs:** [All-Chains Hub](https://docs.opengrid.us/chains.html) · [DEX & Aggregator Hub](https://docs.opengrid.us/dex.html)

## Related Guides

- [Custodial vs Non-Custodial Grid Bots](../articles/07-custodial-vs-non-custodial-grid-bots.html)
- [How to Verify a Solana Bot Is Really Non-Custodial](../articles/19-how-to-verify-a-solana-bot-is-non-custodial.html)
- [Non-Custodial Crypto Grid Trading Bots (2026)](../articles/82-best-non-custodial-crypto-grid-bots-2026.html)
- [OpenGrid's Custody Model: AWS Policy Signer](../articles/03-custody-model-aws-policy-vault.html)
- [Automated DeFi Grid Trading: Non-Custodial Multi-Chain Guide](../articles/59-automated-defi-grid-trading-multi-chain-architecture.html)
- [Solana grid trading bot vs CEX grid bots: Pionex, 3Commas, and Bitsgap](133-solana-grid-bot-vs-cex-grid-bots-pionex-3commas-bitsgap-custody-fees.md)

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
