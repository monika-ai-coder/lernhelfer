#!/usr/bin/env python3
"""Baut Kinderseiten und Lösungen als Word und PDF, getrennt.

    python3 scripts/bauen.py kinder/kind-a/arbeiten/deutsch-lk2
    python3 scripts/bauen.py kinder/kind-a/arbeiten/deutsch-lk2 --nur-word

Ergebnis in ausgabe/<kind>/<ordner>/:
    <kind>_<ordner>_aufgaben.docx / .pdf     -> für das Kind drucken
    <kind>_<ordner>_loesungen.docx / .pdf    -> nur für Erwachsene

Vorher läuft scripts/pruefen.py. Bei Fehlern wird nichts gebaut.
Werkzeuge: pandoc (Word), LibreOffice/soffice (PDF).
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from pruefen import pruefen  # noqa: E402

VORLAGE = ROOT / "vorlagen" / "referenz.docx"
FILTER = ROOT / "vorlagen" / "lernhelfer.lua"
TEILE = ("aufgaben", "loesungen")


def finde_soffice() -> str | None:
    for name in ("soffice", "libreoffice"):
        if shutil.which(name):
            return shutil.which(name)
    mac = Path("/Applications/LibreOffice.app/Contents/MacOS/soffice")
    win = Path(r"C:\Program Files\LibreOffice\program\soffice.exe")
    for p in (mac, win):
        if p.exists():
            return str(p)
    return None


def word_bauen(quelle: Path, ziel: Path) -> None:
    subprocess.run(
        ["pandoc", str(quelle), "--from", "markdown", "--to", "docx",
         "--reference-doc", str(VORLAGE), "--lua-filter", str(FILTER),
         "--metadata", "lang=de-DE", "--output", str(ziel)],
        check=True, cwd=quelle.parent,
    )


def pdf_bauen(soffice: str, docx: Path) -> None:
    # eigenes Profil, damit ein offenes LibreOffice nicht stört
    with tempfile.TemporaryDirectory() as profil:
        subprocess.run(
            [soffice, f"-env:UserInstallation=file://{Path(profil).as_posix()}",
             "--headless", "--convert-to", "pdf", "--outdir", str(docx.parent), str(docx)],
            check=True, capture_output=True,
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ordner", type=Path, help="Ordner mit aufgaben.md und loesungen.md")
    parser.add_argument("--nur-word", action="store_true", help="kein PDF erzeugen")
    args = parser.parse_args()

    ordner = args.ordner.resolve()
    if not shutil.which("pandoc"):
        print("pandoc fehlt. Installation siehe README.md.")
        return 1
    if not VORLAGE.exists():
        print("vorlagen/referenz.docx fehlt: python3 scripts/vorlage_erstellen.py")
        return 1

    print("Prüfen …")
    if not pruefen([ordner]):
        print("Abbruch: bitte zuerst die Fehler beheben.")
        return 1

    teile = ordner.relative_to(ROOT).parts
    kind = teile[1] if len(teile) > 1 and teile[0] == "kinder" else "allgemein"
    # kinder/kind-a/arbeiten/deutsch-lk2/lernplan -> deutsch-lk2-lernplan
    name = "-".join(teile[3:]) if kind != "allgemein" and len(teile) > 3 else ordner.name
    ziel_ordner = ROOT / "ausgabe" / kind / name
    ziel_ordner.mkdir(parents=True, exist_ok=True)

    soffice = None if args.nur_word else finde_soffice()
    if not args.nur_word and not soffice:
        print("LibreOffice nicht gefunden: es werden nur Word-Dateien gebaut.")

    print("Bauen …")
    for teil in TEILE:
        docx = ziel_ordner / f"{kind}_{name}_{teil}.docx"
        word_bauen(ordner / f"{teil}.md", docx)
        print(f"  {docx.relative_to(ROOT)}")
        if soffice:
            pdf_bauen(soffice, docx)
            print(f"  {docx.with_suffix('.pdf').relative_to(ROOT)}")
    print("Fertig. Für das Kind nur die Datei *_aufgaben drucken.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
