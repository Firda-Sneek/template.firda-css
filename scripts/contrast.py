#!/usr/bin/env python3
"""Rekent de WCAG 2.2-contrastratio's uit voor de kleurparen in css/firda.css.
Gebruik: python3 scripts/contrast.py  (print een Markdown-tabel voor de README)
Auteur: Sven Imholz
"""

def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def luminantie(hexkleur):
    h = hexkleur.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)

def ratio(a, b):
    hoog, laag = sorted((luminantie(a), luminantie(b)), reverse=True)
    return (hoog + 0.05) / (laag + 0.05)

# (thema, wat, voorgrond, achtergrond, eis) – eis 4.5 = tekst, 3.0 = UI-onderdeel/focus
PAREN = [
    ("licht", "Lopende tekst, h1, h2 (zowat zwart op wit)", "#3c3c3c", "#ffffff", 4.5),
    ("licht", "Link, h3-h6, quote (leisteen groen op wit)", "#3a5757", "#ffffff", 4.5),
    ("licht", "Link hover", "#2c4545", "#ffffff", 4.5),
    ("licht", "Bijschrift, footer, placeholder", "#555555", "#ffffff", 4.5),
    ("licht", "Tabel: kopregel (jade grijsgroen)", "#3c3c3c", "#bccec2", 4.5),
    ("licht", "Tabel: eerste kolom (jade 40% lichter)", "#3c3c3c", "#d7e2da", 4.5),
    ("licht", "Tabel: zebra, code, callout (jade 80% lichter)", "#3c3c3c", "#f2f5f3", 4.5),
    ("licht", "Link/label op zebra/callout", "#3a5757", "#f2f5f3", 4.5),
    ("licht", "Tekst in tip (morgendauw 70% lichter)", "#3c3c3c", "#dff0f9", 4.5),
    ("licht", "Label in tip", "#3a5757", "#dff0f9", 4.5),
    ("licht", "Tekst in waarschuwing (geel 75% lichter)", "#3c3c3c", "#fff2bf", 4.5),
    ("licht", "Label in waarschuwing", "#3a5757", "#fff2bf", 4.5),
    ("licht", "Tekst in docent (geel 60% lichter)", "#3c3c3c", "#ffeb99", 4.5),
    ("licht", "Label in docent", "#3a5757", "#ffeb99", 4.5),
    ("licht", "mark en geel balkje (zowat zwart op levendig geel)", "#3c3c3c", "#ffcd00", 4.5),
    ("licht", "Knop (wit op leisteen groen)", "#ffffff", "#3a5757", 4.5),
    ("licht", "Knop hover", "#ffffff", "#2c4545", 4.5),
    ("licht", "Reset-knop, kbd (wit op zowat zwart)", "#ffffff", "#3c3c3c", 4.5),
    ("licht", "Rand invoerveld (UI)", "#6b8a87", "#ffffff", 3.0),
    ("licht", "Focusring (leisteen groen)", "#3a5757", "#ffffff", 3.0),
    ("donker", "Lopende tekst, h1, h2", "#f2f5f3", "#1b2626", 4.5),
    ("donker", "Link, h3-h6, quote (morgendauw blauw)", "#95cdea", "#1b2626", 4.5),
    ("donker", "Link hover", "#c4e4f4", "#1b2626", 4.5),
    ("donker", "Bijschrift, footer, placeholder", "#c9d6d0", "#1b2626", 4.5),
    ("donker", "Tabel: kopregel (wit op leisteen groen)", "#ffffff", "#3a5757", 4.5),
    ("donker", "Tabel: eerste kolom", "#f2f5f3", "#2a3b3b", 4.5),
    ("donker", "Tabel: zebra", "#f2f5f3", "#223030", 4.5),
    ("donker", "Code, callout", "#f2f5f3", "#243232", 4.5),
    ("donker", "Label/link in callout", "#95cdea", "#243232", 4.5),
    ("donker", "Tekst in tip", "#f2f5f3", "#1f3540", 4.5),
    ("donker", "Label in tip", "#95cdea", "#1f3540", 4.5),
    ("donker", "Tekst in waarschuwing/docent", "#f2f5f3", "#3a3320", 4.5),
    ("donker", "Label in waarschuwing/docent", "#95cdea", "#3a3320", 4.5),
    ("donker", "mark en geel balkje", "#3c3c3c", "#ffcd00", 4.5),
    ("donker", "Knop (donker op morgendauw blauw)", "#1b2626", "#95cdea", 4.5),
    ("donker", "Reset-knop, kbd", "#1b2626", "#f2f5f3", 4.5),
    ("donker", "Tekst in invoerveld", "#f2f5f3", "#1f2c2c", 4.5),
    ("donker", "Rand invoerveld (kei grijs, UI)", "#7e9e9b", "#1f2c2c", 3.0),
    ("donker", "Focusring (levendig geel)", "#ffcd00", "#1b2626", 3.0),
    ("ter info", "Kei grijs op wit (niet voor tekst gebruikt)", "#7e9e9b", "#ffffff", None),
    ("ter info", "Morgendauw blauw op wit (niet voor tekst gebruikt)", "#95cdea", "#ffffff", None),
    ("ter info", "Levendig geel op wit (niet voor tekst gebruikt)", "#ffcd00", "#ffffff", None),
]

def main():
    print("| Thema | Wat | Voorgrond | Achtergrond | Ratio | Eis | AA |")
    print("|---|---|---|---|---|---|---|")
    fout = 0
    for thema, wat, v, a, eis in PAREN:
        r = ratio(v, a)
        if eis is None:
            oordeel, eis_txt = "n.v.t.", "–"
        else:
            ok = r >= eis
            fout += not ok
            oordeel, eis_txt = ("ja" if ok else "**nee**"), f"{eis:.1f}:1"
        print(f"| {thema} | {wat} | `{v}` | `{a}` | {r:.2f}:1 | {eis_txt} | {oordeel} |")
    raise SystemExit(1 if fout else 0)

if __name__ == "__main__":
    main()
