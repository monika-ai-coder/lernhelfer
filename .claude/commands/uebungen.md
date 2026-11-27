---
description: Übungsblatt zu einem Thema erzeugen (im Stil der Heftseiten, mit Lösungen)
argument-hint: <kind> <thema> [Heftseiten] [Anzahl Aufgaben]
---

Erstelle ein Übungsblatt. Angaben: $ARGUMENTS

Halte dich an alle Regeln in CLAUDE.md. Ablauf:

1. **Klären:** Kind, Thema, Heftseiten (z. B. „Flora pink S. 21“), Umfang. Fehlt das Kind
   oder das Thema, frag nach. Ohne Angabe zum Umfang: 4–6 Aufgaben, eine bis zwei Seiten.
2. **Lesen:** `kinder/<kind>/profil.md` (Klassenstufe, Fehlerschwerpunkte),
   `lehrwerke/<lehrwerk>/seiten-und-themen.md`, `bausteine/aufgabentypen.md`,
   `bausteine/lernwoerter/<lehrwerk>.md`, die laufende Arbeit in `kinder/<kind>/arbeiten/`.
3. **Ordner** `kinder/<kind>/uebungen/<JJJJ-MM-TT>-<thema>/` anlegen (heutiges Datum, Thema ohne Umlaute).
4. **`aufgaben.md`:** Aufgaben von leicht nach schwer, Formate aus `aufgabentypen.md`,
   Aufgabenstellungen im Heftstil, kurze Sätze, genug Schreiblinien.
   Passt ein Fehlerschwerpunkt zum Thema, eine Aufgabe dazu einbauen.
   Ein Übungsdiktat nur mit Schreiblinien; der Text kommt in die Lösungen.
5. **`loesungen.md`:** gleiche Überschriften `## Aufgabe <n>: …`, Lösungen, Diktat- und
   Vorlesetexte, kurze Hinweise für Eltern (worauf achten, typische Fehler).
6. **Prüfen und bauen:** `python3 scripts/bauen.py kinder/<kind>/uebungen/<ordner>`.
7. Wiederverwendbare Texte (Diktate, Lesetexte) zusätzlich nach `bausteine/texte/` kopieren
   (Dateiname: `<lehrwerk>-<thema>-<wortzahl>w.md`).
8. Committen und kurz berichten.
