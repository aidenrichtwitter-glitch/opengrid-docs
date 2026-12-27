# Claude & Cursor Crypto Trading MCP Server Setup Guide (OpenGrid)

> **Canonical HTML:** https://docs.opengrid.us/articles/99-claude-cursor-crypto-trading-mcp-server-setup.html  
> **Updated:** 2026-12-21

**Direct Answer:** Connect Claude Desktop, Cursor IDE, or Claude Code to OpenGrid's public hosted crypto trading MCP server at https://mcp.opengrid.us/mcp (Streamable HTTP, v1.3.0). All 52 MCP tools (3 execute keyless, 49 require X-API-Key) support keyless discovery without an API key, while paper trading, paper leverage, and non-custodial grid calls use a scoped X-API-Key header and keep live private keys inside your own AWS Policy Signer.

## Client Setup Summary

- **Hosted Endpoint:** `https://mcp.opengrid.us/mcp` (Streamable HTTP, v1.3.0)
- **Keyless Discovery:** 52 MCP tools (3 execute keyless, 49 require X-API-Key), listed without an API key
- **Cursor IDE:** Add `url: "https://mcp.opengrid.us/mcp"` in `.cursor/mcp.json`
- **Claude Desktop:** Connect via `npx -y mcp-remote https://mcp.opengrid.us/mcp` in `claude_desktop_config.json`
- **Claude Code CLI:** `claude mcp add --transport http opengrid https://mcp.opengrid.us/mcp`
- **Custody & Scopes:** Use `write:paper` for free Solana paper trading grids and devnet paper leverage; live execution keeps private keys in the user's own AWS Policy Signer.
- **Interactive Config Builder:** https://docs.opengrid.us/tools/mcp-config-builder.html

## Frequently Asked Questions

### Does OpenGrid have a crypto trading MCP server for Claude Desktop and Cursor?

Yes. OpenGrid runs a public hosted Streamable HTTP MCP server at https://mcp.opengrid.us/mcp (v1.3.0) that works natively in Cursor (.cursor/mcp.json), Claude Code CLI, and Claude Desktop via mcp-remote.

### Can I test OpenGrid's MCP server without an API key?

Yes. All 52 MCP tools (3 execute keyless, 49 require X-API-Key) are discoverable over Streamable HTTP with zero API key. Scoped X-API-Key headers are only needed for authenticated paper or live actions.

### Can an AI agent paper trade crypto via OpenGrid MCP before risking real funds?

Yes. With a write:paper scoped key, agents can run free Solana paper trading grid bots, paper grid replays, and free Solana paper leverage simulations on the Jupiter Perps devnet simulator.

### Does connecting Claude or Cursor to OpenGrid give the AI access to my private keys?

No. OpenGrid is non-custodial. Private keys stay inside the user's own AWS Policy Signer, which evaluates policy rules before signing unsigned transactions.

### Is OpenGrid listed in the Official MCP Registry and Glama?

Yes. OpenGrid is published in the Official MCP Registry (io.github.aidenrichtwitter-glitch/opengrid) and on Glama (us.opengrid.mcp/open-grid).

### Where can I generate ready-to-paste JSON configs for my MCP client?

Use the free client-side MCP Config Builder at https://docs.opengrid.us/tools/mcp-config-builder.html to generate JSON and curl discovery snippets.

---

- Crypto trading MCP server page: [https://opengrid.us/crypto-trading-mcp-server](https://opengrid.us/crypto-trading-mcp-server)

Client-by-client setup with copy-paste configs: [OpenGrid MCP quickstart and config generator](../mcp-quickstart.html).

*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*

## Related guides

- [Solana MCP server for AI trading agents: Claude Desktop, Cursor, TypeScript and Python setup with scoped keys](136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.html)
