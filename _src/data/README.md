# Build-time data (not uploaded)

- `seats.csv` - seats per trade, written into the admission and trade pages when the site is rebuilt.
  `trade,units,seats,session` - `seats` can be a number or a text such as `Coming soon`.
- `placements_EXAMPLE.csv` - sample rows used only for the local preview in `_src/preview/`.

The data staff update themselves lives in the public `data/` folder (placements, faculty, success stories,
reviews). See `_src/HOW-TO-UPDATE-DATA.md`.

Rebuild:

    python3 _src/build_trades.py .
    python3 _src/build_pages.py .
    npx -y tailwindcss@3.4.17 -c _src/tailwind.config.js -i _src/input.css -o all/site.css --minify
