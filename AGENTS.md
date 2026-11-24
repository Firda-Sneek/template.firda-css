# AGENTS.md

Korte instructie voor AI-codeeragents in deze repository.

Classless CSS-huisstijl voor websites van Firda Sneek, gebaseerd op het Typst-template. Schrijf semantische HTML zonder classes; één of twee `<link>`-tags geven de pagina de huisstijl.

## Commando's

Installeer tools met `mise install` (Python en uv).

| Task | Wat het doet |
| --- | --- |
| `mise run fonts` | Downloadt en subset de fonts naar `fonts/` (`uv run --script scripts/fonts.py`) |
| `mise run build` | Bundelt `css/` tot `dist/firda.min.css` (`python scripts/build.py`) |
| `mise run contrast` | Contrasttabel, WCAG 2.2 AA (`python scripts/contrast.py`) |

Na het clonen eerst `mise run fonts`: `fonts/*.woff2` staan niet in git. `mise run build` heeft de fonts niet hard nodig, maar waarschuwt als ze ontbreken.

Hulpscripts zijn Python. Nieuwe scripts: PEP 723 en `uv run --script`. `scripts/screenshots.mjs` is een bestaand Node-hulpscript voor screenshots; laat dat zo, maar voeg geen tweede scriptstijl toe zonder reden.

## Structuur

- `css/basis.css` en `css/firda.css`: bron-CSS.
- `dist/firda.min.css`: gebundelde, geminificeerde variant.
- `fonts/`: gegenereerde woff2-subsets (gitignored).
- `assets/`: logo en overige assets.
- `demo/`: overzichtspagina van de elementen.
- `scripts/`: `fonts.py`, `build.py`, `contrast.py`, `screenshots.mjs`.

## Conventies

- Geen CDN en geen `vendor/`-map: CSS hoort in deze repo.
- `dist/` en `css/` staan even diep, zodat `../fonts/` in beide varianten werkt.
- Documentatie in Typst als je nieuwe docs toevoegt; de README mag Markdown blijven.
- Houd de classless aanpak: geen nieuwe verplichte classes, behalve bestaande hooks zoals `.firda-nr`.
- Repo-namen volgen `prefix.kebab-case`.

## Niet aanraken

- Gegenereerde of lokale bestanden: `fonts/*.woff2`, `screenshots/*.png`, `node_modules/`, `dist/.firda.bundle.css`.
- `dist/firda.min.css` wél bijwerken (en committen) als je de bron-CSS wijzigt, via `mise run build`.
- Echte leerlinggegevens: nooit in demo's, testdata of screenshots. Alleen fictieve gegevens.
- Nooit naar Eduarte schrijven.
- Geen wachtwoorden, tokens of codes in de chat of in de repo.
- Geen tags of releases maken; dat doet Sven.
- Niets openbaar maken zonder expliciete ok van Sven (deze repo is privé).

## Pull requests

- Branch vanaf `master`.
- Commits: `Refs #n` (nooit `Closes` of `Fixes`), en altijd `Signed-off-by` (`git commit -s`).
- GitHub-werk van Grok Bot loopt via het account **Imbotz**, zodat Sven als controleur kan goedkeuren.
- Review en merge door Sven of een docent. Nooit zelf mergen.
