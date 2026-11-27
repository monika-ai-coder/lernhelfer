---
description: Ergebnis einer Arbeit und Fehlerschwerpunkte erfassen und ins Profil übernehmen
argument-hint: <kind> <fach>-lk<n>  (danach Punkte je Aufgabe, Note, Fehler)
---

Werte eine geschriebene Arbeit aus. Angaben: $ARGUMENTS

Halte dich an alle Regeln in CLAUDE.md. Ablauf:

1. **Klären:** Kind und Arbeit. Frag nach Datum, Punkten je Aufgabe, Gesamtpunkten, Note und
   auffälligen Fehlern, falls sie fehlen. Fotos der Arbeit nur lesen, nie speichern;
   Fehler als Text zusammenfassen (Beispielwörter sind in Ordnung).
2. **`ergebnis.md`** im Ordner der Arbeit schreiben: Datum, Punkte, Note, Tabelle
   „Aufgabe | erreicht | möglich“, Fehlerschwerpunkte mit Beispielen.
3. **`aufbau.md`** ergänzen: bisher angenommene Punkte durch die echten ersetzen und
   „Annahme“ dort entfernen. Ebenso in `lehrwerke/<lehrwerk>/lernkontrollen-uebersicht.md`
   unter „Bekannte Punkte“ eintragen, damit spätere Probearbeiten stimmen.
4. **`kinder/<kind>/profil.md`** aktualisieren: Zeile in der Ergebnistabelle,
   neue Fehlerschwerpunkte oben in die Liste, behobene Schwerpunkte durchstreichen
   (z. B. wenn die passende Aufgabe jetzt volle Punkte hatte).
5. **Vorschlag:** 2–3 gezielte Übungen zu den Schwerpunkten nennen und anbieten,
   sie mit `/uebungen` zu erzeugen.
6. `python3 scripts/pruefen.py`, committen und kurz berichten.
