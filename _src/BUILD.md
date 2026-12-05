# Rebuilding the site (developer notes)

Run from the site folder, in this order:

```
python3 -I _src/build_trades.py .      # fitter, electrician, sewing (English)
python3 -I _src/build_pages.py .       # inner pages, galleries, placement record
python3 -I _src/build_extra.py .       # Hindi trade pages, career guides, downloads, results, fee-payment pages
python3 -I _src/home_sections.py .     # homepage body between <!-- home:start --> and <!-- home:end -->
python3 -I _src/make_prospectus.py .   # only when prospectus content changes: downloads/subh-sneh-iti-prospectus-2027-28.pdf
npx -y tailwindcss@3.4.17 -c _src/tailwind.config.js -i _src/input.css -o all/site.css --minify
python3 -I _src/make_sitemap.py .      # sitemap.xml with accurate <lastmod> (hashes in _src/data/sitemap-state.json)
python3 -I _src/make_markdown.py .     # Markdown copies (page.html.md) for AI agents, from the pages in sitemap.xml
python3 -I _src/make_mcp.py .          # LAST: data and server card for the MCP server (mcp.php)
```

After uploading: `python3 -I _src/indexnow.py .` sends the pages changed today to Bing/IndexNow (`--all` sends every page).

- `index.html` is edited by hand for the header, hero slider and footer (copied into every generated page). The homepage body is built by `_src/home_sections.py`: edit trades, facilities, events (`HOME_EVENTS`), admission steps and FAQ there. The success-stories and leadership sections, the callback form and the company logos are kept from index.html.
- After changing CSS, bump `CSS_VERSION` in `_src/sitekit.py` and the `site.css?v=` in `index.html` together.
- Payment details (amounts, UPI IDs, QR images, bank details, form links) live in `PAYMENTS` in `_src/build_extra.py`.
- Admission enquiry form: `admission-enquiry.html` is built by `enquiry_page()` in `_src/build_extra.py`; the homepage callback `<form>` is hand-written in `index.html`. Both run `all/forms.js` (when it changes, bump `FORMS_JS` in `_src/sitekit.py` and the `forms.js?v=` in `index.html`). Enquiries are saved to a Google Sheet by the Apps Script in `_src/forms/apps-script/Code.gs`: follow `_src/forms/SETUP.md`, then paste the web app URL into `ENDPOINT` in `all/forms.js`. Until then the forms send the details on WhatsApp. Trade pages link with `?trade=fitter` (etc.) to tick the trade.
- Never upload the `_src` folder (the server blocks it anyway).
- Staff-editable data (no rebuild needed): see `HOW-TO-UPDATE-DATA.md`.
- Shared structured data (organisation, website, courses) lives in `_src/sitekit.py` (ORG_SCHEMA, WEBSITE_SCHEMA, course_schema). Update facts there.
- `llms.txt` (site root) is a hand-written summary for AI crawlers: update it when trades, seats, dates or contact details change.
- Markdown for AI agents: `make_markdown.py` writes `fitter.html.md` (etc.) next to each indexable page. `.htaccess` (rule 2b) serves that copy at the normal address when a client sends `Accept: text/markdown`; browsers never send it, and every `.md` file is `noindex`. Never edit the `.md` files by hand.
- MCP server for AI agents: `mcp.php` (site root, PHP 7.4+) answers at https://subhsnehiti.com/mcp. It is read-only: five tools (`get_institute_info`, `list_trades`, `get_admission_info`, `search_faq`, `get_latest_notices`) that read `mcp-data.json` and `data/notices.csv`, so staff notice updates show up immediately. It speaks MCP 2026-07-28 (stateless, `server/discover`) and the older `initialize`-based versions 2025-03-26 to 2025-11-25. `make_mcp.py` rebuilds `mcp-data.json` from the finished pages (`llms.txt` facts, Course data, `_src/data/seats.csv`, every FAQ) and writes the Server Card (`.well-known/mcp/server-card.json`, also served at `/mcp/server-card`) and `.well-known/ai-catalog.json`. When you change the tools or how the server behaves, raise `SERVER_VERSION` in `mcp.php` and run `make_mcp.py`. Test it with `_src/mcp-test/mcp_test.py` (43 checks; the file says how to run it locally with `php -S` or against the live site).
- Legal pages: `privacy.html` and `terms.html` are built by `privacy_page()` / `terms_page()` in `_src/build_extra.py` (`PRIVACY`, `TERMS`). Update the privacy policy whenever the form starts collecting something new or a new third-party service (analytics, chat widget) is added.
- Link-preview images: builders make JPEG copies of page photos in `image/og/` automatically (WhatsApp does not show WebP/AVIF reliably).
- Promotion steps outside the website (Search Console, Bing, Business Profile, directories): `_src/SEO-PROMOTION-KIT.md`.

## Upload zip

From the site folder (leaves out the build files, git history and macOS files):

```
zip -qr -X ../subhsnehiti-upload.zip . -x "_src/*" -x ".git/*" -x ".gitignore" -x "README.md" -x "*.DS_Store" -x "*/__pycache__/*" -x "data/" -x "data/*"
```

`data/` is left out because staff edit those CSV files on the server; upload it only the first time (or when a file is added).

## Git

The project is on GitHub: https://github.com/Aman0525/Subh-Sneh-ITI-Frontend (branch `main`).
