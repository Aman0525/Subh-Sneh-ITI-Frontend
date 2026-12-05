"""Data and discovery files for the read-only MCP server (mcp.php at the site root).

Built from the finished website, so the server always says what the pages say:
  mcp-data.json                      facts (llms.txt), trades (Course data + _src/data/seats.csv),
                                     admission Q&A (fee.html) and every FAQ on the site; read by mcp.php
  .well-known/mcp/server-card.json   MCP Server Card; mcp.php also serves it at /mcp/server-card
  .well-known/ai-catalog.json        AI Catalog that points to the card (domain-level discovery)
The server's name, title, version and protocol versions are read from mcp.php.

Run after make_sitemap.py:   python3 -I _src/make_mcp.py .
"""
import csv, datetime, json, os, re, sys
from html import unescape

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
BASE = "https://subhsnehiti.com/"
ENDPOINT = BASE + "mcp"
CARD_SCHEMA = "https://static.modelcontextprotocol.io/schemas/v1/server-card.schema.json"
SCVT_PORTAL = "https://www.scvtup.in/"


def read(rel):
    return open(os.path.join(ROOT, rel), encoding="utf-8").read()


def clean(text):
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", "", str(text)))).strip()


def identity():
    php = read("mcp.php")
    const = lambda n: re.search(rf"^const {n} = '([^']*)';", php, re.M).group(1)
    versions = lambda n: re.findall(r"'([^']+)'", re.search(rf"^const {n} = \[(.*?)\];", php, re.M).group(1))
    return {"name": const("SERVER_NAME"), "title": const("SERVER_TITLE"), "version": const("SERVER_VERSION"),
            "description": const("SERVER_DESCRIPTION"), "modern": versions("MODERN_VERSIONS"), "legacy": versions("LEGACY_VERSIONS")}


def json_ld(src):
    items = []
    for m in re.finditer(r'(?s)<script type="application/ld\+json">(.*?)</script>', src):
        data = json.loads(m.group(1))
        stack = data if isinstance(data, list) else [data]
        while stack:
            x = stack.pop(0)
            if isinstance(x, list):
                stack = x + stack
            elif isinstance(x, dict):
                stack = (x["@graph"] + stack) if "@graph" in x else stack
                if "@graph" not in x:
                    items.append(x)
    return items


def types(item):
    t = item.get("@type", [])
    return t if isinstance(t, list) else [t]


def pages():
    """Indexable pages in sitemap order (the homepage first)."""
    out = []
    for loc in re.findall(r"<loc>([^<]+)</loc>", read("sitemap.xml")):
        rel = (loc[len(BASE):] or "index.html") if loc.startswith(BASE) else None
        if rel and rel.endswith(".html") and os.path.exists(os.path.join(ROOT, rel)):
            out.append(rel)
    return out


def page_url(rel):
    return BASE if rel == "index.html" else BASE + rel


def llms_txt():
    text = read("llms.txt")
    summary = re.search(r"(?m)^> (.+)$", text).group(1).strip()
    facts_block = re.search(r"(?s)\nKey facts:\n(.*?)\n## ", text).group(1)
    facts = [line[2:].strip() for line in facts_block.splitlines() if line.startswith("- ")]
    pages_block = re.search(r"(?s)\n## Main pages\n(.*?)(\n## |\Z)", text).group(1)
    links = []
    for m in re.finditer(r"(?m)^- \[(.+?)\]\((https?://[^)\s]+)\)(?::\s*(.*))?$", pages_block):
        links.append({"title": m.group(1).strip(), "url": m.group(2), "note": (m.group(3) or "").strip()})
    assert summary and facts and links, "llms.txt: summary, Key facts or Main pages not found"
    return summary, facts, links


def duration(iso):
    m = re.fullmatch(r"P(\d+)([YM])", iso or "")
    if not m:
        return ""
    n, unit = int(m.group(1)), {"Y": "year", "M": "month"}[m.group(2)]
    return f"{n} {unit}" + ("" if n == 1 else "s")


def seats():
    path = os.path.join(ROOT, "_src", "data", "seats.csv")
    rows = [r for r in csv.DictReader(open(path, encoding="utf-8-sig")) if (r.get("trade") or "").strip()]
    session = next((r["session"].strip() for r in rows if (r.get("session") or "").strip()), "")
    return {r["trade"].strip().lower(): r["seats"].strip() for r in rows}, session


def build():
    ident = identity()
    summary, facts, links = llms_txt()
    seat_map, session = seats()
    faqs, seen, trades, org, admission_faqs = [], {}, [], None, []
    for rel in pages():
        src = read(rel)
        lang = (re.search(r'<html lang="([a-z]+)"', src) or [None, "en"])[1]
        for item in json_ld(src):
            t = types(item)
            if "FAQPage" in t:
                for q in item.get("mainEntity", []):
                    question, answer = clean(q.get("name", "")), clean((q.get("acceptedAnswer") or {}).get("text", ""))
                    if not question or not answer:
                        continue
                    if rel == "fee.html":
                        admission_faqs.append({"q": question, "a": answer})
                    key = re.sub(r"[\s?।]+", " ", question.lower()).strip()
                    if key not in seen:
                        seen[key] = len(faqs)
                        faqs.append({"q": question, "a": answer, "url": page_url(rel), "lang": lang})
                    elif len(answer) > len(faqs[seen[key]]["a"]):  # the same question on two pages: keep the fuller answer
                        faqs[seen[key]].update(a=answer, url=page_url(rel))
            if "Course" in t and item.get("inLanguage", "en") == "en":
                name = clean(item.get("name", ""))
                seat = next((v for k, v in seat_map.items() if k in name.lower()), "")
                trades.append({"name": name, "duration": duration(item.get("timeRequired")),
                               "eligibility": clean(item.get("coursePrerequisites", "")),
                               "seats": seat, "certificate": clean(item.get("educationalCredentialAwarded", "")),
                               "description": clean(item.get("description", "")), "url": item.get("url") or page_url(rel)})
            if org is None and "EducationalOrganization" in t and item.get("identifier"):
                org = item
    # COPA has no Course data of its own (it runs through a partner ITI): use its page summary
    copa = read("copa.html")
    trades.append({"name": "COPA (Computer Operator and Programming Assistant)",
                   "seats": seat_map.get("copa", ""),
                   "description": clean(re.search(r'<meta name="description" content="([^"]*)"', copa).group(1)),
                   "url": BASE + "copa.html"})
    order = list(seat_map)  # the order of _src/data/seats.csv: Fitter, Electrician, Sewing Technology, COPA
    trades.sort(key=lambda t: next((n for n, k in enumerate(order) if k in t["name"].lower()), len(order)))
    assert len(trades) >= 4 and all(t["url"] for t in trades), trades
    assert org, "no EducationalOrganization with identifiers found"
    identifiers = [{"name": i["propertyID"], "value": i["value"]} for i in org["identifier"]]
    prospectus = next(l["url"] for l in links if "prospectus" in l["title"].lower())
    fee_desc = clean(re.search(r'<meta name="description" content="([^"]*)"', read("fee.html")).group(1))
    admission = {
        "page": BASE + "fee.html", "summary": fee_desc, "faqs": admission_faqs,
        "links": [{"title": "Admission enquiry form (the admission team calls back within one working day)", "url": BASE + "admission-enquiry.html"},
                  {"title": "Admission and fees page", "url": BASE + "fee.html"},
                  {"title": "Prospectus 2027-28 (PDF)", "url": prospectus},
                  {"title": "UP SCVT online admission portal (choose ITI code 2728)", "url": SCVT_PORTAL},
                  {"title": "UP Government scholarship", "url": BASE + "gov_scholarship.html"}],
    }
    for l in admission["links"]:
        if l["url"].startswith(BASE):
            assert os.path.exists(os.path.join(ROOT, l["url"][len(BASE):])), l["url"]
    assert admission_faqs, "fee.html has no FAQ"
    data = {"generated": datetime.date.today().isoformat(), "summary": summary, "identifiers": identifiers, "facts": facts,
            "links": links, "session": session, "trades": trades, "admission": admission, "faqs": faqs}

    versions = ident["modern"] + ident["legacy"]
    card = {
        "$schema": CARD_SCHEMA,
        "name": ident["name"],
        "version": ident["version"],
        "title": ident["title"],
        "description": ident["description"],
        "websiteUrl": BASE,
        "icons": [{"src": BASE + "image/icon-192.png", "mimeType": "image/png", "sizes": ["192x192"]}],
        "remotes": [{"type": "streamable-http", "url": ENDPOINT, "supportedProtocolVersions": versions}],
        # The same facts in the shape of the earlier SEP-1649 draft, which some discovery tools still read
        "protocolVersion": ident["legacy"][0],
        "serverInfo": {"name": ident["name"], "title": ident["title"], "version": ident["version"]},
        "transport": {"type": "streamable-http", "endpoint": "/mcp"},
        "capabilities": {"tools": {"listChanged": False}},
    }
    check_card(card)
    catalog = {"specVersion": "0.9", "entries": [{
        "identifier": "urn:air:subhsnehiti.com:institute:mcp", "displayName": ident["title"],
        "type": "application/mcp-server-card+json", "url": BASE + "mcp/server-card"}]}
    return data, card, catalog


def check_card(card):
    """The rules of the v1 Server Card schema that a hand edit could break."""
    assert card["$schema"] == CARD_SCHEMA
    assert re.fullmatch(r"[a-zA-Z0-9.-]+/[a-zA-Z0-9._-]+", card["name"]) and 3 <= len(card["name"]) <= 200, card["name"]
    assert 1 <= len(card["description"]) <= 100, f"description is {len(card['description'])} characters (max 100)"
    assert 1 <= len(card["title"]) <= 100 and len(card["version"]) <= 255
    assert not re.search(r"[\^~<>=*x]|\.x", card["version"]), "version must not be a range"
    for r in card["remotes"]:
        assert r["type"] in ("streamable-http", "sse") and re.fullmatch(r"https?://\S+", r["url"])


def write_json(rel, obj, indent=2):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=indent)
        f.write("\n")


if __name__ == "__main__":
    data, card, catalog = build()
    write_json("mcp-data.json", data, indent=1)
    write_json(".well-known/mcp/server-card.json", card)
    write_json(".well-known/ai-catalog.json", catalog)
    print(f"mcp: {len(data['faqs'])} FAQs, {len(data['trades'])} trades, {len(data['admission']['faqs'])} admission answers; "
          f"card {card['name']} {card['version']}")
