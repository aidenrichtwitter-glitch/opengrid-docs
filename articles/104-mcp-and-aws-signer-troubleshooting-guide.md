# MCP Connection and AWS Policy Signer Troubleshooting Guide

> **Canonical HTML:** https://docs.opengrid.us/articles/104-mcp-and-aws-signer-troubleshooting-guide.html  
> **Updated:** 2026-12-22

**Short answer:** Most Streamable HTTP MCP connection problems come down to four checks: the exact endpoint URL, a JSON body with a method field, how the API key header is written, and whether the HTTP client identifies itself. The tables below list the HTTP status and response body recorded from https://mcp.opengrid.us/mcp and https://opengrid.us/api/agent/whoami on 2026-12-22. The signer section lists configuration checks for a non-custodial AWS Policy Signer setup, taken from the published signer documentation.

## 1. Start with a known-good request

```bash
curl -sS -i -X POST https://mcp.opengrid.us/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"probe","version":"1.0"}}}'

curl -sS -X POST https://mcp.opengrid.us/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

On 2026-12-26 initialize returned HTTP 200 with serverInfo OpenGrid-MCP version 1.3.0 and protocol version 2025-03-26; keyless tools/list returned 52 tools.

## 2. Recorded responses by request type

| Request | HTTP | Content type | Recorded response |
|---|---|---|---|
| GET https://mcp.opengrid.us/mcp | 200 | application/json | A small JSON description: {"name":"OpenGrid-MCP","post":"https://mcp.opengrid.us/mcp",...}. It is not an SSE stream. |
| POST initialize (client asked for 2025-06-18) | 200 | application/json | Result reports protocolVersion: "2025-03-26", serverInfo OpenGrid-MCP version 1.3.0, and an mcp-session-id response header. |
| POST initialize with no Accept header, or Accept: application/json only | 200 | application/json | Same initialize result. The server did not reject the request for missing stream headers. |
| POST initialize with Content-Type: text/plain or no content type | 200 | application/json | Same initialize result. Sending Content-Type: application/json is still the correct habit. |
| POST tools/list with no API key | 200 | application/json | 52 tools listed. |
| POST tools/list with an unknown Mcp-Session-Id | 200 | application/json | 52 tools listed; the unknown session id was not rejected. |
| POST tools/list with MCP-Protocol-Version: 1999-01-01 | 200 | application/json | 52 tools listed; the header value was not rejected. |
| POST body that is not valid JSON ({bad json) | 400 | application/json | {"message":"Expected property name or '}' in JSON at position 1 (line 1 column 2)"}. This is a plain JSON parse error, not a JSON-RPC error object. |
| POST with an empty body | 200 | application/json | {"jsonrpc":"2.0","id":null,"error":{"code":-32601,"message":"Method not found: (empty)"}} |
| POST unknown method foo/bar | 200 | application/json | {"jsonrpc":"2.0","id":3,"error":{"code":-32601,"message":"Method not found: foo/bar"}} |
| POST resources/list or prompts/list | 200 | application/json | JSON-RPC error -32601, Method not found. The initialize result advertises only the tools capability. |
| POST ping | 200 | application/json | {"jsonrpc":"2.0","id":4,"result":{}} |
| POST a JSON-RPC batch (array of requests) | 200 | application/json | An array of responses. |
| POST to https://mcp.opengrid.us/mcp/ (trailing slash) | 404 | text/plain | Not found |
| POST to https://mcp.opengrid.us/ (host root) | 200 | application/json | Same initialize result as /mcp. |
| POST initialize to https://opengrid.us/mcp | 200 | application/json | Same initialize result; this is the same MCP surface on the main origin. |
| DELETE https://mcp.opengrid.us/mcp | 404 | text/plain | Not found. There is no session-termination endpoint. |
| OPTIONS preflight | 204 | — | Allows GET, POST, OPTIONS and headers Content-Type, Accept, Authorization, X-API-Key, Mcp-Session-Id. |

## 3. Endpoint URL mistakes

- Trailing slash: https://mcp.opengrid.us/mcp/ returned HTTP 404 Not found.
- Host root: POST to https://mcp.opengrid.us/ returned the normal initialize result.
- Alternate origin: https://opengrid.us/mcp serves the same MCP surface.
- A plain GET returned a JSON description, not an event stream. Use Streamable HTTP (POST JSON-RPC).
- DELETE returned 404; there is no session-termination endpoint.

## 4. Handshake and protocol details

- The server answered protocolVersion "2025-03-26" even when the client requested "2025-06-18".
- Initialize returned an mcp-session-id header; later requests worked with, without, or with an unknown session id.
- Only the tools capability was advertised; resources/list and prompts/list returned -32601 Method not found.
- Malformed JSON returned HTTP 400 with a message field, not a JSON-RPC error.
- An empty body returned -32601 Method not found: (empty).

## 5. API keys: keyless discovery vs keyed tool calls

| Request | HTTP | Recorded response |
|---|---|---|
| tools/call opengrid_start_here, agent_search, agent_signup_challenge, no key | 200 | Normal result. These 3 of the 52 tools answered without a key. |
| tools/call any of the other 49 tools, no key | 200 | isError: true, text X-API-Key (ogk_live_…) required for this tool |
| tools/call with a tool name that does not exist | 200 | isError: true, text Unknown tool: does_not_exist |
| tools/call with an invalid ogk_live_ key (X-API-Key or Bearer) | 200 | isError: true, text Invalid or revoked API key |
| tools/call with Authorization: Bearer abc (not an ogk_live_ key) | 200 | isError: true, text Invalid or missing API key |
| REST GET /api/agent/whoami with no key | 401 | {"success":false,"error":"Missing API key","hint":"Send header X-API-Key: ogk_live_… (bare key, no Bearer word). Or Authorization: Bearer ogk_live_…",...} |
| REST GET /api/agent/whoami with an invalid key | 401 | {"success":false,"error":"Invalid or revoked API key"} |
| Python urllib request with the default Python-urllib/3.x user agent | 403 | Cloudflare JSON body, "title":"Error 1010: Access denied". The same request with a descriptive user agent, or from curl, returned 200. |

Key header rules from https://opengrid.us/api/public/agent-api.txt: send the bare key as X-API-Key: ogk_live_… or Authorization: Bearer ogk_live_…; do not put Bearer inside the X-API-Key value; do not put the key in the URL; do not guess scopes.

## 6. Client configuration checks (Claude Desktop, Cursor)

- JSON syntax: straight quotes, no trailing commas, matching braces.
- Cursor remote servers use "url": "https://mcp.opengrid.us/mcp".
- Claude Desktop configs that launch a local process use mcp-remote via npx with the URL as an argument.
- Key headers belong in the client's headers object (Cursor) or --header arguments (mcp-remote).
- Restart desktop clients after editing config.
- Listing tools works without a key; most tool calls need one.

Config builder: https://docs.opengrid.us/tools/mcp-config-builder.html

## 7. HTTP 403 from scripts and notebooks

Python urllib with its default user agent received HTTP 403 with a Cloudflare "Error 1010: Access denied" body. The same requests succeeded with curl or with an explicit User-Agent header.

## 8. Non-custodial AWS Policy Signer checks

The published architecture describes a policy-bound AWS Lambda behind a Function URL, an Ed25519 key in AWS KMS, and DynamoDB state in the user's own AWS account. The signer validates the bearer token, a nonce, a TTL, and the policy profile, then runs program allowlist, warm-destination, amount-cap, and simulation checks. A denied request returns a structured audit reason. The bearer used by OpenGrid cannot add warm destinations; that requires AWS IAM permissions in the user's account.

Signer Lite: register with POST /api/agent/v1/signer-lite/register using publicKey and an https workerUrl only; placeholder hosts such as example.invalid, localhost, and 127.0.0.1 are rejected (https://opengrid.us/api/public/signer-lite).

## 9. Quick diagnostic order

1. Run the known-good initialize curl.
2. Run keyless tools/list.
3. Call opengrid_start_here without a key.
4. If a keyed tool fails, read result.isError and the text.
5. Check key header format and scopes.
6. For unsigned live actions, read the signer's audit reason.
7. Test strategy changes with paper trading before live signing: https://opengrid.us/paper-trading

AI agents and developer tools such as Claude and Cursor can connect to OpenGrid's public hosted MCP server to research markets and run free Solana paper trading; the setup overview is on the [OpenGrid MCP server page](https://opengrid.us/mcp-server) ([opengrid.us/mcp-server](https://opengrid.us/mcp-server)).

## Frequently Asked Questions

### Why does an MCP tool call return HTTP 200 but still fail?

On the OpenGrid MCP server, tool-level problems are reported inside the JSON-RPC result with isError: true and a text message, while the HTTP status stays 200. Check result.isError and the text content, not only the HTTP status.

### Do I need an API key to list the OpenGrid MCP tools?

No. A keyless tools/list returned all 52 tools on 2026-12-26. Of those, 3 tools answered a keyless tools/call; the other 49 returned isError: true with the text that an X-API-Key is required.

### Which header should carry an OpenGrid Agent API key?

The public Agent API contract says to send the bare key as X-API-Key: ogk_live_…, or as Authorization: Bearer ogk_live_…, and not to put the word Bearer inside the X-API-Key value.

### Why does a Python script get HTTP 403 from an OpenGrid endpoint?

In checks on 2026-12-22, requests sent with Python urllib's default user agent received HTTP 403 with Cloudflare error 1010, while the same requests with a descriptive User-Agent header or from curl returned 200. Set an explicit User-Agent.

### Does connecting an MCP client give a server my private keys?

No. In a non-custodial design such as OpenGrid's, private keys stay in the user's own signer, for OpenGrid the user's own AWS Policy Signer, and the MCP client only sends requests and an optional scoped API key.

For first-time setup, use the [OpenGrid MCP quickstart: client config files and connection methods](../mcp-quickstart.html).

---
*Licensed under CC BY 4.0. Source: [OpenGrid](https://opengrid.us) · [Docs Hub](https://docs.opengrid.us/). Trading is risky; paper trading lets users test strategies first. Nothing here is financial advice.*

## Related guides

- [Solana MCP server for AI trading agents: Claude Desktop, Cursor, TypeScript and Python setup with scoped keys](136-solana-mcp-server-ai-trading-agents-claude-cursor-scoped-keys-policy-signer.html)
