# template.firda-css

CSS-huisstijl voor websites van Firda Sneek. Schrijf gewone semantische HTML zonder classes; met één of twee `<link>`-tags krijgt de pagina de Firda-huisstijl.
Gebaseerd op het Typst-template `firda-template` v0.3.1 uit de bronrepository [template.firda-typst](https://github.com/Firda-Sneek/template.firda-typst) (intern, privé) (`template.typ`, `docs/huisstijl.md`).

Auteur: Sven Imholz · Licentie: MIT (zie [Licenties](#licenties))

## Gebruik

De WOFF2-fonts (Work Sans en Libertinus Serif, SIL OFL) staan in `fonts/` in git. Een clone bevat ze dus direct; `scripts/fonts.py` is alleen nodig om ze opnieuw te maken (zie [`fonts/README.md`](fonts/README.md)).

### Voor een site: release via mise

Een site gebruikt altijd een releaseversie van deze template (Sven, 15 december 2026: "De release versie moet altijd gebruikt worden."). mise haalt het release-asset op met de `github:`-backend, en een mise postinstall-hook kopieert het naar `vendor/` (niet in git). Zie de werkwijze in [Firda-Sneek/.github](https://github.com/Firda-Sneek/.github/blob/1-werkwijze-prive-afhankelijkheden/docs/werkwijze-prive-afhankelijkheden.md) (intern, privé).

Elke release vanaf 0.2.0 heeft het asset `firda-template-css-<versie>.tar.gz` met `css/`, `dist/firda.min.css`, `assets/` (logo), `fonts/` (WOFF2 en OFL-licenties) en de licenties, plus `firda-template-css-<versie>.tar.gz.sha256`.

Eenmalig per pc: `gh auth login` met een account dat de privé-repo's van Firda-Sneek mag lezen, en `mise token github` controleren.

`mise.toml` van de site:

```toml
[tools]
"github:fornwall/rust-script" = "0.36.0"
"github:Firda-Sneek/template.firda-css" = { version = "0.2.0", asset_pattern = "firda-template-css-*.tar.gz" }

[hooks]
postinstall = "rust-script scripts/vendor-releases.rs"
```

Zet de versie volledig neer, zoals `0.2.0`. Niet `latest`, geen prefix en geen bereik. Het referentiescript voor de hook staat in de werkwijze; het kopieert deze template naar `vendor/firda-css/`. Zet `/vendor/` in `.gitignore`.

Daarna `mise install`. De bestanden staan dan in `vendor/firda-css/`:

```html
<link rel="stylesheet" href="vendor/firda-css/dist/firda.min.css">
<img src="vendor/firda-css/assets/firda-logo.svg" alt="Firda, naar de startpagina">
```

De fonts worden geladen via `../fonts/` in de CSS, dus `vendor/firda-css/fonts/` moet naast `css/` en `dist/` blijven staan. Een versie bijwerken: pas de versie in `mise.toml` aan en draai `mise install`.

Deze werkwijze werkt pas als er een release met dit asset is. Release 0.1.0 heeft geen asset.

### Een release voorbereiden

Sven maakt de tag en de release. Vóór elke release moet de versie omhoog: zet de nieuwe versie als bovenste versiekop in `CHANGELOG.md` en werk `dist/firda.min.css` bij als `css/` is gewijzigd. De tag is gelijk aan die versie, met of zonder `v`, bijvoorbeeld `0.2.0` of `v0.2.0`. De assetnaam heeft nooit een `v`. Na het publiceren van de release bouwt de workflow het asset en hangt het aan de release. Is dat niet gebeurd, start de workflow dan handmatig met de tag. Heeft de release het asset al, dan stopt de upload met een fout en wordt het bestaande asset niet overschreven. Verwijder het bestaande asset dan eerst zelf, en start de workflow opnieuw.

### In deze repo

Voor werk aan de template zelf: clone de repo. De mappen `css/`, `fonts/`, `assets/` en eventueel `dist/` staan hieronder relatief aan de repo; gebruik je de release via mise, lees dan `vendor/firda-css/` in plaats daarvan.

**Variant 1: twee link-tags** (basis-CSS en Firda-laag apart; handig als je de Firda-laag wilt aanpassen)

```html
<link rel="stylesheet" href="css/basis.css">
<link rel="stylesheet" href="css/firda.css">
```

**Variant 2: één gebundeld bestand** (`css/basis.css` + `css/firda.css`, geminificeerd)

```html
<link rel="stylesheet" href="dist/firda.min.css">
```

`dist/` en `css/` staan even diep, dus de fonts (`../fonts/`) werken in beide varianten. Bundel opnieuw na een wijziging: `mise run build` of `python scripts/build.py` (lightningcss als die er is, anders gewoon samengevoegd). Het script gebruikt alleen de standaardbibliotheek. De build heeft de fonts niet nodig; ontbreken ze, dan geeft het script een waarschuwing.

Minimale pagina:

```html
<!doctype html>
<html lang="nl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="stylesheet" href="dist/firda.min.css">
  <title>Mijn pagina</title>
</head>
<body>
  <header>
    <a href="/"><img src="assets/firda-logo.svg" alt="Firda, naar de startpagina"></a>
    <nav><ul><li><a href="/" aria-current="page">Start</a></li></ul></nav>
  </header>
  <main>
    <h1>Titel</h1>
    <p>Tekst.</p>
  </main>
  <footer><p>Firda Sneek</p></footer>
</body>
</html>
```

Zie [`demo/index.html`](demo/index.html) voor alle elementen.

## Wat wordt gestyled

| Element | Stijl (bron in het Typst-template) |
|---|---|
| `body > header` | Logo linksboven (eerste `<img>` of `<a><img></a>`) op een jade grijsgroene driehoek met schuine zijde van 60°, zoals `firda-logo-met-driehoek`. `<nav>` rechts; `aria-current` krijgt een gele onderstreping. |
| `h1` | Titel: serif regular, zowat zwart (`title-size` 36pt). |
| `h2` | Hoofdkop: serif regular, zowat zwart (`heading1-size` 24pt). Met `<main data-nummering>` een groot nummer in de accentkleur ervoor, zoals in Typst. |
| `.firda-nr` in `h2`–`h6` | Kopnummer (zoals Typst): `<h2><span class="firda-nr">1</span>Doel</h2>`, `<h3><span class="firda-nr">1.1</span>…</h3>`. Hangt op een breed scherm in de linkermarge, rechts uitgelijnd tegen de tekstkolom; de koptekst lijnt uit met de lopende tekst. `h2`: groot nummer in de accentkleur; `h3`–`h6`: kleur en font van de kop. Op een smal scherm staat het nummer voor de kop. Gebruik dit óf `data-nummering`, niet allebei. |
| `h3`–`h6` | Tussenkopjes: Work Sans semibold in leisteen groen (1,35× en 1,15× de tekst voor h3/h4). |
| `hgroup > p` | Ondertitel: Work Sans light (`firda-subtitel`). |
| `p`, lijsten, `dl` | Work Sans regular, zowat zwart; vierkante bolletjes in de accentkleur. |
| `a` | Leisteen groen en altijd onderstreept. |
| `mark` | Levendig geel met zowat zwart, Work Sans medium (zoals het gele balkje). |
| `blockquote` | Quote: serif in leisteen groen met groot aanhalingsteken (`firda-quote`); `<footer><cite>` als bron. |
| `aside` (in `main`) | Callout: kader met gekleurde rand links, zie data-attributen. |
| `table` | Kopregel jade grijsgroen, `tbody th` (eerste kolom) jade 40% lichter, zebra jade 80% lichter, geen lijnen (`table.fill` in Typst). `<caption>` semibold in de accentkleur. Zet een brede tabel in een `<figure>`: dan scrolt hij horizontaal op smalle schermen. |
| `figure`, `figcaption` | Bijschrift klein, met een jade lijn erboven. |
| `code`, `pre`, `kbd` | Lichte jade achtergrond; codeblok met een leisteen groene rand links. Monospace: systeemfonts (de huisstijl heeft geen monospace). |
| `details`, `summary` | Semibold in de accentkleur, jade lijn eronder, eigen pijltje. |
| Formulieren | Formulieren uit de basis-CSS in Firda-kleuren; knoppen leisteen groen, hoekig (geen border-radius, zoals de vlakken in de huisstijl). |
| `body > footer` | Jade lijn erboven, kleine tekst, en een leisteen groene driehoek rechtsonder (zoals de paginanummer-driehoek). |

## Data-attributen (optioneel)

| Attribuut | Effect |
|---|---|
| `<aside data-type="info">` | Label "Info", rand leisteen groen. |
| `<aside data-type="tip">` | Label "Tip", rand morgendauw blauw, lichtblauwe achtergrond. |
| `<aside data-type="waarschuwing">` | Label "Let op", rand levendig geel, lichtgele achtergrond. |
| `<aside data-type="opdracht">` | Label "Opdracht", rand jade grijsgroen. |
| `<aside data-type="docent">` | Label "Docent – alleen voor docenten", gele achtergrond (zoals `firda-docentblad`). |
| `<aside data-type="…" data-label="Eigen tekst">` | Eigen label in plaats van het standaardlabel. |
| `<p data-type="intro">` | Intro: Work Sans semibold, iets groter (`firda-intro`). |
| `<p data-type="balkje">` | Geel balkje met een schuine zijde van 60° dat doorloopt tot de rechterrand (`firda-balkje`). Eén regel tekst. |
| `<p data-type="getal"><strong>24</strong> leerlevels</p>` | Groot getal met bijschrift (`firda-getal`); meerdere naast elkaar. |
| `<main data-nummering>` | Nummert de `h2`'s met grote cijfers in de accentkleur. |
| `<html data-theme="light">` / `"dark"` | Forceert licht of donker. |

Elk callout-type heeft een tekstlabel; het type blijkt dus niet alleen uit de kleur. Schrijf het label niet nog eens zelf.

## Huisstijl

**Kleuren** (`template.typ`, regels 13–19; als custom properties `--firda-*` in `css/firda.css`):

| Naam | Hex | Gebruik hier |
|---|---|---|
| Leisteen groen | `#3a5757` | Links, tussenkopjes, quotes, knoppen, focusring, driehoek rechtsonder |
| Morgendauw blauw | `#95cdea` | Rand van tip; accent in donkere modus |
| Levendig geel | `#ffcd00` | `mark`, balkje, actieve navigatie, rand van waarschuwing, focusring donker. Nooit als tekstkleur |
| Kei grijs | `#7e9e9b` | Alleen randen/decoratie (2,9:1 op wit, te laag voor tekst) |
| Jade grijsgroen | `#bccec2` | Logodriehoek, tabelkop, lijnen. Nooit als tekstkleur |
| Zowat zwart | `#3c3c3c` | Lopende tekst, titel en hoofdkoppen |

Afgeleid (niet in de huisstijl, wel nodig voor het web): lichtere tinten volgens `color.lighten` uit Typst (`#d7e2da`, `#f2f5f3`, `#dff0f9`, `#fff2bf`, `#ffeb99`), hovertint `#2c4545`, bijschrift `#555555`, invoerrand `#6b8a87` en de donkere modus.

**Lettertypes**

| Rol | Huisstijl | Hier | Waarom |
|---|---|---|---|
| Tekst, tussenkopjes | Work Sans | Work Sans, zelf gehost (OFL), fallback Segoe UI, system-ui, sans-serif | Vrij te gebruiken; dezelfde bestanden als het Typst-template (v2.010). |
| Titel, hoofdkoppen, quotes, grote cijfers | Larken (regular) | Libertinus Serif, zelf gehost (OFL), fallback Constantia, Georgia, serif | Larken is commercieel (licentie per gebruiker) en mag niet in de repo. Libertinus Serif is ook de fallback in het Typst-template, dus web en PDF zien er hetzelfde uit. |

Larken toevoegen met een eigen **webfont**licentie: host het bestand zelf en zet

```css
@font-face { font-family: "Larken"; font-weight: 400; src: url("/fonts/Larken-Regular.woff2") format("woff2"); }
:root { --firda-font-kop: "Larken", var(--firda-font-kop-standaard); }
```

## Donkere modus

Licht is de standaard. Met `prefers-color-scheme: dark` (of `data-theme="dark"`) wordt de achtergrond `#1b2626` (donkere leisteen), tekst `#f2f5f3`, accent morgendauw blauw, en het logo wit. Alle combinaties halen AA (tabel hieronder). Wil je alleen licht, zet dan `<html data-theme="light">`.

## Toegankelijkheid

- Contrast volgens WCAG 2.2 AA: 4,5:1 voor tekst, 3:1 voor UI-onderdelen en focus. Uitgerekend met `python3 scripts/contrast.py` (formule uit WCAG 2.2, relatieve luminantie); het script geeft exitcode 1 als een paar niet haalt.
- Links zijn altijd onderstreept; de actieve navigatielink heeft een onderstreping; callouts hebben een tekstlabel. Informatie hangt dus nooit alleen aan kleur.
- Zichtbare focus: ring van 3px (leisteen groen, in donker levendig geel) met 2px afstand op links, knoppen, velden en `summary`.
- `prefers-reduced-motion: reduce` zet transities en animaties uit.
- Decoratie (driehoeken, aanhalingsteken) is CSS-only en wordt niet voorgelezen.

| Thema | Wat | Voorgrond | Achtergrond | Ratio | Eis | AA |
|---|---|---|---|---|---|---|
| licht | Lopende tekst, h1, h2 (zowat zwart op wit) | `#3c3c3c` | `#ffffff` | 11.03:1 | 4.5:1 | ja |
| licht | Link, h3-h6, quote (leisteen groen op wit) | `#3a5757` | `#ffffff` | 7.83:1 | 4.5:1 | ja |
| licht | Link hover | `#2c4545` | `#ffffff` | 10.27:1 | 4.5:1 | ja |
| licht | Bijschrift, footer, placeholder | `#555555` | `#ffffff` | 7.46:1 | 4.5:1 | ja |
| licht | Tabel: kopregel (jade grijsgroen) | `#3c3c3c` | `#bccec2` | 6.70:1 | 4.5:1 | ja |
| licht | Tabel: eerste kolom (jade 40% lichter) | `#3c3c3c` | `#d7e2da` | 8.29:1 | 4.5:1 | ja |
| licht | Tabel: zebra, code, callout (jade 80% lichter) | `#3c3c3c` | `#f2f5f3` | 10.05:1 | 4.5:1 | ja |
| licht | Link/label op zebra/callout | `#3a5757` | `#f2f5f3` | 7.14:1 | 4.5:1 | ja |
| licht | Tekst in tip (morgendauw 70% lichter) | `#3c3c3c` | `#dff0f9` | 9.44:1 | 4.5:1 | ja |
| licht | Label in tip | `#3a5757` | `#dff0f9` | 6.70:1 | 4.5:1 | ja |
| licht | Tekst in waarschuwing (geel 75% lichter) | `#3c3c3c` | `#fff2bf` | 9.83:1 | 4.5:1 | ja |
| licht | Label in waarschuwing | `#3a5757` | `#fff2bf` | 6.98:1 | 4.5:1 | ja |
| licht | Tekst in docent (geel 60% lichter) | `#3c3c3c` | `#ffeb99` | 9.24:1 | 4.5:1 | ja |
| licht | Label in docent | `#3a5757` | `#ffeb99` | 6.56:1 | 4.5:1 | ja |
| licht | mark en geel balkje (zowat zwart op levendig geel) | `#3c3c3c` | `#ffcd00` | 7.35:1 | 4.5:1 | ja |
| licht | Knop (wit op leisteen groen) | `#ffffff` | `#3a5757` | 7.83:1 | 4.5:1 | ja |
| licht | Knop hover | `#ffffff` | `#2c4545` | 10.27:1 | 4.5:1 | ja |
| licht | Reset-knop, kbd (wit op zowat zwart) | `#ffffff` | `#3c3c3c` | 11.03:1 | 4.5:1 | ja |
| licht | Rand invoerveld (UI) | `#6b8a87` | `#ffffff` | 3.74:1 | 3.0:1 | ja |
| licht | Focusring (leisteen groen) | `#3a5757` | `#ffffff` | 7.83:1 | 3.0:1 | ja |
| donker | Lopende tekst, h1, h2 | `#f2f5f3` | `#1b2626` | 14.15:1 | 4.5:1 | ja |
| donker | Link, h3-h6, quote (morgendauw blauw) | `#95cdea` | `#1b2626` | 9.02:1 | 4.5:1 | ja |
| donker | Link hover | `#c4e4f4` | `#1b2626` | 11.65:1 | 4.5:1 | ja |
| donker | Bijschrift, footer, placeholder | `#c9d6d0` | `#1b2626` | 10.37:1 | 4.5:1 | ja |
| donker | Tabel: kopregel (wit op leisteen groen) | `#ffffff` | `#3a5757` | 7.83:1 | 4.5:1 | ja |
| donker | Tabel: eerste kolom | `#f2f5f3` | `#2a3b3b` | 10.70:1 | 4.5:1 | ja |
| donker | Tabel: zebra | `#f2f5f3` | `#223030` | 12.48:1 | 4.5:1 | ja |
| donker | Code, callout | `#f2f5f3` | `#243232` | 12.13:1 | 4.5:1 | ja |
| donker | Label/link in callout | `#95cdea` | `#243232` | 7.73:1 | 4.5:1 | ja |
| donker | Tekst in tip | `#f2f5f3` | `#1f3540` | 11.65:1 | 4.5:1 | ja |
| donker | Label in tip | `#95cdea` | `#1f3540` | 7.43:1 | 4.5:1 | ja |
| donker | Tekst in waarschuwing/docent | `#f2f5f3` | `#3a3320` | 11.43:1 | 4.5:1 | ja |
| donker | Label in waarschuwing/docent | `#95cdea` | `#3a3320` | 7.29:1 | 4.5:1 | ja |
| donker | mark en geel balkje | `#3c3c3c` | `#ffcd00` | 7.35:1 | 4.5:1 | ja |
| donker | Knop (donker op morgendauw blauw) | `#1b2626` | `#95cdea` | 9.02:1 | 4.5:1 | ja |
| donker | Reset-knop, kbd | `#1b2626` | `#f2f5f3` | 14.15:1 | 4.5:1 | ja |
| donker | Tekst in invoerveld | `#f2f5f3` | `#1f2c2c` | 13.15:1 | 4.5:1 | ja |
| donker | Rand invoerveld (kei grijs, UI) | `#7e9e9b` | `#1f2c2c` | 4.98:1 | 3.0:1 | ja |
| donker | Focusring (levendig geel) | `#ffcd00` | `#1b2626` | 10.34:1 | 3.0:1 | ja |
| ter info | Kei grijs op wit (niet voor tekst gebruikt) | `#7e9e9b` | `#ffffff` | 2.90:1 | – | n.v.t. |
| ter info | Morgendauw blauw op wit (niet voor tekst gebruikt) | `#95cdea` | `#ffffff` | 1.72:1 | – | n.v.t. |
| ter info | Levendig geel op wit (niet voor tekst gebruikt) | `#ffcd00` | `#ffffff` | 1.50:1 | – | n.v.t. |

## Bestanden

```
css/basis.css                       Firda basis-CSS, afgeleid van Pico CSS v2.1.1 classless (MIT)
css/firda.css                       Firda-laag (custom properties + semantische regels)
dist/firda.min.css                  basis.css + firda.css gebundeld (mise run build)
LICENSES/pico-MIT.txt               Originele MIT-licentie van Pico CSS
fonts/                              WOFF2-fonts (in git), SHA256SUMS, OFL-licenties en README
assets/firda-logo.svg               Firda-logo (groen, RGB)
demo/index.html                     Demo in puur semantische HTML
scripts/build.py                    Bundelen (lightningcss of samenvoegen)
mise.toml                           mise: Python en uv, tasks build, fonts, contrast
scripts/fonts.py                    Fonts opnieuw downloaden en subsetten
CHANGELOG.md                        Versies; de bovenste versie is de versie van de release
.github/workflows/release-asset.yml Release-asset bouwen en aan de release hangen
scripts/contrast.py                 Contrasttabel
scripts/screenshots.mjs             Screenshots (Playwright + Chrome/Chromium)
screenshots/                        Niet in git; lokaal maken, zie hieronder
```

## Screenshots

Screenshots staan niet in git. Maak ze lokaal met Playwright en Chrome/Chromium:

```sh
npm install playwright-core            # of: playwright
CHROME=/usr/bin/google-chrome node scripts/screenshots.mjs
```

Dat geeft `screenshots/demo-{licht,donker}-{breed,smal}.png` (1280px en 390px, hele pagina).

## Herkomst en onderhoud

`css/basis.css` is afgeleid van **Pico CSS v2.1.1** (`css/pico.classless.css`, de niet-geminificeerde classless-versie uit tag `v2.1.1` van https://github.com/picocss/pico). Pico is sinds 4 oktober 2026 gearchiveerd en wordt niet meer onderhouden (https://picocss.com/docs/maintenance); v2.1.1 is de laatste versie. Daarom staat de code sinds 27-10-2026 in eigen beheer.

**Bron**

| Bestand | SHA-256 |
|---|---|
| `pico.classless.css` (bron van `css/basis.css`, 79.697 bytes, 2.458 regels) | `76994d55389adc669e0d975a31e33041e81fde36d7d56ad912f3731b222cbdfb` |
| `pico.classless.min.css` (tot nu toe in `vendor/pico/`) | `61207a40ffc02a42d1e50143651c121beab70ed413c934c1ff84fa263ba436b0` |
| `LICENSE.md` (= `LICENSES/pico-MIT.txt`) | `afaff063e044233f917b7807dccab022f09dca474f92b642846bee4850655bbf` |

De tag en het npm-pakket `@picocss/pico@2.1.1` zijn identiek; de geminificeerde versie is gelijk aan het bestand dat eerder in `vendor/pico/` stond.

**Opgeschoond** (79.697 → 63.734 bytes, 2.458 → 2.023 regels, inclusief de nieuwe kop):

1. Tooltip (`[data-tooltip]`, de bijbehorende keyframes en `--pico-tooltip-*`): verwijderd, hoort niet bij de huisstijl.
2. 230 declaraties die `css/firda.css` altijd overschrijft (zelfde eigenschap, selector minstens zo breed en specifiek, zelfde of bredere media query; niet in `@media print`):
   - `:root`: lettertype, regelhoogte, fontgrootte (ook de vijf breakpoints), `border-radius`, `outline-width`, `spacing`, `typography-spacing-vertical`, `icon-chevron`;
   - thema's: de kleurvariabelen die `firda.css` per thema zet (licht 59, donker via media query 60, `[data-theme=dark]` 45 van de 97);
   - koppen: `font-weight`, `font-family`, fontgrootte, regelhoogte en `typography-spacing-top` per kop; `hgroup`;
   - elementregels: `body > header/main/footer` (max-width), `b`/`strong`, `ul li`, `mark`, `blockquote` en de `footer` erin, focus van links, `th`/`td`/`tfoot`, `img`, `pre`/`code`/`kbd`/`samp`, `figure`/`figcaption`, `hr`, `label`/`legend`, `details`/`summary`.
3. Lege regels en lege `@media`-blokken die daardoor overbleven.

Bewust gehouden: alles wat semantische HTML kan raken, ook als de demo het niet gebruikt (`aria-busy`, `dialog`, `progress`, alle `input`-typen, `role="group"`/`"search"`, `article` als kaart, `nav`, RTL, vendor-prefixen).

**Controle**

- Computed style van elk element en pseudo-element (demo en een testpagina met alle elementen; licht/donker, `data-theme`, zes breedtes, focus en hover): gelijk aan de ongewijzigde Pico, behalve de tooltip en de verwijderde `--pico-tooltip-*`-variabelen.
- Screenshots (licht/donker × 390/1280 px): pixel voor pixel gelijk aan die met de oude `vendor/`-versie. Het enige verschil is de eerste regel van het codevoorbeeld in de demo, waar nu `css/basis.css` staat.

**Onderhoud**

Wijzigingen aan de basis doe je in `css/basis.css` zelf; er is geen upstream meer om bij te werken. Houd de kop van het bestand en `LICENSES/pico-MIT.txt` intact (MIT-voorwaarde). De naam en het logo van Pico vallen niet onder de MIT-licentie; daarom heet het hier "Firda basis-CSS". Draai na elke wijziging `mise run build` en vergelijk de screenshots.

## Openstaande punten

- De variabelen heten nog `--pico-*`. Later kan dat `--firda-basis-*` worden (in `css/basis.css` en `css/firda.css` tegelijk).
- In shadow DOM (`:host`) zet alleen `basis.css` de waarden; `firda.css` heeft geen `:host`-regels. Daar zie je dus niet overal de Firda-waarden.
- `lightningcss` staat niet in de repo; zonder lightningcss bundelt `scripts/build.py` de bestanden alleen samen (niet geminificeerd).
- `scripts/screenshots.mjs` is nog een Node-script: eventueel omzetten naar Python (Playwright for Python).

## Licenties

- Code in deze repo (`css/`, `scripts/`, `demo/`, `dist/` voor zover eigen code): **MIT**, © 2026 Sven Imholz. Zelfde licentie als firda-template (`license = "MIT"` in `typst.toml`).
- `css/basis.css`: afgeleid van Pico CSS v2.1.1, MIT, © 2019-2024 Pico. De originele licentietekst staat in [`LICENSES/pico-MIT.txt`](LICENSES/pico-MIT.txt).
- Work Sans en Libertinus Serif: SIL Open Font License 1.1 (`fonts/OFL-*.txt`).
- Firda-logo: eigendom van Firda, niet onder MIT (`assets/README.md`).
