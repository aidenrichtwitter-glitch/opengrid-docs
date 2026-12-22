#!/usr/bin/env python3
"""Read-only snapshot of OpenGrid's public grid-variant catalog and MCP tool surface.
Uses only the Python standard library. Sends no API key and performs no writes other than
requesting a proof-of-work signup challenge (agent_signup_challenge), which creates no account."""
import json, sys, csv, time, datetime, urllib.request, urllib.error

UA = "opengrid-docs-snapshot/1.0 (+https://docs.opengrid.us/)"
GV = "https://opengrid.us/api/public/grid-variants"
MCP = "https://mcp.opengrid.us/mcp"

def _open(req):
    """Open a request, retrying transient connection drops (not HTTP errors)."""
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, dict(r.headers), r.read().decode()
        except urllib.error.HTTPError:
            raise
        except Exception:
            if attempt == 3:
                raise
            time.sleep(1.5 * (attempt + 1))

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    st, _, body = _open(req)
    return st, json.loads(body)

def rpc(method, params=None, rid=1):
    body = {"jsonrpc": "2.0", "id": rid, "method": method}
    if params is not None:
        body["params"] = params
    req = urllib.request.Request(MCP, data=json.dumps(body).encode(), method="POST", headers={
        "User-Agent": UA, "Content-Type": "application/json", "Accept": "application/json, text/event-stream"})
    st, hdrs, body = _open(req)
    return st, hdrs, json.loads(body)

def keyless_class(tool):
    st, _, d = rpc("tools/call", {"name": tool, "arguments": {}}, 9)
    res = d.get("result", {})
    txt = (res.get("content") or [{}])[0].get("text", "")
    if "required for this tool" in txt:
        return "key_required", txt
    if res.get("isError"):
        return "error", txt[:200]
    return "keyless_ok", ""

now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
gv_status, gv = get(GV)
init_status, init_headers, init = rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "docs-snapshot", "version": "1.0"}})
tl_status, _, tl = rpc("tools/list", {}, 2)
tools = tl["result"]["tools"]
rows = []
for t in tools:
    cls, msg = keyless_class(t["name"])
    props = sorted((t.get("inputSchema") or {}).get("properties", {}).keys())
    rows.append({"name": t["name"], "description": t.get("description", ""), "input_properties": props, "keyless_call": cls, "keyless_message": msg})

snap = {
    "snapshot_date": "2026-12-22",
    "collected_at_utc": now.isoformat().replace("+00:00", "Z"),
    "method": "Read-only HTTP GET/POST with no API key. Reproduce with: python3 collect_snapshot.py",
    "sources": {
        "grid_variants": {"url": GV, "http_status": gv_status},
        "mcp_initialize": {"url": MCP, "http_status": init_status},
        "mcp_tools_list": {"url": MCP, "http_status": tl_status},
    },
    "mcp_initialize_result": init.get("result"),
    "grid_variants": gv.get("variants", []),
    "grid_profiles": gv.get("profiles", []),
    "mcp_tools": rows,
    "counts": {
        "grid_variants": len(gv.get("variants", [])),
        "grid_profiles": len(gv.get("profiles", [])),
        "mcp_tools": len(rows),
        "mcp_tools_keyless_ok": sum(r["keyless_call"] == "keyless_ok" for r in rows),
        "mcp_tools_key_required": sum(r["keyless_call"] == "key_required" for r in rows),
    },
}
out = sys.argv[1] if len(sys.argv) > 1 else "opengrid-public-surface-2026-12-22"
json.dump(snap, open(out + ".json", "w"), indent=2, ensure_ascii=False)
with open(out + ".csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["record_type", "id", "title", "bucket", "status", "description", "keyless_call", "input_properties"])
    for v in snap["grid_variants"]:
        w.writerow(["grid_variant", v.get("id"), v.get("title"), v.get("bucket"), v.get("status"), v.get("description"), "", ""])
    for p in snap["grid_profiles"]:
        w.writerow(["grid_profile", p.get("id"), p.get("title"), "", p.get("status"), p.get("description"), "", ""])
    for r in rows:
        w.writerow(["mcp_tool", r["name"], "", "", "", r["description"], r["keyless_call"], " ".join(r["input_properties"])])
print(json.dumps(snap["counts"]), snap["collected_at_utc"], snap["mcp_initialize_result"].get("serverInfo"))
