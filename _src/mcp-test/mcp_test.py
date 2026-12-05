#!/usr/bin/env python3
"""End-to-end checks for the Subh Sneh ITI MCP server (mcp.php). From the site folder:

    python3 -I _src/mcp-test/mcp_test.py https://subhsnehiti.com          the live site
    php -S 127.0.0.1:8090 -t . _src/mcp-test/router.php                  a local server, then:
    python3 -I _src/mcp-test/mcp_test.py http://127.0.0.1:8090
"""
import base64, json, sys, urllib.error, urllib.request

BASE = sys.argv[1].rstrip("/")
MODERN = "2026-07-28"
LIVE_ENDPOINT = "https://subhsnehiti.com/mcp"
TOOLS = ["get_institute_info", "list_trades", "get_admission_info", "search_faq", "get_latest_notices"]
results = []


def req(method, path, body=None, headers=None):
    data = None if body is None else (body if isinstance(body, bytes) else json.dumps(body).encode())
    h = {"Accept": "application/json, text/event-stream", "User-Agent": "subhsneh-mcp-e2e"}
    if data is not None:
        h["Content-Type"] = "application/json"
    h.update(headers or {})
    r = urllib.request.Request(BASE + path, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(r, timeout=30) as resp:
            return resp.status, {k.lower(): v for k, v in resp.headers.items()}, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, {k.lower(): v for k, v in e.headers.items()}, e.read().decode("utf-8", "replace")


def j(body):
    try:
        return json.loads(body)
    except ValueError:
        return None


def check(name, cond, detail=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else f"\n     -> {str(detail)[:400]}"))


def modern(method, params=None, id_=1, name=None, version=MODERN, meta_version=None, headers=None, drop=()):
    p = dict(params or {})
    p["_meta"] = {"io.modelcontextprotocol/protocolVersion": meta_version or version,
                  "io.modelcontextprotocol/clientCapabilities": {},
                  "io.modelcontextprotocol/clientInfo": {"name": "e2e", "version": "1.0.0"}}
    msg = {"jsonrpc": "2.0", "method": method, "params": p}
    if id_ is not None:
        msg["id"] = id_
    h = {"MCP-Protocol-Version": version, "Mcp-Method": method}
    if name is not None:
        h["Mcp-Name"] = name
    h.update(headers or {})
    for k in drop:
        h.pop(k, None)
    return req("POST", "/mcp", msg, h)


def legacy(method, params=None, id_=1, version="2025-06-18", headers=None):
    msg = {"jsonrpc": "2.0", "method": method}
    if params is not None:
        msg["params"] = params
    if id_ is not None:
        msg["id"] = id_
    h = {"MCP-Protocol-Version": version} if version else {}
    h.update(headers or {})
    return req("POST", "/mcp", msg, h)


def text_of(body):
    d = j(body) or {}
    try:
        return d["result"]["content"][0]["text"], d["result"].get("isError")
    except (KeyError, IndexError, TypeError):
        return "", None


def err(body):
    return ((j(body) or {}).get("error") or {})


# ------------------------------------------------------------------ discovery
s, h, b = req("GET", "/.well-known/mcp/server-card.json", headers={"Accept": "application/json"})
card = j(b) or {}
check("card at /.well-known/mcp/server-card.json: 200 JSON with CORS",
      s == 200 and h.get("content-type", "").startswith("application/json") and h.get("access-control-allow-origin") == "*", (s, h))
check("card: name, version, endpoint, protocol versions, capabilities",
      card.get("name") == "com.subhsnehiti/institute" and card.get("version") and card.get("remotes", [{}])[0].get("url") == LIVE_ENDPOINT
      and MODERN in card["remotes"][0].get("supportedProtocolVersions", []) and "tools" in card.get("capabilities", {}), card)
s2, h2, b2 = req("GET", "/mcp/server-card", headers={"Accept": "application/mcp-server-card+json"})
check("card at /mcp/server-card: same card, application/mcp-server-card+json",
      s2 == 200 and h2.get("content-type", "").startswith("application/mcp-server-card+json") and j(b2) == card, (s2, h2.get("content-type")))
s, h, b = req("GET", "/.well-known/ai-catalog.json")
cat = j(b) or {}
check("AI catalog: 200, application/ai-catalog+json, points to the card",
      s == 200 and h.get("content-type", "").startswith("application/ai-catalog+json")
      and cat.get("entries", [{}])[0].get("url") == "https://subhsnehiti.com/mcp/server-card", (s, h.get("content-type"), cat))
s, h, b = req("OPTIONS", "/mcp", headers={"Origin": "https://example.com", "Access-Control-Request-Method": "POST",
                                          "Access-Control-Request-Headers": "content-type,mcp-protocol-version,mcp-method,mcp-name"})
check("OPTIONS /mcp: CORS preflight allows the MCP headers",
      s in (200, 204) and h.get("access-control-allow-origin") == "*" and "mcp-method" in h.get("access-control-allow-headers", "").lower(), (s, h))
s, h, b = req("GET", "/mcp")
check("GET /mcp: 405 with Allow: POST", s == 405 and "POST" in h.get("allow", ""), (s, h, b[:200]))

# ------------------------------------------------------------------ legacy (initialize) clients
s, h, b = legacy("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "e2e", "version": "1"}}, version=None)
r = (j(b) or {}).get("result", {})
check("legacy initialize 2025-06-18: same version, tools capability, no session id",
      s == 200 and r.get("protocolVersion") == "2025-06-18" and r.get("serverInfo", {}).get("name") == "com.subhsnehiti/institute"
      and "tools" in r.get("capabilities", {}) and "mcp-session-id" not in h and h.get("cache-control") == "no-store", (s, h, b[:300]))
s, h, b = legacy("initialize", {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "e2e", "version": "1"}}, version=None)
check("legacy initialize 2024-11-05: offers 2025-11-25", (j(b) or {}).get("result", {}).get("protocolVersion") == "2025-11-25", b[:300])
s, h, b = legacy("notifications/initialized", id_=None)
check("legacy notifications/initialized: 202, empty body", s == 202 and b == "", (s, b[:200]))
s, h, b = legacy("ping")
check("legacy ping: empty result object", s == 200 and (j(b) or {}).get("result") == {}, b[:200])
s, h, b = legacy("tools/list")
tools = (j(b) or {}).get("result", {}).get("tools", [])
check("legacy tools/list: the five read-only tools",
      [t.get("name") for t in tools] == TOOLS and all(t["inputSchema"].get("type") == "object" and t["annotations"]["readOnlyHint"] for t in tools),
      [t.get("name") for t in tools])
t, e = text_of(legacy("tools/call", {"name": "get_institute_info", "arguments": {}})[2])
check("get_institute_info: NCVT PU09002115, SCVT 2728, phone", e is False and "PU09002115" in t and "2728" in t and "8840315353" in t, t[:300])
t, e = text_of(legacy("tools/call", {"name": "list_trades", "arguments": {}})[2])
check("list_trades: Fitter with 60 seats, all four trades",
      e is False and "ITI Fitter Course" in t and "Seats: 60" in t and "COPA" in t and "Sewing" in t, t[:300])
t, e = text_of(legacy("tools/call", {"name": "get_admission_info", "arguments": {}})[2])
check("get_admission_info: SCVT code and enquiry form", e is False and "2728" in t and "admission-enquiry.html" in t, t[:300])
t, e = text_of(legacy("tools/call", {"name": "search_faq", "arguments": {"query": "Is Subh Sneh ITI NCVT approved?"}})[2])
first = t.split("\n\n")[1] if "\n\n" in t else ""
check("search_faq English: NCVT answer first, with code", e is False and "NCVT approved" in first and "PU09002115" in first, t[:400])
t, e = text_of(legacy("tools/call", {"name": "search_faq", "arguments": {"query": "एडमिशन कैसे लें", "limit": 3}})[2])
check("search_faq Hindi: Hindi answers", e is False and "एडमिशन" in t and "hindi" in t, t[:300])
t, e = text_of(legacy("tools/call", {"name": "search_faq", "arguments": {"query": "zzzz qqqq"}})[2])
check("search_faq no match: says so and lists main questions", e is False and "No close match" in t, t[:200])
t, e = text_of(legacy("tools/call", {"name": "search_faq", "arguments": {}})[2])
check("search_faq without query: tool error", e is True, t[:200])
t, e = text_of(legacy("tools/call", {"name": "get_latest_notices", "arguments": {"limit": 2}})[2])
check("get_latest_notices limit 2: two notices, newest first", e is False and "\n1. " in t and "\n2. " in t and "\n3. " not in t, t[:300])
s, h, b = legacy("tools/call", {"name": "no_such_tool", "arguments": {}})
check("unknown tool: -32602", err(b).get("code") == -32602, b[:200])
s, h, b = legacy("resources/list")
check("legacy unknown method: HTTP 200 with -32601", s == 200 and err(b).get("code") == -32601, (s, b[:200]))
s, h, b = legacy("tools/list", version="1999-01-01")
check("legacy unsupported MCP-Protocol-Version: 400 -32022", s == 400 and err(b).get("code") == -32022, (s, b[:200]))
s, h, b = legacy("tools/list", version=MODERN)
check("modern header without _meta: 400 -32020", s == 400 and err(b).get("code") == -32020, (s, b[:200]))

# ------------------------------------------------------------------ modern (2026-07-28) clients
s, h, b = modern("server/discover")
r = (j(b) or {}).get("result", {})
check("server/discover: versions, capabilities, cache hints, serverInfo",
      s == 200 and r.get("resultType") == "complete" and r.get("supportedVersions", [None])[0] == MODERN and "tools" in r.get("capabilities", {})
      and isinstance(r.get("ttlMs"), int) and r.get("cacheScope") == "public"
      and r.get("_meta", {}).get("io.modelcontextprotocol/serverInfo", {}).get("name") == "com.subhsnehiti/institute", (s, b[:400]))
s, h, b = modern("tools/list")
r = (j(b) or {}).get("result", {})
check("modern tools/list: tools, resultType, ttlMs", s == 200 and r.get("resultType") == "complete" and len(r.get("tools", [])) == 5 and "ttlMs" in r, b[:300])
s, h, b = modern("tools/call", {"name": "get_institute_info", "arguments": {}}, name="get_institute_info")
t, e = text_of(b)
check("modern tools/call: result with resultType", s == 200 and e is False and "PU09002115" in t and (j(b) or {})["result"].get("resultType") == "complete", b[:300])
enc = "=?base64?" + base64.b64encode(b"list_trades").decode() + "?="
s, h, b = modern("tools/call", {"name": "list_trades", "arguments": {}}, name=enc)
check("modern Mcp-Name in base64 form is accepted", s == 200 and text_of(b)[1] is False, (s, b[:200]))
s, h, b = modern("tools/list", drop=("MCP-Protocol-Version",))
check("modern: missing MCP-Protocol-Version header -> 400 -32020", s == 400 and err(b).get("code") == -32020, (s, b[:200]))
s, h, b = modern("tools/list", version="2025-11-25", meta_version=MODERN)
check("modern: header/body version mismatch -> 400 -32020", s == 400 and err(b).get("code") == -32020, (s, b[:200]))
s, h, b = modern("tools/list", drop=("Mcp-Method",))
check("modern: missing Mcp-Method -> 400 -32020", s == 400 and err(b).get("code") == -32020, (s, b[:200]))
s, h, b = modern("tools/list", headers={"Mcp-Method": "tools/call"})
check("modern: Mcp-Method mismatch -> 400 -32020", s == 400 and err(b).get("code") == -32020, (s, b[:200]))
s, h, b = modern("tools/call", {"name": "list_trades", "arguments": {}})
check("modern: tools/call without Mcp-Name -> 400 -32020", s == 400 and err(b).get("code") == -32020, (s, b[:200]))
s, h, b = modern("tools/call", {"name": "list_trades", "arguments": {}}, name="get_institute_info")
check("modern: Mcp-Name mismatch -> 400 -32020", s == 400 and err(b).get("code") == -32020, (s, b[:200]))
s, h, b = modern("tools/list", version="2099-01-01")
e2 = err(b)
check("modern: unsupported version -> 400 -32022 listing supported versions",
      s == 400 and e2.get("code") == -32022 and MODERN in e2.get("data", {}).get("supported", []) and e2["data"].get("requested") == "2099-01-01", (s, b[:300]))
s, h, b = modern("prompts/list")
check("modern: unknown method -> 404 -32601", s == 404 and err(b).get("code") == -32601, (s, b[:200]))
s, h, b = modern("notifications/cancelled", id_=None)
check("modern: notification -> 202", s == 202 and b == "", (s, b[:200]))

# ------------------------------------------------------------------ JSON-RPC and HTTP edge cases
s, h, b = req("POST", "/mcp", b"{not json")
check("invalid JSON -> 400 -32700", s == 400 and err(b).get("code") == -32700, (s, b[:200]))
s, h, b = req("POST", "/mcp", {})
check("empty object -> 400 -32600", s == 400 and err(b).get("code") == -32600, (s, b[:200]))
s, h, b = req("POST", "/mcp", {"jsonrpc": "2.0", "id": None, "method": "ping"})
check("null id -> 400", s == 400, (s, b[:200]))
s, h, b = req("POST", "/mcp", [{"jsonrpc": "2.0", "id": 1, "method": "ping"}, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}])
batch = j(b)
check("2025-03-26 batch -> two responses", s == 200 and isinstance(batch, list) and [x.get("id") for x in batch] == [1, 2], (s, b[:200]))
s, h, b = legacy("ping", headers={"Origin": "evil"})
check("malformed Origin -> 403", s == 403, (s, b[:200]))
s, h, b = legacy("ping", headers={"Origin": "https://example.com"})
check("normal Origin -> allowed", s == 200 and h.get("access-control-allow-origin") == "*", (s, h))
s, h, b = req("POST", "/mcp", b'{"jsonrpc":"2.0","id":1,"method":"ping","params":{"pad":"' + b"x" * 70000 + b'"}}')
check("body over 64 KB -> 413", s == 413, (s, b[:200]))

print(f"\n{sum(results)} passed, {len(results) - sum(results)} failed")
sys.exit(0 if all(results) else 1)
