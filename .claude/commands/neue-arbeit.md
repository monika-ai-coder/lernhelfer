---
description: Neue Lernkontrolle vorbereiten – Elternnachricht einlesen, aufbau.md anlegen, Probearbeit mit Lösungen erzeugen
argument-hint: <kind> <fach>-lk<n>  (danach Elternnachricht einfügen)
---

Bereite eine Probearbeit vor. Angaben: $ARGUMENTS

Halte dich an alle Regeln in CLAUDE.md. Ablauf:

1. **Klären:** Kind-Kürzel und Ordnername (z. B. `kind-a`, `deutsch-lk3`) aus den Angaben nehmen.
   Fehlt etwas, frag nach: Elternnachricht (Text), Datum der Arbeit, Heftseiten, ggf. Lernwörter.
   Fotos von Heftseiten nur lesen und als eigene Themenliste zusammenfassen, nie speichern.
2. **Lesen:** `kinder/<kind>/profil.md` (Klassenstufe, Lehrwerk, Fehlerschwerpunkte),
   `lehrwerke/<lehrwerk>/lernkontrollen-uebersicht.md` (Formate, Wortzahl),
   `lehrwerke/<lehrwerk>/seiten-und-themen.md`, `bausteine/aufgabentypen.md`,
   `bausteine/lernwoerter/<lehrwerk>.md` und, falls vorhanden, frühere Arbeiten desselben Kindes.
3. **`elternnachricht.md`** im Ordner `kinder/<kind>/arbeiten/<ordner>/` speichern
   (Namen und Kontaktdaten entfernen). Neue Heftseiten in `seiten-und-themen.md` nachtragen.
4. **`aufbau.md`** schreiben: Tabelle mit Nr., Aufgabe, Thema, Heftseite, Format, Punkte.
   Reihenfolge und Formate wie in der Lernkontrollen-Übersicht. Unbekannte Punkte als **Annahme**
   kennzeichnen (Gesamtpunkte wie bei bekannten Arbeiten, sonst 40). Fehlerschwerpunkte aus dem
   Profil in passende Aufgaben einbauen und das in `aufbau.md` vermerken.
5. **`aufgaben.md`** schreiben (Kinderseiten): YAML-Kopf, Zeile „Name: … Datum: …“,
   je Aufgabe `## Aufgabe <n>: <Titel> (<p> Punkte)`, Aufgabenstellung im Heftstil,
   Schreiblinien mit `::: {.linien anzahl=…}`. Diktat- und Vorlesetexte NICHT hier.
   Abschreibtexte mit `::: {.abschreiben woerter=<n> lernwoerter="…"}`.
6. **`loesungen.md`** schreiben: gleiche Überschriften, Lösungen und Bewertung je Aufgabe,
   Diktattexte (`::: {.diktat woerter=<n> lernwoerter="…"}`), Vorlesetexte,
   Hinweise zur Durchführung und Notenschlüssel als Richtwert („Die Lehrerin entscheidet.“).
7. **Prüfen und bauen:** `python3 scripts/bauen.py kinder/<kind>/arbeiten/<ordner>`.
   Fehler beheben (z. B. Wortzahl anpassen), bis die Prüfung besteht.
8. **Profil:** die neue Arbeit in der Ergebnistabelle von `profil.md` mit „offen“ eintragen.
9. Committen (eine Nachricht auf Deutsch) und kurz berichten: Aufbau, Annahmen, gebaute Dateien.
10. **Lernplan anbieten:** Die Familie lernt etwa 4 Tage vor der Arbeit jeden Tag ein bisschen.
    Den Lernplan mit `/lernplan` vorschlagen (siehe CLAUDE.md, „So lernen wir“).
