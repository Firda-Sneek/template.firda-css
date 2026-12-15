# Fonts

Zelf gehost als WOFF2, gesubset op Latijn (Basic Latin, Latin-1, Latin Extended-A, leestekens, euro). Alle OpenType-features zijn behouden.

De `.woff2`-bestanden staan sinds #2 in git. Een clone of het release-asset bevat ze dus direct; `scripts/fonts.py` is alleen nog nodig om de fonts opnieuw te maken.

| Bestand | Bron | Licentie |
|---|---|---|
| `WorkSans-{Light,Regular,Italic,Medium,SemiBold,Bold,BoldItalic}.woff2` | Work Sans v2.010, uit firda-template `assets/fonts/*.ttf` (https://github.com/weiweihuanghuang/Work-Sans) | SIL OFL 1.1, `OFL-WorkSans.txt` |
| `LibertinusSerif-Regular.woff2` | Libertinus v7.051 (https://github.com/alerque/libertinus) | SIL OFL 1.1, `OFL-LibertinusSerif.txt` (Reserved Font Names: "Linux Libertine", "Biolinum", "STIX Fonts"; die namen gebruiken we niet) |

Alleen de Work Sans-gewichten die de huisstijl toestaat (geen Thin, Extra light, Extra bold, Black).
**Larken** (koppen in de huisstijl) is commercieel en staat hier niet; zie de README voor hoe je hem toevoegt met een eigen webfontlicentie.

## Herkomst en controle

Gemaakt op 15 december 2026 met het bestaande `scripts/fonts.py` (fonttools, `--flavor=woff2`). Twee keer draaien met `--force` gaf byte-identieke bestanden. `SHA256SUMS` bevat de SHA-256 van elk WOFF2-bestand; controleer met `cd fonts && sha256sum -c SHA256SUMS`.

| Bestand | Grootte (bytes) | Bron van het origineel |
|---|---|---|
| `WorkSans-Light.woff2` | 45564 | `WorkSans-Light.ttf` |
| `WorkSans-Regular.woff2` | 44108 | `WorkSans-Regular.ttf` |
| `WorkSans-Italic.woff2` | 40536 | `WorkSans-Italic.ttf` |
| `WorkSans-Medium.woff2` | 46680 | `WorkSans-Medium.ttf` |
| `WorkSans-SemiBold.woff2` | 46692 | `WorkSans-SemiBold.ttf` |
| `WorkSans-Bold.woff2` | 46960 | `WorkSans-Bold.ttf` |
| `WorkSans-BoldItalic.woff2` | 43380 | `WorkSans-BoldItalic.ttf` |
| `LibertinusSerif-Regular.woff2` | 54004 | `LibertinusSerif-Regular.otf` |

Bronnen van de originelen (vaste versie, SHA-256 gecontroleerd door `scripts/fonts.py`):

- Work Sans v2.010: `https://raw.githubusercontent.com/weiweihuanghuang/Work-Sans/6634e7b2395e9dba4ac8611c4529968a9719d606/fonts/static/TTF/WorkSans-<gewicht>.ttf` (commit `6634e7b` = tag `v2.010`).
- Libertinus v7.051: `https://github.com/alerque/libertinus/releases/download/v7.051/Libertinus-7.051.zip`, daarin `Libertinus-7.051/static/OTF/LibertinusSerif-Regular.otf`.

## Opnieuw maken

`python scripts/fonts.py --force` (of `mise run fonts`) maakt de bestanden opnieuw uit dezelfde bronnen. Het script:

- downloadt Work Sans v2.010 (TTF's uit de repo, commit `6634e7b`, = tag v2.010) en de release-zip van Libertinus v7.051 (OTF);
- controleert de SHA-256 van elke download;
- maakt met fonttools (`fontTools.subset`) dezelfde Latin-subsets met dezelfde bestandsnamen.

Vereist: Python 3 met fonttools en brotli (`python -m pip install fonttools brotli`). Ontbreekt er iets, dan stopt het script met een foutmelding. Werk daarna `SHA256SUMS` bij.

Subset-instelling (gelijk aan het script):

```sh
U="U+0000-00FF,U+0100-017F,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2190-2193,U+2212,U+2215,U+FEFF,U+FFFD"
pyftsubset WorkSans-Regular.ttf --unicodes="$U" --layout-features='*' --flavor=woff2 --output-file=WorkSans-Regular.woff2
```
