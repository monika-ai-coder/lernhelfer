#!/usr/bin/env python3
"""Prüft Arbeiten und Übungsblätter vor dem Bauen (Regel 7 in CLAUDE.md).

    python3 scripts/pruefen.py                      # alle Ordner mit aufgaben.md
    python3 scripts/pruefen.py kinder/kind-a/arbeiten/deutsch-lk2

Geprüft wird:
  1. Zu jeder "## Aufgabe <n>" in aufgaben.md gibt es eine Lösung in loesungen.md.
  2. Diktat- und Abschreibtexte (::: {.diktat woerter=N}) haben genau N Wörter
     und enthalten die angegebenen Lernwörter (lernwoerter="Hund, Wald").
  3. Keine Klarnamen (Liste in .klarnamen, nicht in Git).
  4. Keine Bilder, Scans oder Fotos im Repository und keine Bildverweise in Markdown.
Nur Python-Standardbibliothek. Rückgabewert 1 bei Fehlern.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KLARNAMEN = ROOT / ".klarnamen"
TEXTENDUNGEN = {".md", ".txt", ".yaml", ".yml", ".lua", ".py", ".json", ".csv"}
BILDENDUNGEN = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".webp", ".gif",
                ".tif", ".tiff", ".bmp", ".pdf"}
UEBERSPRINGEN = {".git", "ausgabe", "__pycache__"}

AUFGABE = re.compile(r"^##\s+Aufgabe\s+(\d+)\b(.*)$")
PUNKTE = re.compile(r"\(([\d,]+)\s*Punkte?\)")
DIV_START = re.compile(r"^:::+\s*\{([^}]*)\}\s*$")
DIV_ENDE = re.compile(r"^:::+\s*$")
BILDVERWEIS = re.compile(r"!\[[^\]]*\]\([^)]+\)")


class Bericht:
    def __init__(self) -> None:
        self.fehler: list[str] = []
        self.hinweise: list[str] = []

    def f(self, text: str) -> None:
        self.fehler.append(text)

    def h(self, text: str) -> None:
        self.hinweise.append(text)


def rel(p: Path) -> str:
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return str(p)


def wortliste(text: str) -> list[str]:
    """Wörter wie beim Diktat zählen: Satzzeichen und Markdown weg, Bindestrich-Wörter = 1 Wort."""
    text = re.sub(r"[*_`\\]", "", text)
    woerter = []
    for teil in text.split():
        teil = teil.strip(".,;:!?„“”\"'()[]«»‚‘…–—")
        if re.search(r"[A-Za-zÄÖÜäöüß0-9]", teil):
            woerter.append(teil)
    return woerter


def attribute(kopf: str) -> tuple[set[str], dict[str, str]]:
    klassen = set(re.findall(r"(?<![\w=\"])\.([\w-]+)", kopf))
    attr = {k: (v1 or v2) for k, v1, v2 in re.findall(r'([\w-]+)=(?:"([^"]*)"|(\S+))', kopf)}
    return klassen, attr


def texte_pruefen(datei: Path, b: Bericht) -> None:
    zeilen = datei.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(zeilen):
        m = DIV_START.match(zeilen[i])
        if m:
            klassen, attr = attribute(m.group(1))
            art = "diktat" if "diktat" in klassen else "abschreiben" if "abschreiben" in klassen else None
            if art:
                start = i + 1
                j = start
                while j < len(zeilen) and not DIV_ENDE.match(zeilen[j]):
                    j += 1
                inhalt = "\n".join(zeilen[start:j])
                woerter = wortliste(inhalt)
                ort = f"{rel(datei)}:{i + 1} ({art})"
                soll = attr.get("woerter")
                if soll is None:
                    b.f(f"{ort}: Wortzahl fehlt, z. B. ::: {{.{art} woerter=37}}")
                elif not soll.isdigit():
                    b.f(f"{ort}: woerter={soll} ist keine Zahl")
                elif len(woerter) != int(soll):
                    b.f(f"{ort}: {len(woerter)} Wörter statt {soll}")
                else:
                    b.h(f"{ort}: {len(woerter)} Wörter ✓")
                lern = [w.strip() for w in attr.get("lernwoerter", "").split(",") if w.strip()]
                klein = {w.lower() for w in woerter}
                fehlend = [w for w in lern if w.lower() not in klein]
                if fehlend:
                    b.f(f"{ort}: Lernwörter fehlen: {', '.join(fehlend)}")
                elif lern:
                    b.h(f"{ort}: alle {len(lern)} Lernwörter enthalten ✓")
                i = j
        i += 1


def abschnitte(datei: Path) -> dict[int, tuple[str, str]]:
    """Aufgabennummer -> (Überschrift, Inhalt bis zur nächsten Überschrift ## oder #)."""
    ergebnis: dict[int, tuple[str, str]] = {}
    aktuell = None
    puffer: list[str] = []
    for zeile in datei.read_text(encoding="utf-8").splitlines() + ["## ENDE"]:
        if re.match(r"^#{1,2}\s", zeile):
            if aktuell is not None:
                ergebnis[aktuell[0]] = (aktuell[1], "\n".join(puffer).strip())
            m = AUFGABE.match(zeile)
            aktuell = (int(m.group(1)), zeile) if m else None
            puffer = []
        else:
            puffer.append(zeile)
    return ergebnis


def ordner_pruefen(ordner: Path, b: Bericht) -> None:
    aufgaben = ordner / "aufgaben.md"
    loesungen = ordner / "loesungen.md"
    if not aufgaben.exists():
        b.f(f"{rel(ordner)}: aufgaben.md fehlt")
        return
    if not loesungen.exists():
        b.f(f"{rel(ordner)}: loesungen.md fehlt (Regel 3)")
        return
    a = abschnitte(aufgaben)
    l = abschnitte(loesungen)
    if not a:
        b.f(f"{rel(aufgaben)}: keine Überschrift '## Aufgabe <n>: …' gefunden")
    summe = 0.0
    for nr, (kopf, _) in sorted(a.items()):
        m = PUNKTE.search(kopf)
        if m:
            summe += float(m.group(1).replace(",", "."))
        if nr not in l:
            b.f(f"{rel(loesungen)}: Lösung zu Aufgabe {nr} fehlt")
        elif not l[nr][1]:
            b.f(f"{rel(loesungen)}: Lösung zu Aufgabe {nr} ist leer")
    for nr in sorted(set(l) - set(a)):
        b.f(f"{rel(loesungen)}: Lösung zu Aufgabe {nr}, die es in aufgaben.md nicht gibt")
    if a:
        punkte = f"{summe:g}".replace(".", ",")
        b.h(f"{rel(ordner)}: {len(a)} Aufgaben, {punkte} Punkte, alle mit Lösung"
            if all(n in l and l[n][1] for n in a) else f"{rel(ordner)}: {len(a)} Aufgaben, {punkte} Punkte")
    for datei in (aufgaben, loesungen):
        texte_pruefen(datei, b)


def alle_dateien():
    for p in ROOT.rglob("*"):
        if p.is_file() and not (set(p.relative_to(ROOT).parts) & UEBERSPRINGEN):
            yield p


def repository_pruefen(b: Bericht) -> None:
    namen: list[str] = []
    if KLARNAMEN.exists():
        for zeile in KLARNAMEN.read_text(encoding="utf-8").splitlines():
            zeile = zeile.strip()
            if zeile and not zeile.startswith("#"):
                namen.append(zeile)
    else:
        b.h("Keine .klarnamen-Datei: Klarnamen-Prüfung übersprungen "
            "(Vorlage: .klarnamen.beispiel)")
    muster = [(n, re.compile(rf"(?<![\wÄÖÜäöüß]){re.escape(n)}(?![\wÄÖÜäöüß])", re.IGNORECASE))
              for n in namen]

    for p in alle_dateien():
        endung = p.suffix.lower()
        if endung in BILDENDUNGEN:
            b.f(f"{rel(p)}: Bild-, Scan- oder PDF-Datei gehört nicht ins Repository (Regel 2)")
            continue
        if endung == ".docx" and p.parent != ROOT / "vorlagen":
            b.f(f"{rel(p)}: Word-Datei außerhalb von vorlagen/ (gebaute Dateien gehören nach ausgabe/)")
            continue
        if endung not in TEXTENDUNGEN or p.name.startswith(".klarnamen"):
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        for nr, zeile in enumerate(text.splitlines(), 1):
            for name, rx in muster:
                if rx.search(zeile):
                    b.f(f"{rel(p)}:{nr}: Klarname gefunden ({name[0]}…)")
            if endung == ".md" and BILDVERWEIS.search(zeile):
                b.f(f"{rel(p)}:{nr}: Bildverweis in Markdown – keine Bilder aus den Heften (Regel 1)")
    if namen:
        b.h(f"Klarnamen-Prüfung: {len(namen)} Namen gesucht")


def pruefen(ordner_liste: list[Path]) -> bool:
    b = Bericht()
    if not ordner_liste:
        ordner_liste = sorted({p.parent for p in (ROOT / "kinder").rglob("aufgaben.md")})
    for ordner in ordner_liste:
        ordner_pruefen(ordner.resolve(), b)
    for datei in sorted((ROOT / "bausteine" / "texte").glob("*.md")):
        texte_pruefen(datei, b)
    repository_pruefen(b)
    for h in b.hinweise:
        print(f"  ok   {h}")
    for f in b.fehler:
        print(f"  FEHLER {f}")
    print(f"Prüfung: {len(b.fehler)} Fehler" if b.fehler else "Prüfung bestanden.")
    return not b.fehler


if __name__ == "__main__":
    sys.exit(0 if pruefen([Path(a) for a in sys.argv[1:]]) else 1)
