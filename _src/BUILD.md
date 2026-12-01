# Rebuilding the site (developer notes)

Run from the site folder, in this order:

```
python3 -I _src/build_trades.py .      # fitter, electrician, sewing (English)
python3 -I _src/build_pages.py .       # inner pages, galleries, placement record
python3 -I _src/build_extra.py .       # Hindi trade pages, career guides, downloads, results, fee-payment pages
python3 -I _src/home_sections.py .     # homepage body between <!-- home:start --> and <!-- home:end -->
python3 -I _src/make_prospectus.py .   # only when prospectus content changes: downloads/subh-sneh-iti-prospectus-2027-28.pdf
npx -y tailwindcss@3.4.17 -c _src/tailwind.config.js -i _src/input.css -o all/site.css --minify
python3 -I _src/make_sitemap.py .      # LAST: sitemap.xml with accurate <lastmod> (hashes in _src/data/sitemap-state.json)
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
- Link-preview images: builders make JPEG copies of page photos in `image/og/` automatically (WhatsApp does not show WebP/AVIF reliably).
- Promotion steps outside the website (Search Console, Bing, Business Profile, directories): `_src/SEO-PROMOTION-KIT.md`.

## Upload zip

From the site folder (leaves out the build files, git history and macOS files):

```
zip -qr -X ../subhsnehiti-upload.zip . -x "_src/*" -x ".git/*" -x ".gitignore" -x "README.md" -x "*.DS_Store" -x "*/__pycache__/*"
```

## Git

The project is on GitHub: https://github.com/Aman0525/Subh-Sneh-ITI-Frontend (branch `main`).
