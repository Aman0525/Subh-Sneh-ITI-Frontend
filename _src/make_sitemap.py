"""Write sitemap.xml from the built pages. Run LAST, after all builders.

    python3 -I _src/make_sitemap.py .

- Lists every page that can be indexed (skips pages with <meta name="robots" content="noindex...">).
- Uses each page's canonical URL.
- <lastmod> only changes when a page's content changes (hashes kept in _src/data/sitemap-state.json),
  because Google trusts lastmod only when it is accurate.
- Prints the URLs that changed, so they can be sent to IndexNow (_src/indexnow.py).
"""
import datetime, glob, hashlib, json, os, re, sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
STATE = os.path.join(ROOT, "_src", "data", "sitemap-state.json")
TODAY = datetime.date.today().isoformat()


def main():
    state = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}
    entries, changed = [], []
    for path in sorted(glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "Gallery", "*.html"))):
        html = open(path, encoding="utf-8").read()
        head = html[:html.find("</head>")]
        robots = re.search(r'<meta name="robots" content="([^"]*)"', head)
        if robots and "noindex" in robots.group(1):
            continue
        can = re.search(r'<link rel="canonical" href="([^"]+)"', head)
        if not can:
            print("skipped (no canonical):", os.path.relpath(path, ROOT))
            continue
        loc = can.group(1)
        digest = hashlib.sha1(html.encode("utf-8")).hexdigest()
        old = state.get(loc)
        if not old or old["hash"] != digest:
            state[loc] = {"hash": digest, "lastmod": TODAY}
            changed.append(loc)
        entries.append((loc, state[loc]["lastmod"]))
    live = {loc for loc, _ in entries}
    state = {k: v for k, v in state.items() if k in live}
    entries.sort(key=lambda e: (e[0] != "https://subhsnehiti.com/", e[0]))
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml += [f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod></url>" for loc, lastmod in entries]
    xml.append("</urlset>")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(xml) + "\n")
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1, sort_keys=True)
    print(f"sitemap.xml: {len(entries)} pages, {len(changed)} changed today")
    for loc in changed:
        print("  changed:", loc)


if __name__ == "__main__":
    main()
