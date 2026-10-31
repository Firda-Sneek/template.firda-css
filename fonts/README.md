# Fonts

Zelf gehost als WOFF2, gesubset op Latijn (Basic Latin, Latin-1, Latin Extended-A, leestekens, euro). Alle OpenType-features zijn behouden.

| Bestand | Bron | Licentie |
|---|---|---|
| `WorkSans-{Light,Regular,Italic,Medium,SemiBold,Bold,BoldItalic}.woff2` | Work Sans v2.010, uit firda-template `assets/fonts/*.ttf` (https://github.com/weiweihuanghuang/Work-Sans) | SIL OFL 1.1, `OFL-WorkSans.txt` |
| `LibertinusSerif-Regular.woff2` | Libertinus v7.051 (https://github.com/alerque/libertinus) | SIL OFL 1.1, `OFL-LibertinusSerif.txt` (Reserved Font Names: "Linux Libertine", "Biolinum", "STIX Fonts"; die namen gebruiken we niet) |

Alleen de Work Sans-gewichten die de huisstijl toestaat (geen Thin, Extra light, Extra bold, Black).
**Larken** (koppen in de huisstijl) is commercieel en staat hier niet; zie de README voor hoe je hem toevoegt met een eigen webfontlicentie.

**Na clonen: `python scripts/fonts.py`** (Windows, macOS en Linux). De `.woff2`-bestanden staan niet in git (binair). Het script:

- downloadt Work Sans v2.010 (TTF's uit de repo, commit `6634e7b`, = tag v2.010) en de release-zip van Libertinus v7.051 (OTF);
- controleert de SHA-256 van elke download;
- maakt met fonttools (`fontTools.subset`) dezelfde Latin-subsets met dezelfde bestandsnamen;
- slaat bestaande bestanden over (idempotent); `--force` (of `FORCE=1`) maakt alles opnieuw.

Vereist: Python 3 met fonttools en brotli (`python -m pip install fonttools brotli`). Ontbreekt er iets, dan stopt het script met een foutmelding.

Subset-instelling (gelijk aan het script):

```sh
U="U+0000-00FF,U+0100-017F,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2190-2193,U+2212,U+2215,U+FEFF,U+FFFD"
pyftsubset WorkSans-Regular.ttf --unicodes="$U" --layout-features='*' --flavor=woff2 --output-file=WorkSans-Regular.woff2
```
