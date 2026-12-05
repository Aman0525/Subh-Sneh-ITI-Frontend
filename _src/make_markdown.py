"""Markdown copies of every indexable page, for AI agents and assistants.

- Follows the llmstxt.org convention: fitter.html -> fitter.html.md, and the homepage -> index.html.md.
- .htaccess serves the copy at the SAME address when a client sends "Accept: text/markdown" (browsers never do),
  and marks every .md file noindex, so the copies never compete with the HTML pages in Google.
- Each HTML page gets <link rel="alternate" type="text/markdown" href="..."> so agents can find its copy.

The page list comes from sitemap.xml, so run this LAST, after make_sitemap.py:
    python3 -I _src/make_markdown.py .
Never edit the .md files by hand: they are rebuilt from the HTML every time.
"""
import glob, os, re, sys
from html import unescape
from html.parser import HTMLParser
from urllib.parse import urljoin

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
BASE = "https://subhsnehiti.com/"
FOOTER = ("Subh Sneh Private ITI · 126/28 S Block, Govind Nagar, Kanpur, Uttar Pradesh 208006 (near Nandlal Chauraha) · "
          "Phone 8840315353 · WhatsApp 6388880489 · subhsnehiti@gmail.com · Monday to Saturday, 10:00 AM to 5:30 PM · "
          "NCVT MIS ITI code PU09002115 · UP SCVT ITI code 2728")

SKIP = {"script", "style", "svg", "noscript", "iframe", "template", "form", "button", "select", "textarea", "nav", "dialog", "head"}
VOID = {"img", "br", "hr", "input", "meta", "link", "source", "wbr", "area", "col", "embed", "track", "param"}
BLOCK = {"p", "div", "section", "article", "header", "footer", "aside", "main", "figure", "figcaption", "blockquote",
         "details", "dl", "dt", "dd", "address"}
HEAD = {"h1": "# ", "h2": "## ", "h3": "### ", "h4": "#### ", "h5": "##### ", "h6": "###### ", "summary": "### "}
SHOWN = re.compile(r"^(sm|md|lg|xl|2xl):(block|inline|inline-block|flex|inline-flex|grid|table|contents)$")


def hidden(attrs):
    a = dict(attrs)
    if "hidden" in a or a.get("aria-hidden") == "true":
        return True
    cls = (a.get("class") or "").split()
    return "hidden" in cls and not any(SHOWN.match(c) for c in cls)


class MD(HTMLParser):
    def __init__(self, page_url):
        super().__init__(convert_charrefs=True)
        self.url = page_url
        self.stack = []        # open tags: (tag, skipping)
        self.skip = 0          # depth inside skipped elements
        self.out = []          # finished blocks
        self.buf = []          # inline text of the current block
        self.prefix = ""       # heading marker for the current block
        self.lists = []        # [kind, counter, item_started]
        self.links = []        # [href, start index in buf]
        self.table = None      # list of rows while inside <table>
        self.row = None
        self.cell = None
        self.seen_img = set()

    # ---- helpers
    def text(self):
        t = re.sub(r"\s+", " ", "".join(self.buf)).strip()
        t = re.sub(r"(\S) ([?.,!:;)])(?=\s|$)", r"\1\2", t)
        t = re.sub(r"\*\*(\s*)(.*?)(\s*)\*\*", lambda m: m.group(1) + (f"**{m.group(2)}**" if m.group(2) else "") + m.group(3), t)
        return t.strip()

    def flush(self):
        if self.cell is not None:      # inside a table cell: blocks join with a space
            self.buf.append(" ")
            return
        t = self.text()
        self.buf = []
        if not t or t in ("**", "-", "·"):
            self.prefix = ""
            return
        if self.prefix:
            t = self.prefix + t.replace("**", "") if self.prefix.startswith("#") else self.prefix + t
        elif self.lists:
            lst = self.lists[-1]
            pad = "  " * (len(self.lists) - 1)
            if not lst[2]:
                lst[1] += 1
                lst[2] = True
                t = pad + ("- " if lst[0] == "ul" else f"{lst[1]}. ") + t
            else:
                t = pad + "  " + t
        self.out.append(t)
        self.prefix = ""

    # ---- parser callbacks
    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            if self.skip or hidden(attrs):
                return
            a = dict(attrs)
            if tag == "br":
                self.buf.append(" ")
            elif tag == "img" and (self.lists or "/CompanyLogo/" in a.get("src", "")) and a.get("alt", "").strip():
                # photos are left out; company logos and list-item images keep their alt text
                alt = a["alt"].strip()
                if alt not in self.seen_img:
                    self.seen_img.add(alt)
                    self.buf.append(f" {alt} ")
            return
        skipping = bool(self.skip) or tag in SKIP or hidden(attrs)
        self.stack.append((tag, skipping))
        if skipping:
            self.skip += 1
            return
        a = dict(attrs)
        if tag in HEAD:
            self.flush()
            self.prefix = HEAD[tag]
        elif tag in ("ul", "ol"):
            self.flush()
            self.lists.append([tag, 0, False])
        elif tag == "li":
            self.flush()
            if self.lists:
                self.lists[-1][2] = False
        elif tag == "table":
            self.flush()
            self.table = []
        elif tag == "tr" and self.table is not None:
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.cell = True
            self.buf = []
        elif tag in BLOCK:
            self.flush()
        elif tag in ("strong", "b"):
            self.buf.append("**")
        elif tag == "span":
            self.buf.append(" ")
        elif tag == "a":
            self.links.append([a.get("href", ""), len(self.buf)])

    def handle_endtag(self, tag):
        if tag in VOID or not any(t == tag for t, _ in self.stack):
            return
        while self.stack:
            t, skipping = self.stack.pop()
            if skipping:
                self.skip -= 1
            else:
                self.close_tag(t)
            if t == tag:
                break

    def close_tag(self, tag):
        if tag in HEAD or tag in BLOCK or tag == "li":
            self.flush()
            if tag == "li" and self.lists:
                self.lists[-1][2] = False
        elif tag in ("ul", "ol"):
            self.flush()
            if self.lists:
                self.lists.pop()
        elif tag in ("td", "th") and self.row is not None:
            self.row.append(self.text().replace("|", "\\|"))
            self.buf = []
            self.cell = None
        elif tag == "tr" and self.table is not None and self.row is not None:
            if any(self.row):
                self.table.append(self.row)
            self.row = None
        elif tag == "table" and self.table is not None:
            rows, self.table = self.table, None
            if rows:
                n = max(len(r) for r in rows)
                rows = [r + [""] * (n - len(r)) for r in rows]
                lines = ["| " + " | ".join(rows[0]) + " |", "|" + " --- |" * n] + ["| " + " | ".join(r) + " |" for r in rows[1:]]
                self.out.append("\n".join(lines))
        elif tag in ("strong", "b"):
            self.buf.append("**")
        elif tag == "span":
            self.buf.append(" ")
        elif tag == "a" and self.links:
            href, start = self.links.pop()
            label = re.sub(r"\s+", " ", "".join(self.buf[start:])).strip()
            if label and href and not href.startswith(("#", "javascript:")):
                self.buf[start:] = [f"[{label}]({urljoin(self.url, href)})"]

    def handle_data(self, data):
        if not self.skip:
            self.buf.append(data)

    def markdown(self):
        self.flush()
        item = re.compile(r"^\s*(- |\d+\. |  )")
        text, prev = "", None
        for block in self.out:
            if block == prev:          # carousels and marquees repeat items
                continue
            sep = "\n" if prev is not None and item.match(prev) and item.match(block) else "\n\n"
            text += (sep if text else "") + block
            prev = block
        return text


def page_list():
    sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    rels = []
    for loc in re.findall(r"<loc>([^<]+)</loc>", sm):
        rel = loc[len(BASE):] if loc.startswith(BASE) else None
        if rel is None:
            continue
        rel = rel or "index.html"
        if rel.endswith(".html") and os.path.exists(os.path.join(ROOT, rel)):
            rels.append(rel)
    return rels


def convert(rel, src):
    m = re.search(r"(?s)<main\b[^>]*>(.*)</main>", src)
    if m:
        body = m.group(1)
    else:  # the homepage has no <main>: take everything between the header and the footer
        start = src.index("</header>") + len("</header>") if "</header>" in src else src.index("<body")
        body = src[start:src.index("<footer")]
    url = BASE if rel == "index.html" else BASE + rel
    p = MD(url)
    p.feed(body)
    p.close()
    md = p.markdown()
    title = re.search(r"(?s)<title>(.*?)</title>", src)
    desc = re.search(r'<meta name="description" content="([^"]*)"', src)
    h1 = re.search(r"(?m)^# .*$", md)
    if h1:  # start the copy with the page's own heading
        head = [h1.group(0)]
        md = re.sub(r"\n{3,}", "\n\n", md[:h1.start()] + md[h1.end():]).strip()
    else:
        head = ["# " + unescape(title.group(1)).strip()] if title else []
    if desc:
        head.append("> " + unescape(desc.group(1)).strip())
    return "\n\n".join(head + [md, "---", f"Page: {url}  \n{FOOTER}"]) + "\n"


ALT = re.compile(r'\n?<link rel="alternate" type="text/markdown" href="[^"]*">')


def add_alternate(path, rel, src):
    tag = f'<link rel="alternate" type="text/markdown" href="{BASE}{rel}.md">'
    new = ALT.sub("", src)
    new = new.replace('<link rel="canonical"', tag + '\n<link rel="canonical"', 1) if '<link rel="canonical"' in new else new.replace("</head>", tag + "\n</head>", 1)
    if new != src:
        open(path, "w", encoding="utf-8").write(new)


def main():
    made = set()
    for rel in page_list():
        path = os.path.join(ROOT, rel)
        src = open(path, encoding="utf-8").read()
        md = convert(rel, src)
        open(path + ".md", "w", encoding="utf-8").write(md)
        add_alternate(path, rel, src)
        made.add(os.path.abspath(path + ".md"))
    stale = [f for f in glob.glob(os.path.join(ROOT, "*.html.md")) + glob.glob(os.path.join(ROOT, "*", "*.html.md")) if os.path.abspath(f) not in made]
    for f in stale:
        os.remove(f)
    print(f"markdown: {len(made)} pages" + (f", removed {len(stale)} stale copies" if stale else ""))


if __name__ == "__main__":
    main()
