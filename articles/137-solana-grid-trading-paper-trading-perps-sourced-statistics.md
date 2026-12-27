# Solana Grid Trading, Paper Trading and Perps: Sourced Statistics (Fees, Volume, Breakeven Spacing, MCP)

> **Canonical HTML:** https://docs.opengrid.us/articles/137-solana-grid-trading-paper-trading-perps-sourced-statistics.html  
> **Updated:** 2026-12-26

[← OpenGrid Docs Hub](../index.html) · [Grid Fee Break-Even Calculator](../tools/grid-fee-breakeven-calculator.html) · [Solana Grid Bot](https://opengrid.us/solana-grid-bot) · [Paper Trading](https://opengrid.us/paper-trading) · [Paper Leverage](https://opengrid.us/paper-leverage)

Updated 2026-12-26 · OpenGrid Documentation · [Markdown version](137-solana-grid-trading-paper-trading-perps-sourced-statistics.md)

**Last verified: Dec 26, 2026 (about 10:20 PM CT).** Market figures are snapshots from that check and change daily. Protocol constants change only when the underlying protocol changes.

<div class="answer-box"><strong>Short answer:</strong> A Solana transaction pays a base fee of 5,000 lamports (0.000005 SOL) per signature plus an optional priority fee equal to the compute unit price times the compute unit limit, and Solana mainnet currently runs 200 ms slots. On DefiLlama, Solana DEX volume was about $36.03 billion over the trailing 30 days, Jupiter Aggregator volume about $8.07 billion, and Jupiter Perpetual Exchange volume about $6.32 billion, with Jupiter Perps TVL about $551.9 million (checked Dec 26, 2026). For a spot grid, the break-even geometric spacing is about twice the cost per fill: 0.1001% at a 0.05% fee tier, 0.3005% at 0.15%, 0.5013% at 0.25%, and 1.0050% at 0.50%, before network fees. Every figure below names its source, link, and date.</div>

## Key statistics at a glance

| Statistic | Value | Period / as of | Source |
| --- | --- | --- | --- |
| Solana base fee per signature | 5,000 lamports = 0.000005 SOL | Current docs, checked Dec 26, 2026 | [Solana Docs: Fee Structure](https://solana.com/docs/core/fees/fee-structure) |
| Solana target slot time on mainnet | 200 ms | Docs state "Mainnet runs 200ms slots"; checked Dec 26, 2026 | [Solana Docs: Compute Budget](https://solana.com/docs/core/fees/compute-budget) |
| Maximum compute units per transaction | 1,400,000 CU | Current docs, checked Dec 26, 2026 | [Solana Docs: Compute Budget](https://solana.com/docs/core/fees/compute-budget) |
| Solana chain TVL | $4,071,919,009 | Snapshot, Dec 26, 2026, 10:18 PM CT | [DefiLlama Solana chain](https://defillama.com/chain/solana) |
| Solana DEX volume | $36,026,109,633 | Trailing 30 days, checked Dec 26, 2026 | [DefiLlama Solana DEXs](https://defillama.com/dexs/chain/solana) |
| Jupiter Aggregator volume | $8,071,556,410 | Trailing 30 days, checked Dec 26, 2026 | [DefiLlama Jupiter Aggregator](https://defillama.com/protocol/jupiter-aggregator) |
| Jupiter Perpetual Exchange volume | $6,316,150,973 | Trailing 30 days, checked Dec 26, 2026 | [DefiLlama Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) |
| Jupiter Perpetual Exchange TVL | $551,877,786 | Data point Dec 26, 2026, 9:31 PM CT | [DefiLlama Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) |
| Jupiter Perps trading leverage range (JLP markets) | 1.1x – 250x | Current docs, checked Dec 26, 2026 | [Jupiter Docs: Perps](https://docs.jup.ag/user-docs/trade/perps) |
| Jupiter Perps base fee (JLP markets) | 0.06% of trade size, open and close | Current docs, checked Dec 26, 2026 | [Jupiter Docs: Perps Fees](https://docs.jup.ag/user-docs/trade/perps/fees) |
| OpenGrid hosted MCP server tools | 52 tools: 3 keyless, 49 require X-API-Key | Keyless tools/list, Dec 26, 2026 | [OpenGrid MCP endpoint](https://mcp.opengrid.us/mcp) |

## 1. Solana network and transaction fee mechanics

Solana charges a base fee for every signature and an optional prioritization fee. The Solana documentation summarizes the total as: base fee (5,000 lamports per signature, 50% burned) plus priority fee (compute unit price × compute unit limit ÷ 1,000,000 lamports, 100% to the validator). The fee is charged whether the transaction succeeds or fails. Source: [Solana Docs: Fee Structure](https://solana.com/docs/core/fees/fee-structure), checked Dec 26, 2026.

| Parameter | Value | Notes | Source |
| --- | --- | --- | --- |
| Base fee | 5,000 lamports per signature | Charged per signature, including precompile signature verifications | [Fee Structure](https://solana.com/docs/core/fees/fee-structure) |
| Base fee distribution | 50% burned, 50% to the block-producing validator | `DEFAULT_BURN_PERCENT = 50` | [Fee Structure](https://solana.com/docs/core/fees/fee-structure) |
| Priority fee formula | ceil(compute_unit_price × compute_unit_limit ÷ 1,000,000) lamports | Price is in micro-lamports per CU; applies to legacy and v0 transactions | [Fee Structure](https://solana.com/docs/core/fees/fee-structure) |
| Default compute unit price | 0 micro-lamports | Default priority fee is 0 | [Fee Structure](https://solana.com/docs/core/fees/fee-structure) |
| Priority fee distribution | 100% to the validator | Per SIMD-0096 | [Fee Structure](https://solana.com/docs/core/fees/fee-structure) |
| Priority fee basis | Requested CU limit, not CU used | Setting a limit higher than needed pays for unused compute | [Fee Structure](https://solana.com/docs/core/fees/fee-structure) |
| Default CU limit per non-builtin instruction | 200,000 CU | Used when no SetComputeUnitLimit instruction is present | [Compute Budget](https://solana.com/docs/core/fees/compute-budget) |
| Default CU limit per builtin instruction | 3,000 CU | Per SIMD-0170 | [Compute Budget](https://solana.com/docs/core/fees/compute-budget) |
| Maximum CU limit per transaction | 1,400,000 CU | `MAX_COMPUTE_UNIT_LIMIT` | [Compute Budget](https://solana.com/docs/core/fees/compute-budget) |
| Target slot time | 200 ms | "Mainnet runs 200ms slots"; SIMD-0525 reduces the target from 400 ms to 200 ms in stages and is marked Activated | [Compute Budget](https://solana.com/docs/core/fees/compute-budget), [SIMD-0525](https://github.com/solana-foundation/solana-improvement-documents/blob/main/proposals/0525-reduce-slot-times.md) |
| Compute units per block | 50,000,000 | At 200 ms slots with SIMD-0286 active | [Compute Budget](https://solana.com/docs/core/fees/compute-budget) |
| Compute units per writable account per block | 20,000,000 | Same conditions | [Compute Budget](https://solana.com/docs/core/fees/compute-budget) |

All rows in this table were checked on Dec 26, 2026 against the official documentation source for solana.com/docs (solana-foundation/solana-com repository, commit 7e2bec2, Dec 24, 2026).

### 1.1 Worked network-fee examples

These are arithmetic examples of the documented formula, not measurements of current network priority prices. USD values use the SOL price of $59.92 from [CoinGecko](https://www.coingecko.com/en/coins/solana) (last updated Dec 26, 2026, 10:18 PM CT). Each example assumes one signature.

| Scenario (assumption) | Priority fee | Total fee per transaction | In SOL | In USD at $59.92 |
| --- | --- | --- | --- | --- |
| Base fee only | 0 lamports | 5,000 lamports | 0.000005000 SOL | $0.000300 |
| 200,000 CU limit at 10,000 micro-lamports/CU | 2,000 lamports | 7,000 lamports | 0.000007000 SOL | $0.000419 |
| 400,000 CU limit at 50,000 micro-lamports/CU | 20,000 lamports | 25,000 lamports | 0.000025000 SOL | $0.001498 |
| 1,400,000 CU limit (maximum) at 100,000 micro-lamports/CU | 140,000 lamports | 145,000 lamports | 0.000145000 SOL | $0.008688 |

For grid bots, the network fee is small in absolute terms but is paid on every fill, so it matters most for small order sizes. Section 3 adds it to the break-even calculation.

## 2. Solana DEX, Jupiter aggregator, and Jupiter Perps statistics

DefiLlama tracks DEX volume, aggregator volume, perpetual volume, fees, and TVL. The figures below were read from DefiLlama's public API and protocol pages on Dec 26, 2026 at about 10:18 PM CT. "30 days" means DefiLlama's trailing 30-day total at that time.

| Metric | 24 hours | 7 days | 30 days | All time | Source |
| --- | --- | --- | --- | --- | --- |
| Solana DEX volume | $1,038,249,717 (includes the current partial day) | $7,536,321,822 | $36,026,109,633 | $3,468,798,756,725 | [DefiLlama Solana DEXs](https://defillama.com/dexs/chain/solana) |
| Jupiter Aggregator volume | $283,582,729 (includes the current partial day) | $1,700,904,381 | $8,071,556,410 | $1,449,430,867,773 | [DefiLlama Jupiter Aggregator](https://defillama.com/protocol/jupiter-aggregator) |
| Solana aggregator volume (all aggregators tracked) | $389,040,901 (includes the current partial day) | $2,693,684,129 | $12,843,884,094 | $1,688,043,399,455 | [DefiLlama Solana aggregators](https://defillama.com/aggregators/chain/solana) |
| Jupiter Perpetual Exchange volume | $103,121,959 | $1,035,618,860 | $6,316,150,973 | $533,672,828,131 | [DefiLlama Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) |
| Jupiter Perpetual Exchange fees | $128,886 | $1,355,475 | $9,509,686 | $852,729,449.54 | [DefiLlama Jupiter Perpetual Exchange](https://defillama.com/protocol/jupiter-perpetual-exchange) |
| Jupiter Aggregator fees | not reported | $165,972 | $1,018,658 | $113,937,063 | [DefiLlama API, Jupiter Aggregator fees](https://api.llama.fi/summary/fees/jupiter-aggregator) |

TVL snapshot: Solana chain TVL $4,071,919,009 ([DefiLlama Solana chain](https://defillama.com/chain/solana)); Jupiter Perpetual Exchange TVL $551,877,786 at the data point timestamped Dec 26, 2026, 9:31 PM CT ([DefiLlama API](https://api.llama.fi/protocol/jupiter-perpetual-exchange)). DefiLlama describes Jupiter Perps volume as "Notional volume of all trades including leverage on the perp exchange."

### 2.1 Jupiter Perps parameters and fees

| Parameter | Value | Source |
| --- | --- | --- |
| Markets on the JLP model | SOL, ETH, BTC | [Jupiter Docs: Perps](https://docs.jup.ag/user-docs/trade/perps) |
| Maximum leverage (JLP markets) | 250x | [Jupiter Docs: Perps](https://docs.jup.ag/user-docs/trade/perps) |
| Leverage range (JLP markets) | 1.1x – 250x | [Jupiter Docs: Perps](https://docs.jup.ag/user-docs/trade/perps) |
| Protocol-level `max_lev` in the liquidation formula | 500 (defines minimum maintenance margin; distinct from the 250x trading maximum) | [Jupiter Docs: Liquidation](https://docs.jup.ag/user-docs/trade/perps/liquidation) |
| Maximum positions | 6 (one per market/side) | [Jupiter Docs: Perps](https://docs.jup.ag/user-docs/trade/perps) |
| Maximum limit orders | 20 per pair and side | [Jupiter Docs: Perps](https://docs.jup.ag/user-docs/trade/perps) |
| Minimum collateral | $10 per new position | [Jupiter Docs: Perps](https://docs.jup.ag/user-docs/trade/perps) |
| Base fee | 0.06% of trade size, on open and close | [Jupiter Docs: Perps Fees](https://docs.jup.ag/user-docs/trade/perps/fees) |
| Swap fee inside Perps | 0.10% base (0.02% between two stablecoins), adjusted by weightage | [Jupiter Docs: Perps Fees](https://docs.jup.ag/user-docs/trade/perps/fees) |
| JLP mint/burn fee | 0.20% base, adjusted by weightage | [Jupiter Docs: Perps Fees](https://docs.jup.ag/user-docs/trade/perps/fees) |
| Borrow fee | Hourly rate from a utilization curve, on the full position size | [Jupiter Docs: Perps Fees](https://docs.jup.ag/user-docs/trade/perps/fees) |
| Liquidation fee (JLP markets) | All remaining collateral | [Jupiter Docs: Perps Fees](https://docs.jup.ag/user-docs/trade/perps/fees) |
| Fee split | 75% of fees to the JLP pool, 25% sent to Jupiter | [DefiLlama Jupiter Perpetual Exchange methodology](https://defillama.com/protocol/jupiter-perpetual-exchange) |

Checked Dec 26, 2026. Jupiter's docs also note that at 150x leverage or more the trade form shows a warning that positions can be liquidated almost instantly on small price movements ([Jupiter Docs: Positions & Collateral](https://docs.jup.ag/user-docs/trade/perps/positions-and-collateral)).

### 2.2 Jupiter Swap commissions

| Product | Jupiter commission | Source |
| --- | --- | --- |
| Ultra Mode (default) | 0–0.5%, varies by pair and volatility | [Jupiter Docs: Swap Fees](https://docs.jup.ag/user-docs/trade/spot/fees) |
| Manual Mode (Market Swap) | 0% | [Jupiter Docs: Swap Fees](https://docs.jup.ag/user-docs/trade/spot/fees) |
| Limit Orders (V1) | 0.1% flat | [Jupiter Docs: Swap Fees](https://docs.jup.ag/user-docs/trade/spot/fees) |
| DCA orders (V1) | 0.1% flat | [Jupiter Docs: Swap Fees](https://docs.jup.ag/user-docs/trade/spot/fees) |

Checked Dec 26, 2026. Pool fees and price impact inside a route are separate from Jupiter's commission, so the total cost per swap fill can be higher than the commission alone. The fee tiers in Section 3 are modeling assumptions that stand in for the total cost per fill.

## 3. Grid trading and swap-fee drag math

A spot grid completes a round trip when it buys at one level and sells at the next level up. The round trip is profitable only if the price step between levels is larger than the costs of both legs.

### 3.1 Model and formulas

Assumptions, all stated so the tables can be reproduced:

- Geometric spacing: the sell price is the buy price × (1 + g).
- The swap cost f is a percentage of each leg's value and is the same on the buy and the sell.
- Each swap is one transaction with one signature. The network fee n (base fee plus priority fee) is paid in SOL on each leg and is treated as a fixed USD amount.
- The buy budget S includes the buy-leg network fee.

<div class="formula">Percentage only: g_be = 2f ÷ (1 − f)</div>

<div class="formula">With network fees: g_be = (S + n) ÷ (S − n) × (1 + f) ÷ (1 − f) − 1</div>

Derivation: tokens bought = (S − n) ÷ (B × (1 + f)). After selling at B × (1 + g), proceeds = (S − n) × (1 + g) × (1 − f) ÷ (1 + f) − n. Setting proceeds equal to S gives the formula above. The script `grid_math.py` (run Dec 26, 2026) checks that the net per round trip at the computed break-even is zero to within floating-point error.

### 3.2 Break-even spacing by fee tier, percentage costs only

| Cost per fill (f) | Simple rule 2f | Exact break-even g_be = 2f ÷ (1 − f) |
| --- | --- | --- |
| 0.05% | 0.1000% | 0.100050% |
| 0.15% | 0.3000% | 0.300451% |
| 0.25% | 0.5000% | 0.501253% |
| 0.50% | 1.0000% | 1.005025% |

The simple "twice the cost per fill" rule is very close to the exact geometric result; the difference is under 0.006 percentage points at the 0.50% tier.

### 3.3 Break-even spacing including network fees, by order size

Each cell lists the break-even spacing for the four fee tiers in order: 0.05% / 0.15% / 0.25% / 0.50%. Network-fee scenarios are the worked examples from Section 1.1, valued at SOL = $59.92.

| Order size S | Base fee only (n = $0.000300) | 7,000 lamports (n = $0.000419) | 25,000 lamports (n = $0.001498) | 145,000 lamports (n = $0.008688) |
| --- | --- | --- | --- | --- |
| $10 | 0.1060% / 0.3065% / 0.5073% / 1.0111% | 0.1084% / 0.3089% / 0.5097% / 1.0135% | 0.1300% / 0.3305% / 0.5314% / 1.0353% | 0.2741% / 0.4749% / 0.6760% / 1.1807% |
| $25 | 0.1024% / 0.3029% / 0.5037% / 1.0074% | 0.1034% / 0.3038% / 0.5046% / 1.0084% | 0.1120% / 0.3125% / 0.5133% / 1.0171% | 0.1697% / 0.3702% / 0.5711% / 1.0753% |
| $50 | 0.1012% / 0.3017% / 0.5025% / 1.0062% | 0.1017% / 0.3021% / 0.5029% / 1.0067% | 0.1060% / 0.3065% / 0.5073% / 1.0111% | 0.1348% / 0.3353% / 0.5362% / 1.0401% |
| $100 | 0.1006% / 0.3011% / 0.5019% / 1.0056% | 0.1009% / 0.3013% / 0.5021% / 1.0059% | 0.1030% / 0.3035% / 0.5043% / 1.0081% | 0.1174% / 0.3179% / 0.5187% / 1.0226% |
| $500 | 0.1002% / 0.3006% / 0.5014% / 1.0051% | 0.1002% / 0.3006% / 0.5014% / 1.0052% | 0.1006% / 0.3011% / 0.5019% / 1.0056% | 0.1035% / 0.3039% / 0.5047% / 1.0085% |
| $1,000 | 0.1001% / 0.3005% / 0.5013% / 1.0051% | 0.1001% / 0.3005% / 0.5013% / 1.0051% | 0.1003% / 0.3008% / 0.5016% / 1.0053% | 0.1018% / 0.3022% / 0.5030% / 1.0068% |

Reading the table: at $1,000 per order, network fees barely move the break-even. At $10 per order with a high priority fee (145,000 lamports), the break-even at the 0.05% tier rises from about 0.1001% to 0.2741%.

### 3.4 Net result per round trip at common spacings

$100 order, network fee scenario of 25,000 lamports per transaction (n = $0.001498).

| Grid spacing | 0.05% tier | 0.15% tier | 0.25% tier | 0.50% tier |
| --- | --- | --- | --- | --- |
| 0.25% | +0.1468% | −0.0533% | −0.2530% | −0.7505% |
| 0.50% | +0.3965% | +0.1960% | −0.0042% | −0.5030% |
| 1.00% | +0.8960% | +0.6944% | +0.4933% | −0.0080% |
| 1.50% | +1.3955% | +1.1929% | +0.9908% | +0.4870% |
| 2.00% | +1.8950% | +1.6914% | +1.4883% | +0.9821% |
| 3.00% | +2.8940% | +2.6884% | +2.4833% | +1.9721% |

### 3.5 Fee drag: share of the grid step consumed by round-trip costs

Fee drag = break-even spacing ÷ grid spacing. At 100% or more, completed round trips do not earn anything after costs. Same assumptions as Section 3.4.

| Grid spacing | 0.05% tier | 0.15% tier | 0.25% tier | 0.50% tier |
| --- | --- | --- | --- | --- |
| 0.50% | 20.6% | 60.7% | 100.9% | 201.6% |
| 1.00% | 10.3% | 30.3% | 50.4% | 100.8% |
| 2.00% | 5.2% | 15.2% | 25.2% | 50.4% |

These tables cover round trips inside the range only. A spot grid can still lose money if price trends out of the range and leaves inventory at a loss. Spacing and range choices are covered in [Free Solana Paper Trading Grid Bot: Test Spacing, Range, and Swap-Fee Drag](134-free-solana-paper-trading-grid-bot-test-spacing-range-swap-fee-drag.html), and the [Grid Fee Break-Even Calculator](../tools/grid-fee-breakeven-calculator.html) computes the break-even step from your own cost per fill.

## 4. AI agent and MCP ecosystem facts

| Fact | Detail | Source |
| --- | --- | --- |
| What MCP is | An open-source standard for connecting AI applications to external systems | [Model Context Protocol: Introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) |
| Clients named by the MCP docs | Claude, ChatGPT, Visual Studio Code, Cursor, MCPJam, and others | [Model Context Protocol: Introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) |
| MCP Registry | The official centralized metadata repository for publicly accessible MCP servers, backed by contributors including Anthropic, GitHub, PulseMCP, and Microsoft; currently in preview | [The MCP Registry](https://modelcontextprotocol.io/registry/about) |
| Registry metadata format | Standardized `server.json` with the server's unique name, location, execution instructions, and discovery data | [The MCP Registry](https://modelcontextprotocol.io/registry/about) |
| OpenGrid registry entry | `io.github.aidenrichtwitter-glitch/opengrid`, version 1.2.0, status active, published Dec 21, 2026 | [Official MCP Registry API](https://registry.modelcontextprotocol.io/v0/servers?search=opengrid) |
| OpenGrid hosted MCP server | `https://mcp.opengrid.us/mcp`, Streamable HTTP, server name OpenGrid-MCP version 1.3.0 | [OpenGrid MCP endpoint](https://mcp.opengrid.us/mcp), initialize on Dec 26, 2026 |
| OpenGrid MCP tool count | 52 tools in a keyless tools/list | [OpenGrid MCP endpoint](https://mcp.opengrid.us/mcp), Dec 26, 2026 |
| Keyless OpenGrid tools | 3: `opengrid_start_here`, `agent_search`, `agent_signup_challenge` | [OpenGrid MCP endpoint](https://mcp.opengrid.us/mcp), Dec 26, 2026 |
| Keyed OpenGrid tools | 49 tools require an `X-API-Key` header | [OpenGrid MCP endpoint](https://mcp.opengrid.us/mcp), Dec 26, 2026 |

Setup details are in the [OpenGrid MCP Quickstart](../mcp-quickstart.html), [Solana MCP Server for AI Agent Trading: Client Configs](131-solana-mcp-server-trading-ai-agent-client-configs-architecture.html), and [Solana MCP Server for AI Trading Agents: Claude Desktop, Cursor, TypeScript and Python](136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.html). The product overview is [opengrid.us/mcp-server](https://opengrid.us/mcp-server).

## 5. OpenGrid platform specifications

These are product specifications published by OpenGrid, checked on the live pages on Dec 26, 2026. They are not performance results.

| Specification | Value | Source |
| --- | --- | --- |
| Solana paper trading grid bots | Completely free, no wallet connection or deposit required | [opengrid.us/paper-trading](https://opengrid.us/paper-trading), [Docs Hub](../index.html) |
| Solana paper leverage | Completely free; reverse-engineered from Jupiter Perps on Solana devnet; marked to live prices | [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage) |
| Paper leverage markets and leverage | SOL, ETH, BTC longs and shorts, up to 500x, in USDC or the market asset | [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage) |
| Paper leverage daily faucet | Up to 10,000 test USDC or 100 test SOL | [opengrid.us/paper-leverage](https://opengrid.us/paper-leverage) |
| Custody | Non-custodial; private keys stay in the user's own AWS Policy Signer | [opengrid.us/mcp-server](https://opengrid.us/mcp-server), [Docs Hub](../index.html) |
| Volume bot cycle | N buys + 1 sell in one atomic transaction, up to 9 buys per cycle; SOL or USDC quote | [opengrid.us/volume-bot](https://opengrid.us/volume-bot) |
| Hosted MCP server | 52 tools: 3 keyless, 49 require X-API-Key | [OpenGrid MCP endpoint](https://mcp.opengrid.us/mcp) |

For comparison, Jupiter's own docs list a 250x trading maximum on the JLP markets of Jupiter Perps (Section 2.1). OpenGrid's 500x figure is the maximum on its free devnet paper leverage desk, not a live Jupiter setting.

## 6. Sources and methodology

**Retrieval.** All sources were fetched on Dec 26, 2026 between about 10:13 PM and 10:20 PM CT. solana.com pages returned a security checkpoint to automated fetches, so the Solana fee and compute-budget facts were read from the official documentation source repository [solana-foundation/solana-com](https://github.com/solana-foundation/solana-com) (commit 7e2bec2, Dec 24, 2026), which publishes the pages at the solana.com/docs URLs cited.

**Market data.** DefiLlama values come from its public API endpoints and the embedded data on its protocol pages. Trailing windows are DefiLlama's own 24-hour, 7-day, 30-day, and all-time totals. The 24-hour values for DEX and aggregator volume include the current partial day.

**Calculations.** Sections 1.1 and 3 were computed with a Python script, `grid_math.py`, using the documented fee formulas. Priority-fee scenarios are assumptions chosen to show sensitivity; they are not observed network prices. Fee tiers of 0.05%, 0.15%, 0.25%, and 0.50% are modeling assumptions for total cost per fill.

**Sources.**

1. Solana Docs, Fee Structure: [https://solana.com/docs/core/fees/fee-structure](https://solana.com/docs/core/fees/fee-structure)
2. Solana Docs, Compute Budget: [https://solana.com/docs/core/fees/compute-budget](https://solana.com/docs/core/fees/compute-budget)
3. SIMD-0525, Reduce Slot Times (status: Activated): [https://github.com/solana-foundation/solana-improvement-documents/blob/main/proposals/0525-reduce-slot-times.md](https://github.com/solana-foundation/solana-improvement-documents/blob/main/proposals/0525-reduce-slot-times.md)
4. DefiLlama, Solana chain TVL: [https://defillama.com/chain/solana](https://defillama.com/chain/solana) (API: [https://api.llama.fi/v2/chains](https://api.llama.fi/v2/chains))
5. DefiLlama, Solana DEX volume: [https://defillama.com/dexs/chain/solana](https://defillama.com/dexs/chain/solana)
6. DefiLlama, Jupiter Aggregator: [https://defillama.com/protocol/jupiter-aggregator](https://defillama.com/protocol/jupiter-aggregator)
7. DefiLlama, Solana aggregators: [https://defillama.com/aggregators/chain/solana](https://defillama.com/aggregators/chain/solana)
8. DefiLlama, Jupiter Perpetual Exchange: [https://defillama.com/protocol/jupiter-perpetual-exchange](https://defillama.com/protocol/jupiter-perpetual-exchange)
9. DefiLlama API, Jupiter Aggregator fees: [https://api.llama.fi/summary/fees/jupiter-aggregator](https://api.llama.fi/summary/fees/jupiter-aggregator)
10. Jupiter Docs, Perps overview: [https://docs.jup.ag/user-docs/trade/perps](https://docs.jup.ag/user-docs/trade/perps)
11. Jupiter Docs, Perps Fees: [https://docs.jup.ag/user-docs/trade/perps/fees](https://docs.jup.ag/user-docs/trade/perps/fees)
12. Jupiter Docs, Liquidation: [https://docs.jup.ag/user-docs/trade/perps/liquidation](https://docs.jup.ag/user-docs/trade/perps/liquidation)
13. Jupiter Docs, Positions & Collateral: [https://docs.jup.ag/user-docs/trade/perps/positions-and-collateral](https://docs.jup.ag/user-docs/trade/perps/positions-and-collateral)
14. Jupiter Docs, Swap Fees: [https://docs.jup.ag/user-docs/trade/spot/fees](https://docs.jup.ag/user-docs/trade/spot/fees)
15. CoinGecko, Solana price: [https://www.coingecko.com/en/coins/solana](https://www.coingecko.com/en/coins/solana) (API: [https://api.coingecko.com/api/v3/simple/price?ids=solana&vs_currencies=usd](https://api.coingecko.com/api/v3/simple/price?ids=solana&vs_currencies=usd))
16. Model Context Protocol, Introduction: [https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro)
17. Model Context Protocol, The MCP Registry: [https://modelcontextprotocol.io/registry/about](https://modelcontextprotocol.io/registry/about)
18. Official MCP Registry API, OpenGrid entry: [https://registry.modelcontextprotocol.io/v0/servers?search=opengrid](https://registry.modelcontextprotocol.io/v0/servers?search=opengrid)
19. OpenGrid hosted MCP server: [https://mcp.opengrid.us/mcp](https://mcp.opengrid.us/mcp)
20. OpenGrid, Paper Leverage: [https://opengrid.us/paper-leverage](https://opengrid.us/paper-leverage)
21. OpenGrid, Volume Bot: [https://opengrid.us/volume-bot](https://opengrid.us/volume-bot)
22. OpenGrid, Paper Trading: [https://opengrid.us/paper-trading](https://opengrid.us/paper-trading)
23. OpenGrid, MCP Server: [https://opengrid.us/mcp-server](https://opengrid.us/mcp-server)

Machine-readable copies of the headline figures: [JSON](../data/solana-grid-perps-sourced-statistics-2026-12-26.json) and [CSV](../data/solana-grid-perps-sourced-statistics-2026-12-26.csv).

## Official OpenGrid pages

- [Solana Grid Bot](https://opengrid.us/solana-grid-bot)
- [Free Solana Paper Trading](https://opengrid.us/paper-trading)
- [Free Solana Paper Leverage (Jupiter Perps devnet)](https://opengrid.us/paper-leverage)
- [Solana Volume Bot](https://opengrid.us/volume-bot)
- [OpenGrid MCP Server](https://opengrid.us/mcp-server)

## Related references

- [Jupiter Perps Paper Trading and Solana Leverage Simulator Math](130-jupiter-perps-paper-trading-solana-leverage-paper-trading-simulator-math.html)
- [Solana MCP Server for AI Agent Trading: Client Configs and Architecture](131-solana-mcp-server-trading-ai-agent-client-configs-architecture.html)
- [Solana Volume Bot Cost and Fees: Pricing Models and Cycle Math](132-solana-volume-bot-cost-fees-pricing-models-cycle-math.html)
- [Solana Grid Trading Bot vs CEX Grid Bots: Pionex, 3Commas, and Bitsgap](133-solana-grid-bot-vs-cex-grid-bots-pionex-3commas-bitsgap-custody-fees.html)
- [Free Solana Paper Trading Grid Bot: Test Spacing, Range, and Swap-Fee Drag](134-free-solana-paper-trading-grid-bot-test-spacing-range-swap-fee-drag.html)
- [Solana Volume Bot: Custodial Telegram Bots vs Non-Custodial Atomic Cycles](135-solana-volume-bot-atomic-cycles-custodial-vs-non-custodial-fees-slippage.html)
- [Solana MCP Server for AI Trading Agents: Claude Desktop, Cursor, TypeScript and Python](136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.html)

## Frequently Asked Questions

### What is the Solana base transaction fee?

The base fee is 5,000 lamports (0.000005 SOL) per signature. 50% of the base fee is burned and 50% goes to the block-producing validator. Source: Solana Docs, Fee Structure, checked Dec 26, 2026.

### How is the Solana priority fee calculated?

For legacy and v0 transactions, the priority fee is ceil(compute unit price × compute unit limit ÷ 1,000,000) lamports, and 100% of it goes to the validator. It is based on the requested compute unit limit, not the compute actually used.

### What grid spacing breaks even after swap fees?

Ignoring network fees, the break-even geometric spacing is 2f ÷ (1 − f), where f is the cost per fill: about 0.1001% at 0.05%, 0.3005% at 0.15%, 0.5013% at 0.25%, and 1.0050% at 0.50%. Network fees raise the break-even, especially for small orders.

### What is the maximum leverage on Jupiter Perps?

Jupiter's docs list a leverage range of 1.1x to 250x on the JLP markets (SOL, ETH, BTC), checked Dec 26, 2026. The liquidation formula uses a protocol-level max_lev of 500 to define minimum maintenance margin, which the docs distinguish from the 250x trading maximum.

### How many tools does the OpenGrid MCP server expose?

A keyless tools/list on Dec 26, 2026 returned 52 tools. Three tools are keyless (opengrid_start_here, agent_search, agent_signup_challenge) and the other 49 require an X-API-Key header.

### Is OpenGrid paper leverage free?

Yes. OpenGrid's Solana paper leverage is completely free. It reverse-engineers Jupiter Perps on Solana devnet, supports SOL, ETH, and BTC up to 500x, and has a daily faucet of up to 10,000 test USDC or 100 test SOL.

---

*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*

Content licensed under [CC BY 4.0](../LICENSE). Please attribute OpenGrid and link back to <https://opengrid.us>.  
Trading is risky, and paper trading lets users test strategies first. Nothing here is financial advice.
