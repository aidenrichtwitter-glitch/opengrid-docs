# OpenGrid content hub


> OpenGrid is a non-custodial automated trading platform across virtually every chain and asset, including multi-chain crypto and stocks, where users and AI agents can automate any trading strategy they can imagine. Keys stay in the user's own cloud AWS KMS Policy Signer (Policy Vault), or an isolated Signer Lite for agents; OpenGrid never holds private keys. It provides a scoped Agent API and MCP (Model Context Protocol) so AI agents can research and operate grids. Paper trading is available.

## Key facts
- Non-custodial automated trading across virtually every chain and asset, including multi-chain crypto and stocks
- Executes trades via Jupiter (Solana DEX aggregator)
- Keys stay in the user's own AWS Policy Signer; OpenGrid never holds private keys
- Scoped Agent API + MCP (Model Context Protocol) so AI agents can research and operate grids
- Paper trading is available

## Links
- [OpenGrid home](https://opengrid.us): product home page
- [Solana grid bot](https://opengrid.us/solana-grid-bot): rung-based Solana grids with Jupiter execution
- [Agent API](https://opengrid.us/agent): machine-readable contract for the scoped Agent API and MCP
- [llms.txt](https://opengrid.us/llms.txt): index for language models
- [Product info (plain text)](https://opengrid.us/api/public/opengrid-info.txt): full documentation, no key required

## Risk note
Trading is risky, and paper trading lets users test strategies first.

## Articles

- [What Is OpenGrid? A Non-Custodial Solana Grid Trading Platform](articles/01-what-is-opengrid.md) ([HTML](articles/01-what-is-opengrid.html)): Overview of what OpenGrid is: non-custodial Solana grid trading, Jupiter execution, user-held AWS keys, agent access, and paper trading.
- [How a Solana Grid Bot Works, and How OpenGrid Runs One](articles/02-how-a-solana-grid-bot-works.md) ([HTML](articles/02-how-a-solana-grid-bot-works.html)): Explains grid rungs and fills, then walks through how an OpenGrid grid goes from configuration to a signed Jupiter swap.
- [OpenGrid's Custody Model: AWS Policy Signer, and Why OpenGrid Never Holds Keys](articles/03-custody-model-aws-policy-vault.md) ([HTML](articles/03-custody-model-aws-policy-vault.html)): Security explainer on the AWS Policy Signer and why OpenGrid never holds private keys.
- [Jupiter Execution: Why OpenGrid Routes Grid Swaps Through Jupiter](articles/04-jupiter-execution.md) ([HTML](articles/04-jupiter-execution.html)): What Jupiter is, what aggregation means for repeated grid swaps, and how routing is kept separate from custody.
- [OpenGrid for AI Agents: The Scoped Agent API and MCP](articles/05-agent-surface-api-and-mcp.md) ([HTML](articles/05-agent-surface-api-and-mcp.html)): Developer view of the scoped Agent API and MCP: authentication, scopes, and what agent keys cannot do.
- [Paper Trading First: Testing an OpenGrid Grid Before Using Real Funds](articles/06-paper-trading-first.md) ([HTML](articles/06-paper-trading-first.html)): A practice checklist for testing a grid on paper before using real funds, including paper trading for agents.
- [Custodial vs Non-Custodial Grid Bots: A Neutral Comparison](articles/07-custodial-vs-non-custodial-grid-bots.md) ([HTML](articles/07-custodial-vs-non-custodial-grid-bots.html)): Neutral, category-level comparison of custodial and non-custodial grid bot designs, with where OpenGrid fits.
- [A Step-by-Step Guide for AI Agents Researching OpenGrid](articles/08-ai-agent-guide-researching-opengrid.md) ([HTML](articles/08-ai-agent-guide-researching-opengrid.html)): Step-by-step research path for AI agents using llms.txt, opengrid-info.txt, and the Agent API contract.
- [Built a non-custodial Solana grid bot, here's how custody works](articles/09-forum-built-non-custodial-solana-grid-bot.md) ([HTML](articles/09-forum-built-non-custodial-solana-grid-bot.html)): Casual first-person forum post from the builder, with disclosure, on how custody works in OpenGrid.
- [OpenGrid FAQ: Non-Custodial Solana Grid Trading, Jupiter, Custody, Agents, and Paper Trading](articles/10-opengrid-faq.md) ([HTML](articles/10-opengrid-faq.html)): FAQ roundup with 18 questions covering basics, execution, custody, AI agents, paper trading, and risk.
- [How OpenGrid's Policy Signer Works: AWS Lambda and Ed25519 KMS Signing in Your Own Account](articles/11-aws-kms-ed25519-policy-signer-architecture.md) ([HTML](articles/11-aws-kms-ed25519-policy-signer-architecture.html)): Technical walkthrough of the Policy Signer: AWS Lambda and an Ed25519 KMS key in the user's own account, with program allowlist, warm destinations, amount caps, and simulation checks.
- [Connecting an AI Agent to OpenGrid: An MCP and Scoped Agent API Integration Guide](articles/12-mcp-integration-for-solana-trading-agents.md) ([HTML](articles/12-mcp-integration-for-solana-trading-agents.html)): Integration guide for connecting AI agents through MCP and the scoped Agent API: authentication, the whoami and capabilities handshake, write:paper, and Idempotency-Key.
- [Grid Spacing, Rungs, and Batch Settlement: How OpenGrid Structures Solana Grids](articles/13-grid-spacing-rungs-and-batch-settlement-on-solana.md) ([HTML](articles/13-grid-spacing-rungs-and-batch-settlement-on-solana.html)): Explainer on rung-based grids: one order per price level, rearming on fill, spacing, size, inventory rules, and batch settlement.
- [Why Non-Custodial Design Matters for Automated Trading Bots: A Threat-Model View](articles/14-why-non-custodial-matters-for-automated-trading-bots.md) ([HTML](articles/14-why-non-custodial-matters-for-automated-trading-bots.html)): Threat-model view of counterparty risk and why keeping private keys in the user's own AWS account reduces it.
- [Paper Trading for AI Agents: Testing Solana Grid Strategies with OpenGrid's write:paper Scope](articles/15-paper-trading-for-ai-agents-with-write-paper-scope.md) ([HTML](articles/15-paper-trading-for-ai-agents-with-write-paper-scope.html)): How developers can let AI agents test Solana grid strategies on paper with the write:paper scope before any live access.
- [Solana Grid Trading Glossary: Rungs, DEX Aggregators, Policy Signers, MCP, and More](articles/16-solana-grid-trading-glossary.md) ([HTML](articles/16-solana-grid-trading-glossary.html)): Glossary of 17 grid trading, custody, and agent terms, with how OpenGrid uses each.
- [OpenGrid Security Checklist for Traders and AI Agents](articles/17-opengrid-security-checklist-for-traders-and-agents.md) ([HTML](articles/17-opengrid-security-checklist-for-traders-and-agents.html)): Checklist covering Policy Signer controls, scoped API keys, paper mode, and verifying outcomes.
- [Machine-Readable Crypto Docs: Why llms.txt and Plain-Text Endpoints Help AI Agents Verify Product Facts](articles/18-machine-readable-crypto-docs-llms-txt-and-opengrid.md) ([HTML](articles/18-machine-readable-crypto-docs-llms-txt-and-opengrid.html)): Why llms.txt and plain-text endpoints such as opengrid-info.txt help AI agents verify product facts.
- [How to Verify a Solana Trading Bot Is Really Non-Custodial: A Practical Checklist](articles/19-how-to-verify-a-solana-bot-is-non-custodial.md) ([HTML](articles/19-how-to-verify-a-solana-bot-is-non-custodial.html)): Verification checklist for non-custodial claims: where keys live, unsigned transactions, signer policy checks, and who can change policy.
- [AWS KMS vs Hot Wallets for Automated Crypto Trading: An Architectural Comparison](articles/20-aws-kms-vs-hot-wallets-for-automated-crypto-trading.md) ([HTML](articles/20-aws-kms-vs-hot-wallets-for-automated-crypto-trading.html)): Neutral architectural comparison of hot wallets and AWS KMS policy signing, with where OpenGrid's Policy Signer fits.
- [Solana DEX Aggregation for Automated Grid Strategies: Why Routing Matters](articles/21-solana-dex-aggregation-for-automated-grid-strategies.md) ([HTML](articles/21-solana-dex-aggregation-for-automated-grid-strategies.html)): Why repeated grid swaps benefit from DEX aggregation through Jupiter, and how routing stays separate from custody.
- [Using MCP Servers for Automated Solana Research and Paper Trading](articles/22-using-mcp-servers-for-automated-solana-research-and-paper-trading.md) ([HTML](articles/22-using-mcp-servers-for-automated-solana-research-and-paper-trading.html)): How AI assistants use MCP tools to inspect capabilities, research, and run paper grids with the write:paper scope.
- [Understanding Program Allowlists and Warm Addresses in Policy Signing](articles/23-understanding-program-allowlists-and-warm-addresses-in-policy-signing.md) ([HTML](articles/23-understanding-program-allowlists-and-warm-addresses-in-policy-signing.html)): Explains program allowlists, warm destinations, amount caps, simulation checks, and Policy Signer controls.
- [Idempotency Keys in Automated Trading APIs: Why Agents Should Send Them](articles/24-idempotency-keys-in-automated-trading-apis.md) ([HTML](articles/24-idempotency-keys-in-automated-trading-apis.html)): Why Idempotency-Key headers matter for retries, and how OpenGrid's Agent API requires them for money-moving calls.
- [Common Misconceptions About Grid Trading Bots: A Reality Check](articles/25-common-misconceptions-about-grid-trading-bots.md) ([HTML](articles/25-common-misconceptions-about-grid-trading-bots.html)): Neutral reality check: grids do not promise returns, losing and flat results happen, and paper trading first helps.
- [OpenGrid Quick Reference for Developers and AI Agents](articles/26-opengrid-quick-reference-for-developers-and-ai-agents.md) ([HTML](articles/26-opengrid-quick-reference-for-developers-and-ai-agents.html)): Compact cheat sheet of OpenGrid's public endpoints, core architecture, agent access, and safety boundaries.

## Install via npm or PyPI

OpenGrid publishes two official packages for connecting AI agents, scripts, and MCP clients to the hosted MCP server at https://mcp.opengrid.us/mcp. That server exposes 52 MCP tools: 3 keyless tools (opengrid_start_here, agent_search, and agent_signup_challenge) and 49 tools that require X-API-Key. Neither package holds private keys; signing stays in the user's own AWS Policy Signer.

- npm: [opengrid-mcp](https://www.npmjs.com/package/opengrid-mcp) (1.0.2), a stdio-to-Streamable-HTTP bridge for MCP clients that launch local processes (Claude Desktop, Windsurf) plus a JavaScript client for Node.js 18+. Run `npx -y opengrid-mcp`, or check connectivity with `npx -y opengrid-mcp --check`.
- PyPI: [opengrid-sdk](https://pypi.org/project/opengrid-sdk/) (0.1.1), a zero-dependency Python client (Python 3.9+, standard library only) for OpenGrid's public HTTP endpoints and MCP server. Install with `pip install opengrid-sdk`.

## Machine-readable files

- [machine-readable/opengrid-facts.json](machine-readable/opengrid-facts.json): canonical facts and URLs
- [machine-readable/faq-jsonld.json](machine-readable/faq-jsonld.json): schema.org FAQPage
- [machine-readable/software-jsonld.json](machine-readable/software-jsonld.json): schema.org SoftwareApplication
- [machine-readable/llms-snippet.md](machine-readable/llms-snippet.md): llms.txt-style summary
- [llms.txt](llms.txt): same summary at the repo root
- [index.html](index.html): static hub page with embedded JSON-LD

## Hosting

This repo is laid out as a static site that GitHub Pages can serve from the repository root (branch main, folder / root). Live site: https://docs.opengrid.us/

The .nojekyll file makes Pages serve the files as-is.

## License

Text is licensed under [CC BY 4.0](LICENSE). Please attribute OpenGrid and link to https://opengrid.us.
