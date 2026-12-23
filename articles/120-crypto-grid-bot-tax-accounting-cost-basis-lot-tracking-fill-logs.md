# Crypto Grid Bot Tax and Accounting Basics: Cost Basis, Lot Tracking, and Fill Logs

> **Canonical HTML:** https://docs.opengrid.us/articles/120-crypto-grid-bot-tax-accounting-cost-basis-lot-tracking-fill-logs.html  
> **Updated:** 2026-12-22

**Short answer:** A grid bot can produce hundreds or thousands of small buys and sells. For accounting, each buy generally creates a lot with a cost basis, and each sell disposes of units from one or more lots. Which lots a sell uses depends on the lot identification method, such as FIFO (first in, first out) or HIFO (highest in, first out), and on the rules that apply in the user's jurisdiction. Fees change the basis and the proceeds. Clean records need a fill log with one row per fill, consistent timestamps, amounts in both tokens, fees, and transaction identifiers. This page is a neutral educational primer, **not tax advice**. Rules differ by country and change over time; confirm them with a qualified tax professional. All numbers below are illustrative.

## 1. Why grids create accounting work

A manual trader might make a few trades a month. A grid bot trades whenever price crosses a level. In a volatile week, a narrow grid can complete dozens of round trips, and each one is a disposal of previously acquired units.

| Grid behaviour | Accounting consequence |
|---|---|
| Many small buys | Many lots, each with its own basis and acquisition time |
| Many small sells | Many disposals, each matched to lots |
| Fees paid in SOL or deducted from output | Basis and proceeds adjustments, and possible disposals of the fee token |
| Inventory left at the end | Open lots that remain held |
| Swaps between two crypto assets | Often treated as disposing of one asset and acquiring another |

## 2. Cost basis and proceeds

- **Cost basis** of a lot is generally what was paid to acquire it, often including acquisition fees.
- **Proceeds** from a disposal are generally what was received, often reduced by disposal fees.
- **Gain or loss** on a disposal is proceeds minus the basis of the units disposed.

For a swap of SOL into USDC, the USDC received (valued in the reporting currency) is the proceeds of the SOL disposed. For a swap of USDC into SOL, the SOL acquired gets a basis equal to the value given up.

## 3. Lot identification methods

| Method | Which lots a sell uses | Notes |
|---|---|---|
| FIFO | Oldest lots first | Simple and widely used as a default |
| LIFO | Newest lots first | May or may not be permitted; depends on rules |
| HIFO | Highest-basis lots first | Requires specific identification support |
| Specific identification | Lots chosen and documented per disposal | Requires records that identify the lots |
| Average cost | Pooled average | Used in some jurisdictions, not others |

The method affects which gains are realized and when, not the total gain over the life of all lots once everything is sold. For a grid that keeps inventory, the choice can change results in a given period.

### Worked example

Illustrative fills for a SOL/USDC grid, ignoring fees:

| # | Side | SOL amount | Price (USDC) | USDC amount |
|---|---|---|---|---|
| 1 | Buy | 1.0 | 140 | 140 |
| 2 | Buy | 1.0 | 136 | 136 |
| 3 | Sell | 1.0 | 144 | 144 |

- **FIFO:** the sell uses lot 1 (basis 140). Gain = 144 − 140 = 4 USDC.
- **HIFO:** the sell uses lot 2 (basis 136), the higher basis. Gain = 144 − 136 = 8 USDC.

The remaining inventory differs too: FIFO leaves lot 2 (basis 136), HIFO leaves lot 1 (basis 140).

## 4. Fees

Fees matter more for grids because there are many fills.

- **Fee deducted from output:** reduces the amount received, which can reduce proceeds or the quantity acquired.
- **Fee paid in SOL:** if SOL is used to pay network fees, spending SOL can itself be a disposal of SOL in some jurisdictions.
- **Priority fees:** small per transaction but numerous.

### Fees in the example

If each fill pays 0.30 USDC equivalent in fees, the FIFO gain above becomes 144 − 0.30 − (140 + 0.30) = 3.40 USDC, if fees are added to basis and subtracted from proceeds. Exact treatment depends on the rules.

## 5. What an exportable fill log should contain

A fill log is the raw material for lot tracking. One row per fill, with:

| Field | Why it is needed |
|---|---|
| Timestamp with time zone | Ordering lots and disposals; converting to the reporting time zone |
| Transaction signature or ID | Verification on-chain and deduplication |
| Pair and side | Identifies which asset was disposed and which acquired |
| Input token and amount | What was given up |
| Output token and amount | What was received |
| Price | Cross-check |
| Fee token and amount | Basis and proceeds adjustments |
| Value in reporting currency | Required for reporting in most jurisdictions |
| Strategy or bot ID | Separating bots and paper from live |
| Paper or live flag | Paper fills are simulated and are not real disposals |

CSV is convenient for spreadsheets and tax software imports; JSON keeps types and nested fields intact. Keep the raw export unchanged and do transformations on copies.

## 6. Reconciliation

1. Export the fill log for the period.
2. Compare the number of fills and token totals with on-chain transaction history for the wallet.
3. Check for missing rows around failed transactions, manual transfers, and deposits or withdrawals.
4. Separate paper fills from live fills.
5. Apply one lot method consistently, as the rules require.
6. Keep the export, the reconciliation notes, and the lot report.

## 7. Where OpenGrid fits

OpenGrid keeps private keys in the user's own AWS Policy Signer and routes live Solana grids through Jupiter, so live fills are on-chain transactions from the user's wallet and can be checked against on-chain history. For simulated grids, the Agent API provides paper grid fill history with one row per simulated fill (`GET /api/agent/paper/grids/:id/fills`, described in the [paper grid replay guide](97-ai-agent-paper-grid-replay-api-solana.html)), and `get_strategy` returns a strategy together with its orders. Those records can be saved as JSON and converted to CSV for lot tracking. Paper fills are simulated and are not taxable disposals; they are useful for rehearsing the record-keeping process.

## Related references

- [How a Solana grid bot works](02-how-a-solana-grid-bot-works.html)
- [Solana grid bot fees, slippage, and priority fee math](106-solana-grid-bot-fees-slippage-priority-fee-math.html)
- [AI agent paper grid replay and self-signup API](97-ai-agent-paper-grid-replay-api-solana.html)
- [Grid fee break-even calculator](../tools/grid-fee-breakeven-calculator.html)

## Frequently Asked Questions

### Is this tax advice?

No. This is a neutral educational primer on record-keeping for grid bot fills. Tax rules differ by jurisdiction and change, so confirm them with a qualified tax professional.

### What is cost basis for a grid bot?

Cost basis is generally what was paid to acquire a unit, often including acquisition fees. Each buy creates a lot, and each sell disposes of units from one or more lots.

### What is the difference between FIFO and HIFO?

FIFO matches a sale to the oldest lots first. HIFO matches it to the highest-basis lots first. The choice can change gains realized in a given period and the basis of remaining inventory.

### What should a grid bot fill log include?

One row per fill with timestamp and time zone, transaction ID, pair, side, input and output tokens and amounts, fees, reporting-currency value, strategy ID, and a paper or live flag.

### Do paper trading fills count as taxable trades?

Paper fills are simulated and do not move real assets, so they are not real disposals. They can still be used to practise exporting and reconciling fill records.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Nothing here is tax, legal, or financial advice.*
