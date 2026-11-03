#!/usr/bin/env python3
"""Bundelt de basis-CSS (css/basis.css) en de Firda-laag (css/firda.css) tot
dist/firda.min.css.

Met lightningcss (als die er is: op PATH of in node_modules/.bin) wordt het
geminificeerd; anders worden de bestanden gewoon aan elkaar geplakt.
Werkt op Windows, macOS en Linux; alleen de standaardbibliotheek, geen sh nodig.
Gebruik: python scripts/build.py   (of: mise run build)      Auteur: Sven Imholz
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
DOEL = DIST / "firda.min.css"
TMP = DIST / ".firda.bundle.css"

KOP = ("/*! template.firda-css (MIT, Sven Imholz) | bevat Firda basis-CSS, afgeleid van "
       "Pico CSS v2.1.1 (MIT, (c) Pico, zie LICENSES/pico-MIT.txt) | fonts: Work Sans, "
       "Libertinus Serif (SIL OFL 1.1) */")


def fout(tekst):
    sys.exit(f"build.py: FOUT: {tekst}")


def zoek_lightningcss():
    """Zoekt lightningcss op PATH, daarna in node_modules/.bin (ook .cmd op Windows)."""
    gevonden = shutil.which("lightningcss")
    if gevonden:
        return gevonden
    lokaal = shutil.which("lightningcss", path=str(ROOT / "node_modules" / ".bin"))
    return lokaal


def main():
    bronnen = [ROOT / "css" / "basis.css", ROOT / "css" / "firda.css"]
    for bron in bronnen:
        if not bron.is_file():
            fout(f"{bron.relative_to(ROOT).as_posix()} ontbreekt.")

    DIST.mkdir(exist_ok=True)
    try:
        TMP.write_bytes(bronnen[0].read_bytes() + b"\n" + bronnen[1].read_bytes())

        lcss = zoek_lightningcss()
        if lcss:
            # Geen --targets: geen prefixes of fallbacks toevoegen, alleen minificeren.
            r = subprocess.run([lcss, "--minify", str(TMP), "-o", str(DOEL)])
            if r.returncode != 0:
                fout(f"lightningcss gaf exitcode {r.returncode}.")
            versie = subprocess.run([lcss, "--version"], capture_output=True, text=True).stdout.strip()
            print(f"dist/firda.min.css gebouwd met {versie}")
        else:
            os.replace(TMP, DOEL)
            print("dist/firda.min.css gebouwd met cat (lightningcss niet gevonden, niet geminificeerd)")

        # Licentiekoppen terugzetten (minificeren haalt /*! ... */ weg)
        TMP.write_bytes(f'@charset "UTF-8";\n{KOP}\n'.encode("utf-8") + DOEL.read_bytes())
        os.replace(TMP, DOEL)
    except OSError as e:
        fout(str(e))
    finally:
        TMP.unlink(missing_ok=True)

    # fonts staan in ../fonts/, net als vanuit css/: de url()'s kloppen voor beide.
    print(f"{DOEL.stat().st_size} dist/firda.min.css")
    if not any((ROOT / "fonts").glob("*.woff2")):
        print("Let op: fonts/*.woff2 ontbreken. De bundel is gemaakt, maar draai "
              "python scripts/fonts.py voor de lettertypes.", file=sys.stderr)


if __name__ == "__main__":
    main()
