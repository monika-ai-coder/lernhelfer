#!/usr/bin/env python3
"""Erzeugt vorlagen/referenz.docx aus der Standardvorlage von Pandoc.

Anpassungen für Grundschulblätter:
- A4, Ränder 2 cm (links 2,5 cm zum Lochen)
- Schrift Arial 14 pt, Überschriften schwarz (druckfreundlich), Sprache Deutsch
- Tabellen mit Gitterlinien, Listen und Tabellenzeilen mit Platz zum Schreiben
- eigene Absatzformate: Schreiblinie, Diktat, Kasten

Nur nötig, wenn die Vorlage neu erstellt oder geändert werden soll:
    python3 scripts/vorlage_erstellen.py
"""
import io
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZIEL = ROOT / "vorlagen" / "referenz.docx"

ARIAL = 'w:ascii="Arial" w:hAnsi="Arial" w:eastAsia="Arial" w:cs="Arial"'

EIGENE_FORMATE = """
  <w:style w:type="paragraph" w:customStyle="1" w:styleId="Schreiblinie">
    <w:name w:val="Schreiblinie" />
    <w:basedOn w:val="Normal" />
    <w:qFormat />
    <w:pPr>
      <w:pBdr>
        <w:bottom w:val="single" w:sz="6" w:space="1" w:color="808080" />
        <w:between w:val="single" w:sz="6" w:space="1" w:color="808080" />
      </w:pBdr>
      <w:spacing w:before="0" w:after="0" w:line="720" w:lineRule="exact" />
    </w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:customStyle="1" w:styleId="Diktat">
    <w:name w:val="Diktat" />
    <w:basedOn w:val="Normal" />
    <w:qFormat />
    <w:pPr>
      <w:spacing w:before="120" w:after="120" w:line="480" w:lineRule="auto" />
      <w:ind w:left="284" w:right="284" />
    </w:pPr>
    <w:rPr>
      <w:sz w:val="32" />
      <w:szCs w:val="32" />
    </w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:customStyle="1" w:styleId="Kasten">
    <w:name w:val="Kasten" />
    <w:basedOn w:val="Normal" />
    <w:qFormat />
    <w:pPr>
      <w:pBdr>
        <w:top w:val="single" w:sz="8" w:space="4" w:color="404040" />
        <w:left w:val="single" w:sz="8" w:space="4" w:color="404040" />
        <w:bottom w:val="single" w:sz="8" w:space="4" w:color="404040" />
        <w:right w:val="single" w:sz="8" w:space="4" w:color="404040" />
      </w:pBdr>
      <w:shd w:val="clear" w:color="auto" w:fill="F2F2F2" />
      <w:spacing w:before="120" w:after="120" />
      <w:ind w:left="113" w:right="113" />
      <w:jc w:val="center" />
    </w:pPr>
  </w:style>
"""

TABELLENRAHMEN = """<w:tblInd w:w="0" w:type="dxa" />
      <w:tblBorders>
        <w:top w:val="single" w:sz="6" w:space="0" w:color="606060" />
        <w:left w:val="single" w:sz="6" w:space="0" w:color="606060" />
        <w:bottom w:val="single" w:sz="6" w:space="0" w:color="606060" />
        <w:right w:val="single" w:sz="6" w:space="0" w:color="606060" />
        <w:insideH w:val="single" w:sz="6" w:space="0" w:color="606060" />
        <w:insideV w:val="single" w:sz="6" w:space="0" w:color="606060" />
      </w:tblBorders>"""

SEITE = (
    '<w:sectPr><w:pgSz w:w="11906" w:h="16838" />'
    '<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1418" '
    'w:header="567" w:footer="567" w:gutter="0" /></w:sectPr>'
)


def ersetze(text: str, alt: str, neu: str, pflicht: bool = True) -> str:
    if pflicht and alt not in text:
        sys.exit(f"Vorlage: Stelle nicht gefunden: {alt[:60]}")
    return text.replace(alt, neu)


def styles_anpassen(s: str) -> str:
    s = ersetze(
        s,
        '<w:rFonts w:asciiTheme="minorHAnsi" w:eastAsiaTheme="minorHAnsi" '
        'w:hAnsiTheme="minorHAnsi" w:cstheme="minorBidi" />',
        f"<w:rFonts {ARIAL} />",
    )
    s = ersetze(
        s,
        '<w:rFonts w:asciiTheme="majorHAnsi" w:eastAsiaTheme="majorEastAsia" '
        'w:hAnsiTheme="majorHAnsi" w:cstheme="majorBidi" />',
        f"<w:rFonts {ARIAL} />",
    )
    s = ersetze(s, '<w:sz w:val="24" />\n        <w:szCs w:val="24" />',
                '<w:sz w:val="28" />\n        <w:szCs w:val="28" />')
    s = ersetze(s, '<w:lang w:val="en-US" w:eastAsia="en-US" w:bidi="ar-SA" />',
                '<w:lang w:val="de-DE" w:eastAsia="de-DE" w:bidi="ar-SA" />')
    # Überschriften und Titel schwarz
    s = s.replace('<w:color w:val="4F81BD" w:themeColor="accent1" />', '<w:color w:val="000000" />')
    s = s.replace('<w:color w:val="345A8A" w:themeColor="accent1" w:themeShade="B5" />',
                  '<w:color w:val="000000" />')
    # Tabellen mit Rahmen
    s = ersetze(s, '<w:tblInd w:w="0" w:type="dxa" />\n      <w:tblCellMar>',
                TABELLENRAHMEN + "\n      <w:tblCellMar>")
    # Listen und Tabellen: mehr Platz zum Hineinschreiben
    s = ersetze(s, '<w:spacing w:before="36" w:after="36" />',
                '<w:spacing w:before="60" w:after="60" w:line="360" w:lineRule="auto" />')
    s = ersetze(s, '<w:top w:w="0" w:type="dxa" />', '<w:top w:w="85" w:type="dxa" />')
    s = ersetze(s, '<w:bottom w:w="0" w:type="dxa" />', '<w:bottom w:w="85" w:type="dxa" />')
    s = ersetze(s, "</w:styles>", EIGENE_FORMATE + "</w:styles>")
    return s


def main() -> None:
    standard = subprocess.run(
        ["pandoc", "--print-default-data-file", "reference.docx"],
        check=True, capture_output=True,
    ).stdout
    quelle = zipfile.ZipFile(io.BytesIO(standard))
    ZIEL.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(ZIEL, "w", zipfile.ZIP_DEFLATED) as ziel:
        for eintrag in quelle.infolist():
            daten = quelle.read(eintrag.filename)
            if eintrag.filename == "word/styles.xml":
                daten = styles_anpassen(daten.decode("utf-8")).encode("utf-8")
            elif eintrag.filename == "word/document.xml":
                daten = ersetze(daten.decode("utf-8"), "<w:sectPr />", SEITE).encode("utf-8")
            ziel.writestr(eintrag, daten)
    print(f"Vorlage geschrieben: {ZIEL.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
