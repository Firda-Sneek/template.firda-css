#!/bin/sh
# Bundelt de basis-CSS (css/basis.css) en de Firda-laag (css/firda.css) tot dist/firda.min.css.
# Met lightningcss (als die er is) wordt het geminificeerd; anders gewoon cat.
# Gebruik: sh scripts/build.sh      Auteur: Sven Imholz
set -eu
cd "$(dirname "$0")/.."
mkdir -p dist
tmp="dist/.firda.bundle.css"
cat css/basis.css > "$tmp"
printf '\n' >> "$tmp"
cat css/firda.css >> "$tmp"

if command -v lightningcss >/dev/null 2>&1; then
  LCSS="lightningcss"
elif [ -x node_modules/.bin/lightningcss ]; then
  LCSS="node_modules/.bin/lightningcss"
else
  LCSS=""
fi

if [ -n "$LCSS" ]; then
  # Geen --targets: geen prefixes of fallbacks toevoegen, alleen minificeren.
  "$LCSS" --minify "$tmp" -o dist/firda.min.css
  echo "dist/firda.min.css gebouwd met $($LCSS --version)"
else
  mv "$tmp" dist/firda.min.css
  echo "dist/firda.min.css gebouwd met cat (lightningcss niet gevonden, niet geminificeerd)"
fi
rm -f "$tmp"
# Licentiekoppen terugzetten (minificeren haalt /*! ... */ weg)
kop="/*! template.firda-css (MIT, Sven Imholz) | bevat Firda basis-CSS, afgeleid van Pico CSS v2.1.1 (MIT, (c) Pico, zie LICENSES/pico-MIT.txt) | fonts: Work Sans, Libertinus Serif (SIL OFL 1.1) */"
{ printf '@charset "UTF-8";\n%s\n' "$kop"; cat dist/firda.min.css; } > "$tmp" && mv "$tmp" dist/firda.min.css
# fonts staan in ../fonts/, net als vanuit css/: de url()'s kloppen voor beide.
wc -c dist/firda.min.css
if ! ls fonts/*.woff2 >/dev/null 2>&1; then
  echo "Let op: fonts/*.woff2 ontbreken. De bundel is gemaakt, maar draai python scripts/fonts.py voor de lettertypes." >&2
fi
