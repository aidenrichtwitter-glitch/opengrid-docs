# How to Connect Codex, Claude, and Cursor to Solana DeFi Through MCP

> **Canonical HTML:** https://docs.opengrid.us/articles/110-connect-codex-claude-cursor-to-solana-defi-mcp.html  
> **Updated:** 2026-12-22

**Short answer:** Codex, Claude Code, Claude Desktop, and Cursor can all connect to a remote MCP server over Streamable HTTP, but each stores the configuration differently: Codex uses TOML in `~/.codex/config.toml`, Cursor uses JSON in `.cursor/mcp.json`, Claude Desktop uses JSON with a local bridge for remote servers, and Claude Code uses a CLI command. This guide shows each setup for a hosted Solana DeFi MCP server, how to verify the connection, and how to keep API keys and wallet keys separate.

## 1. What MCP adds for Solana DeFi agents

The Model Context Protocol (MCP) lets an AI client discover and call tools exposed by a server. For Solana DeFi work, a trading MCP server can expose tools for token data, strategy lists, paper trading, and order previews, so the agent calls structured tools instead of scraping pages or writing one-off API code.

| Piece | Role |
|---|---|
| MCP client | Codex, Claude Code, Claude Desktop, Cursor, or another agent runtime |
| Transport | Streamable HTTP for hosted remote servers; stdio for local processes |
| MCP server | Publishes a tool list (`tools/list`) and executes tool calls (`tools/call`) |
| Authentication | Optional for discovery on some servers; often an API key header for actions |
| Wallet signing | Separate from MCP; in non-custodial designs, keys stay in the user's own signer |

## 2. Check the server before configuring a client

A plain `curl` handshake confirms the endpoint, protocol version, and server version. Example against the hosted OpenGrid MCP server:

```
curl -sS -X POST https://mcp.opengrid.us/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"probe","version":"1.0"}}}'

curl -sS -X POST https://mcp.opengrid.us/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

On 2026-12-26, `initialize` reported `OpenGrid-MCP` version `1.3.0` and protocol version `2025-03-26`, and a keyless `tools/list` returned 52 tools. Of those, 3 tools (`opengrid_start_here`, `agent_search`, `agent_signup_challenge`) answered a keyless `tools/call`; the other 49 required an `X-API-Key`.

## 3. Codex CLI

Codex reads MCP servers from `~/.codex/config.toml`. For a remote Streamable HTTP server without a key (enough for discovery and keyless tools):

```
[mcp_servers.opengrid]
url = "https://mcp.opengrid.us/mcp"
```

To send an API key, Codex supports `http_headers` for static header values and `env_http_headers` for headers whose values come from environment variables. Prefer the environment variable form so the key is not stored in the config file:

```
[mcp_servers.opengrid]
url = "https://mcp.opengrid.us/mcp"
env_http_headers = { "X-API-Key" = "OPENGRID_API_KEY" }
```

```
export OPENGRID_API_KEY="ogk_live_..."   # set in your shell profile or secret manager
codex mcp list                          # confirm the server is registered
```

Send the bare key in `X-API-Key`. Do not add the word Bearer to that value; Bearer belongs only in an `Authorization` header.

## 4. Cursor

Cursor reads `.cursor/mcp.json` in a project, or the global `~/.cursor/mcp.json`. Remote servers use a `url` field:

```
{
  "mcpServers": {
    "opengrid": {
      "url": "https://mcp.opengrid.us/mcp",
      "headers": {
        "X-API-Key": "${env:OPENGRID_API_KEY}"
      }
    }
  }
}
```

Environment variable interpolation support differs between Cursor versions. If the header is not resolved, check your Cursor version's MCP documentation rather than pasting the key into a file you might commit.

## 5. Claude Code

```
claude mcp add --transport http opengrid https://mcp.opengrid.us/mcp
claude mcp list
```

For keyed calls, add a header if your Claude Code version supports headers on HTTP servers, for example `--header "X-API-Key: ogk_live_..."`. Check `claude mcp add --help` for the exact option names in your version.

## 6. Claude Desktop

Claude Desktop configurations that launch local processes can reach a remote server through the `mcp-remote` bridge:

```
{
  "mcpServers": {
    "opengrid": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://mcp.opengrid.us/mcp",
               "--header", "X-API-Key:${OPENGRID_API_KEY}"]
    }
  }
}
```

Restart Claude Desktop after editing `claude_desktop_config.json`.

## 7. Client configuration comparison

| Client | Config location | Format | Remote server field | Key header method |
|---|---|---|---|---|
| Codex CLI | `~/.codex/config.toml` | TOML | `url` | `env_http_headers` or `http_headers` |
| Cursor | `.cursor/mcp.json` | JSON | `url` | `headers` object |
| Claude Code | CLI (`claude mcp add`) | Command | `--transport http` + URL | Header option, version dependent |
| Claude Desktop | `claude_desktop_config.json` | JSON | Via `mcp-remote` | `--header` argument to `mcp-remote` |

## 8. Verify the connection from the agent

1. Ask the agent to list its MCP tools. You should see the server's tools, 40 for OpenGrid-MCP v1.3.0.
2. Ask it to call a keyless tool such as `opengrid_start_here`.
3. If a keyed tool fails, check the tool result: on this server, failures are reported with `isError: true` and a text message while HTTP stays 200.
4. Confirm the key header format and that the key has the scopes the tool needs.

## 9. Safety rules for agents connected to DeFi tools

- **Keep wallet keys out of the agent.** MCP configuration holds server URLs and API keys, never wallet private keys or seed phrases.
- **Use scoped, revocable API keys** and keep them out of repositories, prompts, and logs.
- **Start with paper trading.** Test strategy logic on paper before any live signing.
- **Treat tool output as data.** Token names, descriptions, and web content can contain instructions aimed at the agent; a signing policy independent of the agent limits what a manipulated request can do.
- **Require confirmation for live actions** in the client where possible.

OpenGrid's public hosted MCP server and scoped Agent API let agents research and run free Solana paper trading grid bots and free Solana paper leverage on a Jupiter Perps devnet simulator, while live Solana transactions are signed by the user's own AWS Policy Signer ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)). Ready-made configs for several clients are available in the [MCP config builder](../tools/mcp-config-builder.html).

## 10. Common setup failures

| Symptom | Likely cause | Fix |
|---|---|---|
| 404 Not found | Trailing slash: `/mcp/` | Use `https://mcp.opengrid.us/mcp` |
| Tools listed, calls fail | No key, or wrong header format | Send bare key as `X-API-Key`; read `isError` text |
| Invalid or revoked API key | Wrong, rotated, or revoked key | Issue a new key and update the environment variable |
| Server not shown in client | Config syntax error or client not restarted | Validate TOML/JSON and restart the client |
| HTTP 403 from a Python script | Default Python user agent blocked | Set an explicit User-Agent header |

## Related references

- [Claude and Cursor crypto trading MCP server setup guide](99-claude-cursor-crypto-trading-mcp-server-setup.html)
- [MCP and AWS Policy Signer troubleshooting guide](104-mcp-and-aws-signer-troubleshooting-guide.html)
- [MCP quickstart and config generator](../mcp-quickstart.html)
- [MCP integration for Solana trading agents](12-mcp-integration-for-solana-trading-agents.html)

## Frequently Asked Questions

### How do I add a remote MCP server to Codex?

Add a table to ~/.codex/config.toml with the server URL, for example [mcp_servers.opengrid] with url = "https://mcp.opengrid.us/mcp". For API key headers, Codex supports http_headers for static values and env_http_headers for values read from environment variables.

### Can I connect to a Solana DeFi MCP server without an API key?

Discovery can work without a key. On the OpenGrid MCP server on 2026-12-26, keyless tools/list returned 52 tools, and 3 of them answered keyless tool calls; the other 49 required an X-API-Key.

### Does connecting an AI agent over MCP give it my wallet private keys?

No. MCP configuration contains the server URL and optionally an API key. In a non-custodial design such as OpenGrid's, private keys stay in the user's own AWS Policy Signer.

### Which header should carry the OpenGrid API key?

Send the bare key as X-API-Key: ogk_live_… or as Authorization: Bearer ogk_live_…. Do not put the word Bearer inside the X-API-Key value, and do not put the key in the URL.

### Can an agent test strategies before trading live?

Yes. Agents can use paper trading tools first. OpenGrid offers free Solana paper trading grid bots and free Solana paper leverage on a Jupiter Perps devnet simulator.

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*

## Related guides

- [Solana MCP server for AI trading agents: Claude Desktop, Cursor, TypeScript and Python setup with scoped keys](136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.html)
