#!/bin/sh
# Downloadt Work Sans v2.010 en Libertinus Serif v7.051 van de officiële
# GitHub-bronnen, controleert SHA-256 en maakt Latin-subsets als WOFF2 in fonts/.
# Idempotent: bestaande woff2-bestanden worden overgeslagen (FORCE=1 maakt alles opnieuw).
# Vereist: curl, sha256sum (of shasum), python3 met fonttools en brotli
#   (pip install fonttools brotli).
# Gebruik: sh scripts/fonts.sh      Auteur: Sven Imholz
set -eu
cd "$(dirname "$0")/.."
FORCE="${FORCE:-0}"

# Work Sans v2.010: tag v2.010 = commit 6634e7b2395e9dba4ac8611c4529968a9719d606
WS_URL="https://raw.githubusercontent.com/weiweihuanghuang/Work-Sans/6634e7b2395e9dba4ac8611c4529968a9719d606/fonts/static/TTF"
# Libertinus v7.051: release-zip
LIB_URL="https://github.com/alerque/libertinus/releases/download/v7.051/Libertinus-7.051.zip"
LIB_SHA="4d9be29b5cb380c35af8ba967abcc752ad1e07be1f738a9789c33e0dd7478c92"
LIB_OTF="Libertinus-7.051/static/OTF/LibertinusSerif-Regular.otf"  # OTF: bevat GSUB (ligaturen)

# Latin, Latin-1, Latin Extended-A, leestekens, euro
UNICODES="U+0000-00FF,U+0100-017F,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2190-2193,U+2212,U+2215,U+FEFF,U+FFFD"

fout() { echo "fonts.sh: FOUT: $*" >&2; exit 1; }

command -v curl >/dev/null 2>&1 || fout "curl ontbreekt."
command -v python3 >/dev/null 2>&1 || fout "python3 ontbreekt."
python3 -c "import fontTools.subset" 2>/dev/null \
  || fout "fonttools (pyftsubset) ontbreekt. Installeer met: pip install fonttools brotli"
python3 -c "import brotli" 2>/dev/null \
  || fout "brotli ontbreekt (nodig voor WOFF2). Installeer met: pip install brotli"
if command -v sha256sum >/dev/null 2>&1; then SHA="sha256sum"
elif command -v shasum >/dev/null 2>&1; then SHA="shasum -a 256"
else fout "sha256sum of shasum ontbreekt."; fi

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT INT TERM
mkdir -p fonts

controleer() { # bestand verwachte-hash
  echo "$2  $1" | $SHA -c - >/dev/null 2>&1 \
    || fout "SHA-256 klopt niet voor $(basename "$1") (verwacht $2)."
}

subset() { # bron.ttf doel.woff2
  python3 -m fontTools.subset "$1" --unicodes="$UNICODES" --layout-features='*' \
    --flavor=woff2 --output-file="$2.tmp"
  mv "$2.tmp" "$2"
  echo "gemaakt: $2"
}

# naam sha256 (TTF's van Work Sans v2.010)
while read -r naam hash; do
  doel="fonts/WorkSans-$naam.woff2"
  if [ -f "$doel" ] && [ "$FORCE" != 1 ]; then echo "bestaat al: $doel"; continue; fi
  curl -fsSL "$WS_URL/WorkSans-$naam.ttf" -o "$TMP/WorkSans-$naam.ttf" \
    || fout "download mislukt: $WS_URL/WorkSans-$naam.ttf"
  controleer "$TMP/WorkSans-$naam.ttf" "$hash"
  subset "$TMP/WorkSans-$naam.ttf" "$doel"
done <<LIJST
Light 16d4241f82605d7a104e49ace6b11c07c1ed4e5b70bbdc6cd88311a3152665eb
Regular 22e7f1607ebc29d03be61d893ec47dde307847eaf60fbec260e286695001982a
Italic 8fcbc2499374a09594ff28ed488852191f3451ec2ef430d421ec327b3d6c15e8
Medium 3c5ae1ef9260a0c1cdf1f59841f28620c40826f6ca3bd4c71516997c29fec7dc
SemiBold 399b8be04df8e5c531cc1cf490d9d4d781299440e086d61097db5175e2c71321
Bold e5c36b1191be27046270da352f231fc342ad4333cfb2967f393e00d18c274cdc
BoldItalic 8f7b9e47221fab81026d48d1d746f3e8cbad4b045524c09645d052efd181ca19
LIJST

doel="fonts/LibertinusSerif-Regular.woff2"
if [ -f "$doel" ] && [ "$FORCE" != 1 ]; then
  echo "bestaat al: $doel"
else
  curl -fsSL "$LIB_URL" -o "$TMP/libertinus.zip" || fout "download mislukt: $LIB_URL"
  controleer "$TMP/libertinus.zip" "$LIB_SHA"
  python3 -c "import sys,zipfile; open(sys.argv[3],'wb').write(zipfile.ZipFile(sys.argv[1]).read(sys.argv[2]))" \
    "$TMP/libertinus.zip" "$LIB_OTF" "$TMP/LibertinusSerif-Regular.otf"
  subset "$TMP/LibertinusSerif-Regular.otf" "$doel"
fi
echo "Klaar: fonts staan in fonts/."
