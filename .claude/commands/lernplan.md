---
description: Lernplan für die Tage vor einer Arbeit erstellen – jeden Tag alle schwierigen Aufgabenarten, mehrere Aufgaben je Art
argument-hint: <kind> <fach>-lk<n> [Startdatum] [Anzahl Tage, Standard 4]
---

Erstelle einen Lernplan. Angaben: $ARGUMENTS

Halte dich an CLAUDE.md, besonders an den Abschnitt „So lernen wir“. Ablauf:

1. **Klären:** Kind, Arbeit, erster Lerntag (Standard: 4 Tage vor der Arbeit), Anzahl Tage (Standard 4).
   Frag die Eltern kurz: Welche Aufgabenarten klappen schon sicher, wo gibt es Schwierigkeiten?
   Ohne Antwort: Fehlerschwerpunkte aus `kinder/<kind>/profil.md` und Notizen früherer Lernpläne nutzen.
2. **Lesen:** `aufbau.md` und `elternnachricht.md` der Arbeit, `profil.md`,
   `bausteine/aufgabentypen.md`, `bausteine/lernwoerter/`, `bausteine/texte/`
   und als Vorbild `kinder/kind-a/arbeiten/deutsch-lk2/lernplan/`.
3. **Planen (`lernplan/uebersicht.md`):** Tabelle Aufgabenart × Lerntag mit Anzahl der Aufgaben.
   - Jeder Tag: alle schwierigen Aufgabenarten, je 2–5 Aufgaben; ab Tag 2 ein Abschreib- oder
     Diktattext mit der Wortzahl der Lernkontrolle.
   - Sicheres nur einmal am ersten Tag oder gar nicht.
   - Letzter Tag: auch Wiederholung von Aufgaben der ersten Tage (mit Nummer angeben).
   - Eine Lerneinheit soll an einem Nachmittag gut zu schaffen sein.
4. **`lernplan/aufgaben.md`:** je Tag `# Lerntag <n> · <TT.MM.JJJJ>`, Aufgaben durchgehend
   nummeriert `## Aufgabe <n>: <Aufgabenart> – <Thema>`, Seitenumbruch (`\newpage`) vor jedem Lerntag.
   Jede Aufgabe einer Art mit neuen Wörtern und Sätzen, Formate variieren
   (Tabelle, Einzelsätze, Lückentext, Auswahl, Erklärung → Verb finden).
   Diagramme als ■-Tabellen, keine Bilder.
5. **`lernplan/loesungen.md`:** gleiche Überschriften, alle Lösungen, bei mehreren richtigen
   Antworten „auch: …“, kurze Hinweise, worauf zu achten ist.
6. **Prüfen und bauen:** `python3 scripts/bauen.py kinder/<kind>/arbeiten/<ordner>/lernplan`.
7. Neue Abschreib- und Diktattexte zusätzlich in `bausteine/texte/` ablegen.
8. Committen und kurz berichten: Plan je Tag, Schwerpunkte, gebaute Dateien.
