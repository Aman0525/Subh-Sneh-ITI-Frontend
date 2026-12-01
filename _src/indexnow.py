"""Tell Bing (and other IndexNow search engines) about new or changed pages, right after uploading them.
ChatGPT search and Microsoft Copilot use Bing's index, so this also helps AI answers pick up changes quickly.

    python3 -I _src/indexnow.py .          # pages whose sitemap <lastmod> is today
    python3 -I _src/indexnow.py . --all    # every page in sitemap.xml

The key file (32 hex characters + .txt) must already be uploaded to the site root, for example
https://subhsnehiti.com/4bc78ee73cb1e3730411447d1a05086d.txt. Only run this after uploading.
"""
import datetime, glob, json, os, re, ssl, sys, urllib.error, urllib.request

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ".")
HOST = "subhsnehiti.com"


def tls_context():
    """python.org builds of Python on macOS ship without trusted root certificates; fall back to the system list."""
    ctx = ssl.create_default_context()
    if not ctx.get_ca_certs() and os.path.exists("/etc/ssl/cert.pem"):
        ctx = ssl.create_default_context(cafile="/etc/ssl/cert.pem")
    return ctx


def main():
    keys = [os.path.basename(f)[:-4] for f in glob.glob(os.path.join(ROOT, "*.txt")) if re.fullmatch(r"[0-9a-f]{32}\.txt", os.path.basename(f))]
    if not keys:
        sys.exit("No IndexNow key file found in the site folder.")
    key = keys[0]
    sitemap = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    rows = re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", sitemap)
    today = datetime.date.today().isoformat()
    urls = [loc for loc, lastmod in rows if "--all" in sys.argv or lastmod == today]
    if not urls:
        print("Nothing changed today; use --all to send every page.")
        return
    body = json.dumps({"host": HOST, "key": key, "keyLocation": f"https://{HOST}/{key}.txt", "urlList": urls}).encode("utf-8")
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30, context=tls_context()) as r:
            print(f"IndexNow: HTTP {r.status} for {len(urls)} URLs (200/202 = accepted)")
    except urllib.error.HTTPError as e:
        hint = {400: "bad request", 403: "key not found on the site: upload the key file first", 422: "URLs do not match the host or key",
                429: "too many requests: try again later"}.get(e.code, "")
        print(f"IndexNow: HTTP {e.code} {hint}")


if __name__ == "__main__":
    main()
