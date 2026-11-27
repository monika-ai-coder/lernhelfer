# lernhelfer

Privates Repository für Probearbeiten, Übungsblätter und Diktate für Grundschulkinder (NRW).
Aus Elternnachricht, Heftseiten (als Themenliste) und Lehrwerk-Übersicht entstehen Aufgaben,
die für jedes Kind gespeichert und wiederverwendet werden. Markdown ist die Quelle,
gedruckt wird aus Word oder PDF.

Arbeitsregeln für Claude Code: [CLAUDE.md](CLAUDE.md)

## Installation

Alles läuft lokal ohne Account.

| Werkzeug | wofür | macOS | Windows | Linux (Debian/Ubuntu) |
|---|---|---|---|---|
| Python 3.10+ | Prüfen und Bauen | vorinstalliert oder `brew install python` | python.org | `sudo apt install python3` |
| Pandoc | Markdown → Word | `brew install pandoc` | pandoc.org/installing | `sudo apt install pandoc` |
| LibreOffice | Word → PDF | `brew install --cask libreoffice` | libreoffice.org | `sudo apt install libreoffice-writer` |

Ohne LibreOffice entstehen nur Word-Dateien; die lassen sich auch aus Word als PDF speichern.
Die Schrift ist Arial. Fehlt sie, setzt LibreOffice eine ähnliche Schrift ein.

## Benutzung

```bash
# prüfen (Lösungen vorhanden, Wortzahl der Diktate, keine Klarnamen, keine Bilder)
python3 scripts/pruefen.py

# eine Arbeit bauen: Word + PDF, Aufgaben und Lösungen getrennt
python3 scripts/bauen.py kinder/kind-a/arbeiten/deutsch-lk2
```

Die Dateien landen in `ausgabe/kind-a/deutsch-lk2/`. Für das Kind nur `*_aufgaben.pdf` drucken.
`*_loesungen.pdf` enthält Lösungen, Diktat- und Vorlesetexte und den Notenschlüssel als Richtwert.

Für die Klarnamen-Prüfung einmalig `.klarnamen.beispiel` nach `.klarnamen` kopieren und echte
Namen eintragen. Die Datei bleibt lokal (steht in `.gitignore`).

## Mit Claude Code

| Befehl | was passiert |
|---|---|
| `/neue-arbeit` | Elternnachricht und Themen einlesen, `aufbau.md` anlegen, Probearbeit und Lösungen erzeugen, bauen |
| `/lernplan` | Lernplan für die 4 Tage vor der Arbeit: jeden Tag alle schwierigen Aufgabenarten, mehrere Aufgaben je Art, mit Lösungen |
| `/uebungen` | Thema und Heftseiten angeben, Übungsblatt mit Lösungen erzeugen |
| `/auswertung` | Ergebnis und Fehlerschwerpunkte erfassen und ins Profil übernehmen |

## Aufbau

```
CLAUDE.md                 Regeln und Ablauf
.claude/commands/         /neue-arbeit, /lernplan, /uebungen, /auswertung
kinder/kind-a/            profil.md, arbeiten/, uebungen/
lehrwerke/                Lernkontrollen-Übersicht, eigene Seitennotizen
bausteine/                Aufgabentypen, Lernwörter, Texte
vorlagen/                 Word-Vorlage (referenz.docx) und Pandoc-Filter
scripts/                  pruefen.py, bauen.py, vorlage_erstellen.py
ausgabe/                  gebaute Dateien (nicht in Git)
```

## Datenschutz

- Repository privat halten.
- Nur Kürzel (`kind-a`) statt Klarnamen.
- Keine Scans oder Fotos von Heften und Arbeiten. Bilder und PDFs stehen in der `.gitignore`,
  und `pruefen.py` meldet sie trotzdem.
- Keine Kopien von Verlagsmaterial, nur eigene Aufgaben im Stil der Hefte.
