# Solana MCP Server for AI Agent Trading: Client Configs, Tool Surface, and Architecture

> **Canonical HTML:** https://docs.opengrid.us/articles/131-solana-mcp-server-trading-ai-agent-client-configs-architecture.html  
> **Updated:** 2026-12-26

Updated 2026-12-26 · OpenGrid Documentation · [Markdown version](131-solana-mcp-server-trading-ai-agent-client-configs-architecture.md)

**Short answer:** A Solana MCP server for trading gives an AI agent such as Claude, Cursor, or a custom Python or TypeScript program a set of typed tools, for example price snapshots, quotes, paper orders, and strategy controls, over the Model Context Protocol instead of free-form API calls. Connecting one takes three decisions: how the client reaches the server (direct Streamable HTTP, or a stdio bridge such as `npx -y opengrid-mcp`), which tools need an API key, and where transaction signing happens. This guide gives runnable configs for Claude Desktop, Cursor, VS Code, Windsurf, Cline, the Python `opengrid-sdk`, and the JavaScript client, plus an architecture diagram, a tool map, and a paper-first testing workflow. Endpoint details were checked live on 2026-12-26.

## 1. What an MCP server adds for a Solana trading agent

MCP is a JSON-RPC protocol. A client sends `initialize`, then `tools/list` to discover tools and their input schemas, then `tools/call` with a tool name and arguments. For trading agents this matters because the model sees named tools with typed parameters rather than guessing request formats, and the server decides what each tool is allowed to do.

| Layer | Question it answers | Typical options |
|---|---|---|
| Agent host | Where does the model run? | Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Cline, custom scripts |
| Transport | How does the host reach the server? | Streamable HTTP to a remote URL, or stdio to a local bridge process |
| Tool surface | What can the agent read or change? | Market data, quotes, wallets, strategies, paper trading, alerts |
| Authentication | Which calls need a key? | Keyless discovery tools; keyed tools with an API key header |
| Signing and custody | Who can authorize a transaction? | Local key in the client, hosted wallet, or a user-controlled policy signer |
| Testing mode | Can the agent practise without funds? | Paper trading, paper grids, paper perpetuals, dry runs |

## 2. Architecture: from agent host to Solana execution

```
+----------------------+     +---------------------------+
| Agent host           |     | Custom code               |
| Claude Desktop       |     | Python: opengrid-sdk      |
| Cursor / VS Code     |     | Node.js: opengrid-mcp     |
+----------+-----------+     +-------------+-------------+
           |                               |
   stdio   |   Streamable HTTP             | HTTPS JSON-RPC
           v                               |
+----------------------+                   |
| stdio bridge         |                   |
| npx -y opengrid-mcp  |                   |
| (or npx mcp-remote)  |                   |
+----------+-----------+                   |
           |  Streamable HTTP              |
           +---------------+---------------+
                           v
           +-----------------------------------+
           | https://mcp.opengrid.us/mcp       |
           | OpenGrid-MCP 1.3.0, 52 tools      |
           | 3 keyless + 49 need X-API-Key     |
           +----------------+------------------+
                            |
        +-------------------+--------------------+
        v                   v                    v
  Read-only data      Paper trading         Live actions
  tokens, quotes,     spot paper orders,    grids, swaps
  capabilities        paper grids,          (scoped key)
                      paper perpetuals
                                                 |
                                                 v
                                  User's own AWS Policy Signer
                                  checks policy, then signs
                                                 |
                                                 v
                                       Solana via Jupiter
```

The key design point is the bottom right: in a non-custodial setup the agent can request an action, but the signing key stays in infrastructure the user controls, and a policy decides which transactions may be signed.

## 3. Check the server before configuring a client

A keyless check confirms the endpoint, protocol version, and tool count. With Node.js 18 or newer:

```
npx -y opengrid-mcp --check
```

Output recorded on 2026-12-26 (abridged):

```
{
  "ok": true,
  "endpoint": "https://mcp.opengrid.us/mcp",
  "serverInfo": { "name": "OpenGrid-MCP", "version": "1.3.0" },
  "protocolVersion": "2025-03-26",
  "toolCount": 52
}
```

The same handshake with curl:

```
curl -sS -X POST https://mcp.opengrid.us/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"probe","version":"1.0"}}}'

curl -sS -X POST https://mcp.opengrid.us/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

## 4. Runnable client configs

| Client | Config file | Connection | Top-level key |
|---|---|---|---|
| Claude Desktop | `claude_desktop_config.json` | stdio bridge (`npx -y opengrid-mcp` or `mcp-remote`) | `mcpServers` with `command` |
| Cursor | `.cursor/mcp.json` | Direct Streamable HTTP | `mcpServers` with `url` |
| VS Code | `.vscode/mcp.json` | Direct HTTP | `servers` with `type: "http"` |
| Windsurf | `~/.codeium/windsurf/mcp_config.json` | Remote URL | `mcpServers` with `serverUrl` |
| Cline | `cline_mcp_settings.json` | Streamable HTTP | `mcpServers` with `type: "streamableHttp"` |
| Python script | none | `pip install opengrid-sdk` | n/a |
| Node.js script | none | `npm install opengrid-mcp` or the MCP SDK | n/a |

### 4.1 Claude Desktop

```
{
  "mcpServers": {
    "opengrid": {
      "command": "npx",
      "args": ["-y", "opengrid-mcp"]
    }
  }
}
```

With an optional Agent API key, passed to the bridge as an environment variable:

```
{
  "mcpServers": {
    "opengrid": {
      "command": "npx",
      "args": ["-y", "opengrid-mcp"],
      "env": { "OPENGRID_API_KEY": "ogk_live_your_key_here" }
    }
  }
}
```

Restart Claude Desktop after saving. If `npx` is not on the app's PATH, use the full path to `npx`.

### 4.2 Cursor

```
{
  "mcpServers": {
    "opengrid": {
      "url": "https://mcp.opengrid.us/mcp"
    }
  }
}
```

To send a key for keyed tools, add a headers object if your Cursor version supports headers on remote servers:

```
{
  "mcpServers": {
    "opengrid": {
      "url": "https://mcp.opengrid.us/mcp",
      "headers": { "X-API-Key": "ogk_live_your_key_here" }
    }
  }
}
```

### 4.3 VS Code, Windsurf, and Cline

```
// .vscode/mcp.json
{
  "servers": {
    "opengrid": {
      "type": "http",
      "url": "https://mcp.opengrid.us/mcp"
    }
  }
}
```

```
// ~/.codeium/windsurf/mcp_config.json
{
  "mcpServers": {
    "opengrid": {
      "serverUrl": "https://mcp.opengrid.us/mcp"
    }
  }
}
```

```
// cline_mcp_settings.json
{
  "mcpServers": {
    "opengrid": {
      "type": "streamableHttp",
      "url": "https://mcp.opengrid.us/mcp",
      "disabled": false
    }
  }
}
```

The [MCP config builder](../tools/mcp-config-builder.html) and the [MCP quickstart](../mcp-quickstart.html) generate these blocks interactively.

### 4.4 Python with opengrid-sdk (PyPI 0.1.1)

`opengrid-sdk` is a zero-dependency Python client for Python 3.9+.

```
pip install opengrid-sdk
```

```
from opengrid_sdk import OpenGridClient

client = OpenGridClient()                      # keyless discovery
init = client.mcp_initialize()
print(init["result"]["serverInfo"])            # {'name': 'OpenGrid-MCP', 'version': '1.3.0'}

tools = client.mcp_list_tools()["result"]["tools"]
print(len(tools), "MCP tools")                 # 52 MCP tools

res = client.mcp_call_tool("opengrid_start_here", {})
print(res["result"].get("isError", False))
```

For keyed tools, pass an Agent API key; the client sends it in the `X-API-Key` header:

```
import os
from opengrid_sdk import OpenGridClient

client = OpenGridClient(api_key=os.environ["OPENGRID_API_KEY"])
client.mcp_initialize()
res = client.mcp_call_tool("opengrid_capabilities", {})
print(res["result"].get("isError", False))
```

Tool-level errors come back with HTTP 200 and `isError: true`, so check that field rather than only the HTTP status.

### 4.5 JavaScript with opengrid-mcp (npm 1.0.1)

```
npm install opengrid-mcp
```

```
import { OpenGridMcpClient } from "opengrid-mcp";

const client = new OpenGridMcpClient({
  apiKey: process.env.OPENGRID_API_KEY,   // optional: omit for keyless discovery
});

const init = await client.initialize();
const { result } = await client.listTools();
console.log(init.result.serverInfo, result.tools.length);
```

## 5. Tool surface map (52 tools, checked 2026-12-26)

A keyless `tools/list` returns all 52 tool names. Three tools work without a key: `opengrid_start_here`, `agent_search`, and `agent_signup_challenge`. The other 49 require an `X-API-Key` header.

| Group | Example tools | Use for an agent |
|---|---|---|
| Orientation | `opengrid_start_here`, `opengrid_capabilities`, `agent_search` | Learn what the server supports before acting |
| Agent signup | `agent_signup_challenge`, `agent_signup_status` | Proof-of-work challenge for agent onboarding |
| Market data | `token_snapshot`, `tokens_batch`, `jupiter_quote` | Prices, token data, and swap quotes |
| Wallets and signer | `list_wallets`, `signer_status`, `signer_policy`, `signer_limits` | Inspect wallets and the policy signer state |
| Grid strategies | `list_strategies`, `create_grid`, `start_strategy`, `pause_strategy`, `stop_strategy`, `dry_run_strategy` | Create and manage grid strategies, with dry runs |
| Spot paper trading | `paper_order`, `list_paper_positions`, `paper_portfolio`, `close_paper_position`, `list_paper_grids`, `paper_grid_replay` | Test strategies with simulated balances |
| Paper perpetuals | `paper_perp_claim`, `paper_perp_open`, `paper_perp_positions`, `paper_perp_close` | Practise leveraged paper positions |
| Execution | `execute_swap`, `evm_swap`, `secure_send` | Live actions that depend on signer policy |
| Volume bot and alerts | `volume_bot_control`, `alerts_recent`, `alert_strategy_config` | Volume bot controls and alert configuration |

## 6. Keyless vs keyed calls

| Request | Key needed? | Result |
|---|---|---|
| `initialize` | No | Server info: OpenGrid-MCP 1.3.0, protocol 2025-03-26 |
| `tools/list` | No | All 52 tools listed |
| `tools/call` on `opengrid_start_here`, `agent_search`, `agent_signup_challenge` | No | Normal result |
| `tools/call` on any of the other 49 tools | Yes, `X-API-Key` | Without a key: `isError: true` and a message that an X-API-Key is required |

Never put a wallet private key or seed phrase in an MCP config, environment variable, or tool argument. An Agent API key authorizes API calls; it is not a signing key.

## 7. A paper-first workflow for a Solana trading agent

1. Connect keyless and call `opengrid_start_here` to read the server's own orientation.
2. List tools and confirm the paper trading tools are present.
3. Add a scoped Agent API key only when the agent needs keyed tools.
4. Read market data with `token_snapshot` or `jupiter_quote`.
5. Place spot paper orders with `paper_order` and review `paper_portfolio`.
6. Replay paper grids with `paper_grid_replay` to compare settings.
7. For leverage practice, claim test funds with `paper_perp_claim` and open paper perpetuals with `paper_perp_open`.
8. Use `dry_run_strategy` before starting a live grid strategy.
9. Only then consider live actions, with signer policy and limits reviewed first.

OpenGrid's Solana paper trading grid bots are completely free ([opengrid.us/paper-trading](https://opengrid.us/paper-trading)), and free Solana Paper Leverage, reverse-engineered from Jupiter Perps on Solana devnet, covers SOL, ETH, and BTC up to 500x with a daily faucet of up to 10,000 test USDC or 100 test SOL ([opengrid.us/paper-leverage](https://opengrid.us/paper-leverage)).

## 8. Custody: where signing happens

MCP only carries requests. Whether an agent can move funds depends on where the signing key lives and what checks run before signing. OpenGrid is non-custodial: private keys stay in the user's own AWS Policy Signer, which checks transactions against policy before signing, and live automated Solana grid trading executes on Jupiter ([opengrid.us/solana-grid-bot](https://opengrid.us/solana-grid-bot)). The hosted MCP server itself is documented at [opengrid.us/mcp-server](https://opengrid.us/mcp-server). OpenGrid also offers a non-custodial atomic Solana volume bot that runs cycles of N buys plus 1 sell in one atomic transaction, up to 9 buys per cycle, in SOL or USDC ([opengrid.us/volume-bot](https://opengrid.us/volume-bot)).

## 9. Common setup failures

| Symptom | Likely cause | Fix |
|---|---|---|
| Server not listed in Claude Desktop | JSON syntax error or app not restarted | Validate the JSON and restart the app |
| `npx` not found | Desktop apps may not inherit the shell PATH | Use the absolute path to `npx` |
| Tools listed but calls fail | Keyed tool called without `X-API-Key` | Add the key in the client's headers or bridge environment |
| HTTP 200 but the call failed | Tool error returned as `isError: true` | Inspect `isError` and the content text |
| Wrong top-level key | VS Code uses `servers`; Windsurf uses `serverUrl` | Match the client's expected format from section 4 |

More fixes are in the [MCP and AWS Policy Signer troubleshooting guide](104-mcp-and-aws-signer-troubleshooting-guide.html).

## Related references

- [Claude and Cursor crypto trading MCP server setup](99-claude-cursor-crypto-trading-mcp-server-setup.html)
- [Connect Codex, Claude, and Cursor to Solana DeFi through MCP](110-connect-codex-claude-cursor-to-solana-defi-mcp.html)
- [Crypto trading MCP servers for AI agents](60-top-crypto-trading-mcp-servers-2026-ai-agents.html)
- [Autonomous Solana trading workflow with MCP agent loops](121-autonomous-solana-trading-workflow-mcp-scheduled-agent-loops.html)
- [Grid variants and MCP tool surface](105-jupiter-grid-variants-and-mcp-tool-surface-teardown.html)
- [Jupiter perps paper trading and Solana leverage simulator math](130-jupiter-perps-paper-trading-solana-leverage-paper-trading-simulator-math.html)

## Frequently Asked Questions

### What is a Solana MCP server for trading?

It is a Model Context Protocol server that exposes Solana trading-related tools, such as market data, quotes, paper orders, and strategy controls, to AI agents through typed JSON-RPC calls.

### What is the OpenGrid MCP server URL?

The public hosted endpoint is https://mcp.opengrid.us/mcp over Streamable HTTP. On 2026-12-26 it reported server OpenGrid-MCP 1.3.0 and listed 52 tools.

### How do I connect Claude Desktop to a remote Solana MCP server?

Claude Desktop starts local processes, so use a stdio bridge. Add an mcpServers entry with command "npx" and args ["-y", "opengrid-mcp"], then restart Claude Desktop.

### Can Cursor connect directly without a bridge?

Yes. Cursor supports remote servers, so a .cursor/mcp.json entry with the url https://mcp.opengrid.us/mcp is enough for keyless discovery.

### Do I need an API key to list the tools?

No. initialize and tools/list work without a key, and three tools are keyless. The other 49 tools require an X-API-Key header.

### Is there a Python SDK for the OpenGrid MCP server?

Yes. opengrid-sdk on PyPI (0.1.1) is a zero-dependency Python client that can initialize, list tools, and call tools on the MCP server.

### Does connecting an AI agent over MCP give it my private keys?

No. OpenGrid is non-custodial, and private keys stay in the user's own AWS Policy Signer. Never put a private key or seed phrase in an MCP configuration.

### Can an AI agent test Solana trading strategies without real funds?

Yes. The MCP tool surface includes spot paper trading, paper grid replay, and paper perpetual tools, and OpenGrid's Solana paper trading grid bots are free.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*

## Related guides

- [Solana MCP server for AI trading agents: Claude Desktop, Cursor, TypeScript and Python setup with scoped keys](136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.html)
- [Solana volume bot: custodial Telegram bots vs non-custodial atomic cycles, fees, Jito tips, and slippage](135-solana-volume-bot-atomic-cycles-custodial-vs-non-custodial-fees-slippage.html)
