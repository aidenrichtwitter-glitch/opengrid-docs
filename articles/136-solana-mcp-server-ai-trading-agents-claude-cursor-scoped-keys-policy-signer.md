# Solana MCP Server for AI Trading Agents: Claude Desktop, Cursor, TypeScript and Python Setup with Scoped Keys

> **Canonical HTML:** https://docs.opengrid.us/articles/136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.html  
> **Updated:** 2026-12-26

[← OpenGrid Docs Hub](../index.html) · [MCP Config Builder](../tools/mcp-config-builder.html) · [MCP Quickstart](../mcp-quickstart.html) · [opengrid.us/mcp-server](https://opengrid.us/mcp-server)

Updated 2026-12-26 · OpenGrid Documentation · [Markdown version](136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.md)

**Short answer:** A Solana trading MCP server gives an AI agent typed tools, such as token snapshots, Jupiter quotes, paper orders, paper grids, and strategy controls, over the Model Context Protocol. To connect Claude Desktop, Cursor, or a custom TypeScript or Python agent safely, separate three layers: discovery, which can be keyless; execution, which needs a scoped API key; and signing, which should stay in a wallet signer the user controls, such as a user-owned AWS Policy Signer. Start keyless, add a paper-only key, test with free paper trading, and grant live scopes only after reviewing signer policy and limits. This guide gives copy-pasteable `mcpServers` configs, a tool-calling guardrail checklist, a paper-first workflow, and an in-browser MCP config generator.

## 1. What "Solana MCP server" means for a trading agent

Several different kinds of servers appear under the name "Solana MCP server":

| Kind of server | What the tools do | Typical authentication | Can it move funds? |
| --- | --- | --- | --- |
| Documentation MCP | Searches current Solana developer docs for coding agents | Usually none | No |
| RPC / data MCP | Reads balances, accounts, transactions, prices, or risk data | None, API key, or pay-per-call | No, unless it also builds and signs transactions |
| Trading MCP | Quotes, paper orders, strategy controls, and sometimes live swaps | Keyless discovery plus scoped keys for account tools | Only if execution tools are enabled and a signer approves |

The official Solana MCP server is aimed at coding agents that need current documentation. A trading MCP server is different: it exposes account and strategy tools, so authentication, scopes, and signing location decide what an agent can actually do.

MCP itself is JSON-RPC. A client sends `initialize`, then `tools/list` to discover tools and input schemas, then `tools/call` with a tool name and arguments. The server decides which calls need a key.

## 2. Three layers: discovery, execution, and signing

```
Claude Desktop / Cursor / TS or Python agent
        |  JSON-RPC over Streamable HTTP (or a stdio bridge)
        v
Solana trading MCP server  ---- keyless: discovery and orientation tools
        |                  ---- keyed:  account, paper, strategy, execution tools
        v
Scoped API key checks (scopes, revocation)
        |
        v
User-owned AWS Policy Signer ---- policy, limits, allowlists ---- signed transaction ---- Solana (Jupiter routes)
```

| Layer | Question it answers | Good default |
| --- | --- | --- |
| Discovery | What tools exist and what do they accept? | Keyless |
| Execution request | May this agent ask for this account or trading action? | Scoped, revocable API key, paper scopes first |
| Signing | May this transaction be signed with the wallet key? | User-owned signer with policy and limits |

Keeping signing separate from the API key means a leaked agent key does not by itself reveal a private key. It can still authorize whatever the key's scopes and the signer policy allow, so scopes and limits both matter.

## 3. Read-only keyless discovery vs key-scoped execution

The hosted OpenGrid MCP server is at `https://mcp.opengrid.us/mcp` over Streamable HTTP. A keyless `tools/list` on 2026-12-26 returned 52 tools. Three tools execute without a key: `opengrid_start_here`, `agent_search`, and `agent_signup_challenge`. The other 49 require an `X-API-Key` header.

| Request | Key needed? | Result |
| --- | --- | --- |
| `initialize` | No | Server info, including name and version |
| `tools/list` | No | All 52 tool names and schemas |
| `tools/call` on `opengrid_start_here`, `agent_search`, `agent_signup_challenge` | No | Normal result |
| `tools/call` on any of the other 49 tools | Yes, `X-API-Key` | Without a key: `isError: true` and a message that an X-API-Key is required |

| Tool group | Example tools | Keyless or keyed | Suggested agent use |
| --- | --- | --- | --- |
| Orientation | `opengrid_start_here`, `agent_search` | Keyless | Learn what the server supports before acting |
| Agent signup | `agent_signup_challenge`, `agent_signup_status` | Challenge is keyless | Proof-of-work onboarding for agents |
| Market data | `token_snapshot`, `tokens_batch`, `jupiter_quote` | Keyed | Prices, token data, and swap quotes |
| Wallets and signer | `list_wallets`, `signer_status`, `signer_policy`, `signer_limits` | Keyed | Inspect wallets and signer policy before any live action |
| Spot paper trading | `paper_order`, `paper_portfolio`, `list_paper_positions`, `close_paper_position` | Keyed | Test decisions with simulated balances |
| Paper grids | `list_paper_grids`, `paper_grid_replay` | Keyed | Compare grid settings on replayed data |
| Paper perpetuals | `paper_perp_claim`, `paper_perp_open`, `paper_perp_positions`, `paper_perp_close` | Keyed | Practise leveraged paper positions |
| Grid strategies | `dry_run_strategy`, `create_grid`, `start_strategy`, `pause_strategy`, `stop_strategy` | Keyed | Dry-run before starting a live grid |
| Execution | `execute_swap`, `evm_swap`, `secure_send` | Keyed, and subject to signer policy | Live actions, only after review |
| Volume bot and alerts | `volume_bot_control`, `alerts_recent` | Keyed | Session controls and alert reads |

Keyless does not mean "all reads". Listing tools is keyless, but market data tools such as `jupiter_quote` are among the keyed tools. Plan for a key as soon as the agent needs data beyond orientation.

### 3.1 Keyless check with curl

```
curl -sS -X POST https://mcp.opengrid.us/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

## 4. Client configs

| Client | Config file | Connection | Top-level key |
| --- | --- | --- | --- |
| Claude Desktop | `claude_desktop_config.json` | stdio bridge (`npx -y opengrid-mcp` or `mcp-remote`) | `mcpServers` with `command` |
| Cursor | `.cursor/mcp.json` or `~/.cursor/mcp.json` | Direct Streamable HTTP | `mcpServers` with `url` |
| VS Code | `.vscode/mcp.json` | Direct HTTP | `servers` with `type: "http"` |
| Windsurf | `~/.codeium/windsurf/mcp_config.json` | Remote URL | `mcpServers` with `serverUrl` |
| Cline | `cline_mcp_settings.json` | Streamable HTTP | `mcpServers` with `type: "streamableHttp"` |

### 4.1 Claude Desktop

Claude Desktop starts local processes, so a remote server is reached through a stdio bridge. Keyless discovery:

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

With a scoped Agent API key passed to the bridge as an environment variable:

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

With a key, if your Cursor version supports headers on remote servers:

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

### 4.4 Custom Python agent with opengrid-sdk

`opengrid-sdk` on PyPI is a zero-dependency Python client.

```
pip install opengrid-sdk
```

```
import os
from opengrid_sdk import OpenGridClient

# 1. Keyless discovery
discovery = OpenGridClient()
discovery.mcp_initialize()
tools = discovery.mcp_list_tools()["result"]["tools"]
print(len(tools), "MCP tools")

# 2. Keyed calls with a scoped key from the environment
client = OpenGridClient(api_key=os.environ["OPENGRID_API_KEY"])
client.mcp_initialize()
res = client.mcp_call_tool("paper_portfolio", {})
print("error:", res["result"].get("isError", False))
```

### 4.5 Custom TypeScript agent with opengrid-mcp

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

const portfolio = await client.callTool("paper_portfolio", {});
console.log(portfolio.result?.isError ?? false);
```

Tool-level errors come back with HTTP 200 and `isError: true`, so check that field rather than only the HTTP status. Check the package README for the exact method names of the installed version.

## 5. Interactive MCP config generator

The generator on the HTML page builds an `mcpServers` block for Claude Desktop, Cursor, VS Code, Windsurf, or Cline, either keyless or with an `X-API-Key` placeholder. It runs in the browser and does not send anything anywhere. Use a placeholder in shared configs and keep real keys in local files or environment variables.

| Input | Options |
| --- | --- |
| Client | Claude Desktop, Cursor, VS Code, Windsurf, Cline |
| Access | Keyless discovery, or scoped key |

The standalone [MCP config builder](../tools/mcp-config-builder.html) and [MCP quickstart](../mcp-quickstart.html) generate similar blocks.

## 6. Scoped API keys

Write scopes named in the OpenGrid docs include `write:paper` for simulated paper orders and grids, `write:grids`, and `write:swap`. An agent can only use what its key was granted.

| Stage | Key scopes | What the agent can do |
| --- | --- | --- |
| Discovery | None | Initialize, list tools, call the three keyless tools |
| Paper testing | Read scopes plus `write:paper` | Paper orders, paper grids, paper grid replay, paper leverage endpoints |
| Grid management | `write:grids` | Create and manage grid strategies |
| Live swaps | `write:swap` | Live swap actions and volume bot session control, subject to signer policy |

Even with an API key, an agent cannot change AWS Policy Signer settings or decrypt or export private keys. Keys are revocable. Confirm granted scopes with the handshake described in [paper trading for AI agents with the write:paper scope](15-paper-trading-for-ai-agents-with-write-paper-scope.html).

## 7. Tool-calling guardrails

| Guardrail | Why | How |
| --- | --- | --- |
| Allowlist tools per agent | A research agent does not need execution tools | Filter the tool list the model sees to the tools the task needs |
| Paper scopes by default | Mistakes cost nothing on paper | Issue `write:paper` keys for development and evaluation |
| Dry-run before live | Catches bad parameters | Call `dry_run_strategy` before `start_strategy` |
| Read signer policy and limits first | Live actions depend on policy | Call `signer_policy` and `signer_limits` before considering live tools |
| Require human confirmation for live actions | Prevents unintended swaps or sends | Gate `execute_swap`, `secure_send`, and strategy starts behind approval |
| Check `isError` | Tool errors can arrive with HTTP 200 | Inspect `isError` and the content text on every call |
| Cap loops | A looping agent can repeat actions | Set maximum steps and stop conditions in the agent loop |
| Keep secrets out of prompts | Prompts and logs can leak | Never put private keys or seed phrases in configs, environment variables read by the model, or tool arguments |
| Log tool calls | Needed to review agent behaviour | Record tool name, arguments, result status, and time |
| Revoke unused keys | Limits exposure | Revoke keys when a test or integration ends |

## 8. Paper-first testing workflow

1. Connect keyless and call `opengrid_start_here` to read the server's orientation.
2. Call `tools/list` and confirm the paper trading tools are present.
3. Add a scoped key with `write:paper` and no live scopes.
4. Read market data with `token_snapshot` or `jupiter_quote`.
5. Place spot paper orders with `paper_order` and review `paper_portfolio`.
6. Replay paper grids with `paper_grid_replay` and compare settings.
7. For leverage practice, claim test funds with `paper_perp_claim`, then use `paper_perp_open`, `paper_perp_positions`, and `paper_perp_close`.
8. Use `dry_run_strategy` before starting any live grid strategy.
9. Review signer policy and limits, and only then consider live scopes, with human confirmation.

OpenGrid's Solana paper trading grid bots are completely free ([opengrid.us/paper-trading](https://opengrid.us/paper-trading)). Free Solana paper leverage, reverse-engineered from Jupiter Perps on Solana devnet, covers SOL, ETH, and BTC up to 500x, with a daily faucet of up to 10,000 test USDC or 100 test SOL ([opengrid.us/paper-leverage](https://opengrid.us/paper-leverage)).

## 9. Where signing happens: the user-owned AWS Policy Signer

MCP carries requests; it does not decide whether a transaction is signed. In OpenGrid's model, private keys stay in the user's own AWS Policy Signer, which checks transactions against the user's policy before signing, and OpenGrid never holds private keys. Live automated Solana trading executes on Jupiter. This keeps the signing key out of the MCP client, the agent host, and the hosted server. Details are in [Solana trading agent with Jupiter and a policy signer](30-solana-trading-agent-jupiter-policy-signer.html) and the [MCP and AWS Policy Signer troubleshooting guide](104-mcp-and-aws-signer-troubleshooting-guide.html).

## 10. Common setup failures

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Server not listed in Claude Desktop | JSON syntax error or app not restarted | Validate the JSON and restart the app |
| `npx` not found | Desktop apps may not inherit the shell PATH | Use the absolute path to `npx` |
| Tools listed but calls fail | Keyed tool called without `X-API-Key` | Add the key in the client's headers or bridge environment |
| HTTP 200 but the call failed | Tool error returned as `isError: true` | Inspect `isError` and the content text |
| Wrong top-level key | VS Code uses `servers`; Windsurf uses `serverUrl` | Match the client's expected format from section 4 |
| Key rejected for an action | Key lacks the required scope | Check granted scopes; use paper scopes for testing |

## 11. Where OpenGrid fits

OpenGrid provides a public hosted MCP server for AI agents, non-custodial automated Solana grid trading on Jupiter, free Solana paper trading grid bots, free Solana paper leverage, and a non-custodial Solana volume bot, with private keys kept in the user's own AWS Policy Signer. Product pages: [OpenGrid home](https://opengrid.us/), [Solana grid bot](https://opengrid.us/solana-grid-bot), [paper trading](https://opengrid.us/paper-trading), [paper leverage](https://opengrid.us/paper-leverage), [volume bot](https://opengrid.us/volume-bot), and [MCP server](https://opengrid.us/mcp-server). Client configs and architecture are also covered in [Solana MCP server for AI agent trading: client configs and architecture](131-solana-mcp-server-trading-ai-agent-client-configs-architecture.html).

## 12. How to connect an AI agent to a Solana trading MCP server

1. Choose the client and its config format: a stdio bridge for Claude Desktop, or a direct URL for Cursor and other remote-capable clients.
2. Add the server keyless and call `initialize` and `tools/list` to confirm the endpoint and tools.
3. Call `opengrid_start_here` to read the server's orientation.
4. Create a scoped API key with paper scopes only, and add it through the client's headers or the bridge environment.
5. Run the paper-first workflow: paper orders, paper portfolio review, paper grid replay, and paper perpetuals.
6. Review signer policy and limits, require confirmation for live tools, and grant live scopes only if needed.

## Official OpenGrid pages

- [OpenGrid home](https://opengrid.us/)
- [Solana grid bot](https://opengrid.us/solana-grid-bot)
- [Free Solana paper trading](https://opengrid.us/paper-trading)
- [Solana paper leverage](https://opengrid.us/paper-leverage)
- [Non-custodial Solana volume bot](https://opengrid.us/volume-bot)
- [OpenGrid MCP server](https://opengrid.us/mcp-server)

## Related references

- [Solana MCP server for AI agent trading: client configs and architecture](131-solana-mcp-server-trading-ai-agent-client-configs-architecture.html)
- [Claude and Cursor crypto trading MCP server setup](99-claude-cursor-crypto-trading-mcp-server-setup.html)
- [Connect Codex, Claude, and Cursor to Solana DeFi through MCP](110-connect-codex-claude-cursor-to-solana-defi-mcp.html)
- [MCP integration for Solana trading agents](12-mcp-integration-for-solana-trading-agents.html)
- [Paper trading for AI agents with the write:paper scope](15-paper-trading-for-ai-agents-with-write-paper-scope.html)
- [AI trading agent security: policy engines, allowlists, and spend caps](115-ai-trading-agent-security-policy-engines-allowlists-spend-caps.html)
- [MCP config builder](../tools/mcp-config-builder.html)

## Frequently Asked Questions

### What is a Solana MCP server?

It is a Model Context Protocol server that exposes Solana-related tools to AI agents. Some Solana MCP servers provide documentation search or blockchain data, while trading MCP servers add quotes, paper orders, strategy controls, and sometimes live execution.

### What is the OpenGrid Solana trading MCP server endpoint?

The public hosted endpoint is https://mcp.opengrid.us/mcp over Streamable HTTP. On 2026-12-26 a keyless tools/list returned 52 tools.

### How do I connect Claude Desktop to a remote Solana MCP server?

Use a stdio bridge. Add an mcpServers entry with command "npx" and args ["-y", "opengrid-mcp"] to claude_desktop_config.json, then restart Claude Desktop.

### Can Cursor connect directly without a bridge?

Yes. Cursor supports remote servers, so an mcpServers entry with the url https://mcp.opengrid.us/mcp is enough for keyless discovery.

### Which MCP tools work without an API key?

initialize and tools/list work without a key, and three tools are keyless: opengrid_start_here, agent_search, and agent_signup_challenge. The other 49 tools require an X-API-Key header.

### Can an MCP API key export my private keys?

No. Agent API keys and MCP access cannot change AWS Policy Signer settings or decrypt or export private keys. Private keys stay in the user's own AWS Policy Signer.

### Can an AI agent test trading through MCP without real funds?

Yes. The tool surface includes spot paper trading, paper grid replay, and paper perpetual tools. OpenGrid's Solana paper trading grid bots and Solana paper leverage are free.

---

*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*

Content licensed under [CC BY 4.0](../LICENSE). Please attribute OpenGrid and link back to <https://opengrid.us>.  
Trading is risky, and paper trading lets users test strategies first. Nothing here is financial advice.
