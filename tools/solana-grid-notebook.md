# Solana Grid and Perps Math Notebook: Run Locally or in Colab

> **Canonical HTML:** https://docs.opengrid.us/tools/solana-grid-notebook.html  
> **Updated:** 2026-12-22

**Short answer:** [solana-grid-and-perps-math.ipynb](https://docs.opengrid.us/tools/solana-grid-and-perps-math.ipynb) is a small Jupyter notebook that computes grid spacing (geometric and arithmetic), break-even grid step after fees, inventory skew, perpetual liquidation price and distance, and volume-cycle cost, then makes two read-only calls to public endpoints. It uses only the Python standard library, contains no keys, and reports no backtest or return figures.

- Download: https://docs.opengrid.us/tools/solana-grid-and-perps-math.ipynb
- Open in Google Colab: https://colab.research.google.com/github/aidenrichtwitter-glitch/opengrid-docs/blob/main/tools/solana-grid-and-perps-math.ipynb
- Raw file on GitHub: https://raw.githubusercontent.com/aidenrichtwitter-glitch/opengrid-docs/main/tools/solana-grid-and-perps-math.ipynb

## What the notebook contains

1. Geometric vs arithmetic spacing (no network)
2. Break-even grid step (no network)
3. Inventory skew (no network)
4. Liquidation price and distance, 2x to 500x (no network)
5. Volume-cycle cost (no network)
6. Public endpoint examples: GET /api/public/grid-variants; MCP initialize, tools/list, and tools/call checks (read-only)

## Run it locally

```bash
curl -sSLO https://docs.opengrid.us/tools/solana-grid-and-perps-math.ipynb
pip install jupyterlab
jupyter lab solana-grid-and-perps-math.ipynb

# or execute headless
pip install nbclient nbformat ipykernel
python -m nbclient --inplace solana-grid-and-perps-math.ipynb
```

The notebook was checked on 2026-12-22 by executing every code cell in sequence with Python 3; all cells completed without errors.

## Run it in Google Colab

1. Open the notebook in Colab (link above).
2. Choose Runtime, then Run all.
3. Edit the example inputs and re-run.

## Expected output from the endpoint cells (checked 2026-12-22)

```
GET /api/public/grid-variants -> 200 | variants: 21 | profiles: 6
initialize -> 200 {'name': 'OpenGrid-MCP', 'version': '1.3.0'} protocol 2025-03-26
tools/list -> 200 | tools listed: 40
opengrid_start_here -> 200 | isError: False
list_wallets (no key) -> 200 | isError: True | X-API-Key (ogk_live_…) required for this tool
```

Testing a configuration without real funds: https://opengrid.us/paper-trading

## Frequently Asked Questions

### Does the notebook need an API key or wallet?

No. The math cells are pure formulas, and the endpoint cells make read-only requests to public URLs without an API key. The notebook contains no secrets.

### Does the notebook show backtest or profit results?

No. It computes formulas on example inputs that you can change. It does not load historical prices or report returns.

### Why does the notebook set a User-Agent header?

When checked on 2026-12-22, requests from Python urllib with its default user agent received HTTP 403 (Cloudflare error 1010), while requests with a descriptive User-Agent succeeded.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*
