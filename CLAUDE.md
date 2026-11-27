# CLAUDE.md – Arbeitsregeln für das Repository „lernhelfer“

Dieses private Repository enthält Probearbeiten, Übungsblätter und Diktate für Grundschulkinder in NRW.
Markdown ist die Quelle. Daraus baut `scripts/bauen.py` druckfertige Word- und PDF-Dateien.

## Regeln

1. **Nur eigene Aufgaben** im Stil der Hefte erstellen. Keine Kopien von Verlagsmaterial
   (Lernkontrollen, Arbeitsblätter, Heftseiten) und keine Bilder aus den Büchern.
   Heftseiten werden nur als eigene Themen- und Seitennotizen festgehalten
   (`lehrwerke/<lehrwerk>/seiten-und-themen.md`).
2. **Datenschutz:** nur Kürzel (`kind-a`, `kind-b`, …) statt Klarnamen. Keine Scans oder Fotos
   von Heften und Arbeiten im Repository. Fotos, die die Eltern im Chat zeigen, werden nur gelesen
   und als Text zusammengefasst, nie gespeichert. Auch die Lehrerin wird nicht mit Namen genannt.
   In Aufgabentexten keine Namen von Mitschülern; wenn eine Figur nötig ist, einen erfundenen,
   häufigen Vornamen verwenden.
3. **Aufgaben und Lösungen in getrennten Dateien.** Gedruckt wird für das Kind nur `aufgaben.md`.
   Vorlesetexte, Diktattexte und Hörtexte stehen in `loesungen.md`.
   Ausnahme: Ein Abschreibtext steht in `aufgaben.md`, weil das Kind ihn abschreiben muss.
4. **Diktat- und Abschreibtexte** haben genau die Wortzahl der jeweiligen Lernkontrolle
   (siehe `lehrwerke/<lehrwerk>/lernkontrollen-uebersicht.md`) und enthalten die Lernwörter
   (`bausteine/lernwoerter/`). Wörter immer nachzählen lassen: `python3 scripts/pruefen.py`.
5. **Sprache:** Deutsch, kindgerecht, kurze Sätze. Aufgabenstellungen wie in den Heften:
   „Setze … ein.“, „Markiere …“, „Schreibe …“, „Kreuze an.“, „Verbinde …“, „Kreise … ein.“
6. **Notenschlüssel** sind nur ein Richtwert, die Lehrerin entscheidet. Unbekannte Punkte
   werden geschätzt und als **Annahme** gekennzeichnet.
7. **Vor jedem Bauen prüfen:** Lösung zu jeder Aufgabe vorhanden, Wortzahl der Diktate,
   keine Klarnamen. `scripts/bauen.py` ruft die Prüfung automatisch auf und bricht bei Fehlern ab.

## So lernen wir (Lernplan vor jeder Arbeit)

Diese Lernweise gilt für alle Arbeiten, solange die Eltern nichts anderes sagen:

- **Start etwa 4 Tage vor der Arbeit**, jeden Tag ein bisschen (eine Lerneinheit pro Tag).
- **Jeder Lerntag geht alle Aufgabenarten durch**, die noch geübt werden müssen,
  dazu ein Abschreib- oder Diktattext mit der Wortzahl der Lernkontrolle.
- **Mehrere Aufgaben je Aufgabenart.** Wo das Kind Schwierigkeiten hat, gibt es pro Tag
  mehrere Aufgaben dieser Art, jeweils mit neuen Wörtern und Sätzen (nicht dieselbe Aufgabe nochmal).
- **Was sicher klappt, wird weggelassen** (höchstens einmal am ersten Tag zur Kontrolle).
- **Am Ende wiederholen:** Am letzten Tag oder zwischendurch werden Aufgaben aus den ersten
  Tagen erneut verwendet, vor allem die, bei denen Fehler waren.
- Die Lösungen stehen getrennt, die Eltern korrigieren direkt nach jeder Lerneinheit.
- Ablage: `kinder/<kind>/arbeiten/<fach>-lk<n>/lernplan/` mit `uebersicht.md`
  (Aufgabenarten je Tag, Notizen zu Fehlern), `aufgaben.md` (Lerntage als `# Lerntag <n> · <Datum>`,
  Aufgaben durchnummeriert) und `loesungen.md`. Befehl: `/lernplan`.
- Vorbild: `kinder/kind-a/arbeiten/deutsch-lk2/lernplan/`.

## Ablauf einer neuen Arbeit (`/neue-arbeit`)

1. **Elternnachricht einlesen:** Text in `kinder/<kind>/arbeiten/<fach>-lk<n>/elternnachricht.md`
   speichern (ohne Namen, ohne Kontaktdaten). Heftseiten neu in `seiten-und-themen.md` nachtragen.
2. **`aufbau.md` anlegen:** Aufgaben in der Reihenfolge der echten Lernkontrolle, je mit Thema,
   Heftseite, Format aus `bausteine/aufgabentypen.md` und Punkten (unbekannt → Annahme).
   Fehlerschwerpunkte aus `kinder/<kind>/profil.md` gezielt einbauen.
3. **Probearbeit erstellen:** `aufgaben.md` (Kinderseiten) im Aufbau der echten Arbeit.
4. **Lösungen getrennt:** `loesungen.md` mit Lösungen, Bewertung, Vorlese- und Diktattexten
   und Notenschlüssel als Richtwert.
5. **Prüfen und bauen:** `python3 scripts/bauen.py kinder/<kind>/arbeiten/<ordner>`.
6. **Lernplan** für die letzten 4 Tage vor der Arbeit (`/lernplan`), Übungen zu einzelnen
   Themen nach Bedarf (`/uebungen`).
7. **Auswertung** nach der Arbeit (`/auswertung`): `ergebnis.md` schreiben,
   Ergebnis und Fehlerschwerpunkte ins Profil übernehmen.

## Dateinamen und Ordner

```
kinder/<kind>/profil.md                         Klassenstufe, Bundesland, Lehrwerke, Ergebnisse, Fehlerschwerpunkte
kinder/<kind>/arbeiten/<fach>-lk<n>/            eine Lernkontrolle, z. B. deutsch-lk2
    elternnachricht.md                          Text der Elternnachricht
    aufbau.md                                   Aufgaben, Punkte, Themen, Heftseiten
    aufgaben.md                                 Kinderseiten (wird gedruckt)
    loesungen.md                                Lösungen, Vorlese- und Diktattexte
    ergebnis.md                                 Punkte, Note, Fehlerschwerpunkte
    lernplan/                                   uebersicht.md, aufgaben.md, loesungen.md (4 Lerntage)
kinder/<kind>/uebungen/<JJJJ-MM-TT>-<thema>/    Übungsblatt: aufgaben.md + loesungen.md
lehrwerke/<lehrwerk>/                           lernkontrollen-uebersicht.md, seiten-und-themen.md
bausteine/aufgabentypen.md                      Aufgabenformate mit Beispiel und Bewertung
bausteine/lernwoerter/<lehrwerk>.md             Lernwörter je Lernkontrolle
bausteine/texte/                                wiederverwendbare Diktate, Abschreib- und Lesetexte
vorlagen/                                       Word-Vorlage und Pandoc-Filter
ausgabe/                                        gebaute Dateien (nicht in Git)
scripts/                                        pruefen.py, bauen.py, vorlage_erstellen.py
```

Ordner- und Dateinamen: Kleinbuchstaben, ohne Umlaute (`ae`, `oe`, `ue`, `ss`), Bindestriche.

## Schreibweise in `aufgaben.md` und `loesungen.md`

Beide Dateien beginnen mit einem YAML-Kopf (`title`, `subtitle`). Das Prüfskript und die
Pandoc-Filter erkennen diese Bausteine:

| Baustein | Schreibweise | Wirkung |
|---|---|---|
| Aufgabe | `## Aufgabe 3: Verben erkennen (6 Punkte)` | Nummer muss in beiden Dateien vorkommen |
| Diktattext | `::: {.diktat woerter=37}` … `:::` | Wortzahl wird geprüft, großer Zeilenabstand |
| Abschreibtext | `::: {.abschreiben woerter=37}` … `:::` | Wortzahl wird geprüft, großer Zeilenabstand |
| Schreiblinien | `::: {.linien anzahl=4}` + `:::` | 4 leere Linien zum Schreiben |
| Kasten | `::: kasten` … `:::` | Rahmen, z. B. für Wortbausteine |
| Seitenumbruch | `\newpage` (allein in einer Zeile) | neue Seite |
| Lücke | `\_\_\_\_\_` | Unterstrich-Lücke |

Lösungen in `loesungen.md` stehen unter derselben Überschrift `## Aufgabe <n>: …` wie die Aufgabe.
Kinderseiten beginnen mit der Zeile „Name: … Datum: …“ (der Name wird von Hand auf Papier geschrieben).

## Werkzeuge

- `python3 scripts/pruefen.py [ordner …]` – Prüfung nach Regel 7 (ohne Ordner: alles).
- `python3 scripts/bauen.py <ordner> [--nur-word]` – prüfen, dann Word und PDF nach `ausgabe/`.
- Benötigt: Python 3, Pandoc, LibreOffice (für PDF). Siehe README.md.
- Echte Namen für die Prüfung stehen lokal in `.klarnamen` (nicht in Git).

## Mehrere Kinder und Fächer

Ein weiteres Kind: neuer Ordner `kinder/kind-b/` mit eigenem `profil.md`.
Ein weiteres Lehrwerk oder Fach: neuer Ordner unter `lehrwerke/`, Formate in
`bausteine/aufgabentypen.md` ergänzen (eigener Abschnitt je Fach). Bausteine und Vorlagen bleiben gemeinsam.
