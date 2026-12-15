# Changelog

Versies van template.firda-css. Tag elke versie als `<versie>` of `v<versie>`, gelijk aan de bovenste versie in dit bestand. De release-workflow controleert dat.

## 0.2.0 (nog niet uitgebracht)

- **Release-asset:** de workflow `.github/workflows/release-asset.yml` bouwt bij een release het asset `firda-template-css-<versie>.tar.gz` met `css/`, `dist/firda.min.css`, `assets/`, `fonts/` en de licenties, plus een SHA-256-bestand (#2).
- **Fonts in git:** de WOFF2-fonts (Work Sans en Libertinus Serif, SIL OFL) staan in `fonts/`, met `fonts/SHA256SUMS`. `scripts/fonts.py` is alleen nog nodig om ze opnieuw te maken.
- **Gebruik via mise:** de README beschrijft hoe een site de release vastzet met mise `github:` en de postinstall-hook naar `vendor/` kopieert.

## Wijzigingen sinds 0.1.0

- **Kopnummers in de marge (`.firda-nr`):** het kopnummer in `h2`–`h6` hangt op een breed scherm in de linkermarge.
- **Fonts maken met Python:** `scripts/fonts.sh` is vervangen door `scripts/fonts.py`.
- **Build met Python:** `build.sh` is vervangen door `scripts/build.py`; mise-tasks `build`, `fonts` en `contrast`.
- Repositoryverwijzingen bijgewerkt na de hernoeming; de privé-link naar template.firda-typst is als intern gemarkeerd.

## 0.1.0 (2026-10-27)

- Eerste versie: Firda-huisstijl als classless CSS-laag op Pico CSS v2.1.1, in eigen beheer als `css/basis.css`. Demo, fontlicenties, contrastscript en logo. Release zonder assets.
