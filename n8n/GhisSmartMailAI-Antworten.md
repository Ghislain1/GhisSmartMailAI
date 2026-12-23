# GhisSmartMailAI: Antworten zu den Aufgaben N8N-01 bis N8N-06

Stand: 23.12.2026, Version 7 (alle sechs Aufgaben). Workflow-Datei: `ghis-smart-mail-ai.json`, im Repository unter `n8n/workflows/` (Workflow-Version 2).

**Kurzfassung:** Ein einziger n8n-Workflow löst alle sechs Aufgaben. Eine Vorgabe ist anders umgesetzt: Die Einordnung in N8N-01 läuft direkt in n8n und nicht über Backend oder MCP-Server. Geprüft ist alles nur mit simuliertem Outlook und simulierter KI, nicht mit einem echten Postfach.

## N8N-01 Mail-Triage

**Aufgabe:** Bei neuer Mail starten, sie einordnen und nach Kategorie verteilen.

**Antwort:** Der Workflow fragt Outlook alle 5 Minuten ab und startet für jede Mail eine eigene Ausführung. Eine KI bestimmt Kategorie, Zusammenfassung, Aufgaben, Frist und Dringlichkeit. Eine feste Regel berechnet daraus 0 bis 100 Punkte. Eine Weiche mit fünf Ausgängen verteilt die Mail.

| Abnahmekriterium | Stand | Umsetzung |
| --- | --- | --- |
| Auslöser reagiert auf neue Mails | erfüllt | „Neue Mail im Posteingang“, „Je Mail eigene Ausführung“ |
| Kategorie bestimmt den Zweig | erfüllt | „Nach Kategorie verteilen“ |
| Ablauf in n8n sichtbar | erfüllt | Liste der Ausführungen in n8n |
| Beschreibung: Einordnung über Backend oder MCP | **abweichend** | „KI: Mail auswerten“ und „Priorität berechnen“ in n8n |

**Grund der Abweichung:** Das Backend bot beim Bau nur `/health` und `/settings`. Inzwischen gibt es auch `/api/mails`, aber nur mit Beispieldaten und ohne eigene Einordnung. Der MCP-Server läuft über stdio und ist für n8n nicht direkt über das Netz erreichbar.

**Punkteregel:** Dringlichkeit laut KI mal 4, Handlungsbedarf +25, Termin +10, als wichtig markiert +10, wichtiger Absender +25, Schlüsselwort +10, Frist in höchstens 2 Tagen +20 oder in höchstens 7 Tagen +10. Ab 60 gilt die Priorität als hoch, ab 35 als mittel. Newsletter und Verdacht auf Spam oder Phishing bekommen immer 0.

## N8N-02 Benachrichtigung bei hoher Priorität

**Aufgabe:** Über Teams, Slack oder E-Mail melden, wenn eine wichtige Mail eintrifft.

**Antwort:** Die Meldung kommt per E-Mail. Handlungsbedarf wird immer gemeldet, Termin und Info nur bei hoher Priorität.

| Abnahmekriterium | Stand | Umsetzung |
| --- | --- | --- |
| Absender, Betreff, Priorität, Link | erfüllt | „Benachrichtigung bauen“ |
| Keine doppelten Meldungen | erfüllt | „Nur wenn noch nicht verarbeitet“ und „Mail vormerken“ |

**Grenze:** Scheitert das Senden dreimal, wird die Meldung nicht von selbst nachgeholt. Der Lauf muss in n8n wiederholt werden.

## N8N-03 Automatisch markieren und verschieben

**Aufgabe:** Outlook-Kategorie oder Ordner nach Einordnung und Regeln setzen.

**Antwort:** Jede ausgewertete Mail bekommt eine Outlook-Kategorie wie „AI: Handlungsbedarf“. Verschoben wird sie nur, wenn für die Kategorie ein Ordner eingetragen ist.

| Abnahmekriterium | Stand | Umsetzung |
| --- | --- | --- |
| Mails markiert oder verschoben | erfüllt | „Kategorie in Outlook setzen“, „In Ordner verschieben“ |
| Zuordnung einstellbar | erfüllt | `config.kategorien` im Knoten „Konfiguration“ |
| Fehler wiederholt und festgehalten | erfüllt | 3 Versuche, dann „Ablagefehler festhalten“ |

**Grenze:** Nach dem Import ist kein Ordner eingetragen. Der Workflow verschiebt also zunächst nichts.

## N8N-04 Tagesübersicht

**Aufgabe:** Nach Zeitplan eine Übersicht ungelesener Mails und offener Aufgaben senden.

**Antwort:** Die Übersicht kommt täglich um 07:30 Uhr (Europe/Berlin). Neu in Workflow-Version 2: Sie lässt sich über ein Formular sofort starten.

| Abnahmekriterium | Stand | Umsetzung |
| --- | --- | --- |
| Läuft nach Zeitplan | erfüllt | „Täglich um 07:30“ |
| Zahlen, Wichtigstes, offene Aufgaben | erfüllt | „Übersicht erstellen“ |
| Leerer Tag berücksichtigt | erfüllt | Eigener Text: „Keine neuen Mails in den letzten 24 Stunden und nichts offen.“ |

**Grenze:** Offen ist eine Aufgabe nur, solange die Mail ungelesen ist oder eine Antwort auf Freigabe wartet. Gelesene, unerledigte Mails fehlen.

## N8N-05 Antwort nur nach Freigabe

**Aufgabe:** Vor dem Senden einer KI-Antwort die Zustimmung eines Menschen einholen.

**Antwort:** Du bekommst den Entwurf per E-Mail mit einem Formular. Dort kannst du den Text ändern und „Senden“ oder „Nicht senden“ wählen.

| Abnahmekriterium | Stand | Umsetzung |
| --- | --- | --- |
| Entwurf geht zur Freigabe | erfüllt | „Freigabe einholen“ |
| Senden nur nach klarer Zustimmung | erfüllt | „Ausdrücklich freigegeben?“ |
| Ablehnung beendet den Ablauf | erfüllt | „Status: nicht gesendet“, auch nach 3 Tagen ohne Reaktion |

**Grenze:** Der Freigabe-Link funktioniert nur dort, wo dein n8n erreichbar ist. Wer die Freigabe-Mail hat, kann freigeben.

## N8N-06 Fehlerbehandlung

**Aufgabe:** Fehlgeschlagene Ausführungen melden und erklären, wie man sie wiederholt.

**Antwort:** Ein Fehler-Auslöser im selben Workflow schickt eine E-Mail mit Workflow, Knoten, Fehler, Zeitpunkt und Link zur Ausführung.

| Abnahmekriterium | Stand | Umsetzung |
| --- | --- | --- |
| Meldung mit Workflow, Fehler, Zeitpunkt | erfüllt | „Fehler im Workflow“, „Fehlermeldung bauen“ |
| Wiederholen und Abschalten beschrieben | erfüllt | In jeder Fehlermeldung und hier |

**Wiederholen:** Ausführung in n8n öffnen, Ursache beheben, dann „Retry“ wählen. Bei „Antwort senden“ vorher in „Gesendete Elemente“ prüfen, ob die Antwort schon raus ist.
**Abschalten:** Workflow in n8n deaktivieren.

**Grenze:** Die Meldung nutzt selbst Outlook. Fällt Outlook aus, kommt sie nicht an. Läufe, die du im Editor von Hand startest, lösen keine Meldung aus.

## Workflow starten

- Tagesübersicht: <http://localhost:5678/form/ghis-start>. Der Workflow muss importiert, eingerichtet und aktiv sein.
- Triage: läuft bei aktivem Workflow von selbst.
- Der Link `http://localhost:5678/entity-not-found/workflow` ist die Fehlerseite von n8n für einen nicht gefundenen Workflow und startet nichts.
- Das Startformular hat keinen Passwortschutz. Ist n8n aus dem Internet erreichbar, sollte es abgesichert werden.

## Einrichten

1. Eine ältere aktive Version deaktivieren, sonst wird jede Mail doppelt verarbeitet.
2. `ghis-smart-mail-ai.json` in n8n importieren.
3. Knoten „Einmalig ausführen“ starten. Er legt die Tabelle `ghis_mails` an.
4. In allen Outlook-Knoten die Zugangsdaten wählen, im Knoten „KI-Modell“ den Anthropic-Schlüssel.
5. In „Konfiguration“ `postfach` und `benachrichtigungAn` eintragen.
6. Workflow aktivieren.

## Teststand

| Geprüft auf n8n 2.49.9, Outlook und KI simuliert | Workflow-Version |
| --- | --- |
| Alle fünf Kategorien, Verschieben mit und ohne Fehler, Ablehnen, Zeitablauf | 1 |
| Import, Triage, Meldung, Kategorie setzen, Doppelschutz, Start per Link, Freigabe mit Versand, Fehlermeldung | 2 |

Zwischen Version 1 und 2 unterscheiden sich die Notizen, die Anordnung, der neue Knoten „Start per Link“ und die dafür ergänzte Bedingung in „Welcher Auslöser?“.

**Offen:** echtes Postfach, echte KI mit echten Mails, Freigabe von einem anderen Gerät.

## Dateien

- `GhisSmartMailAI-Praesentation.html`: interaktive Präsentation mit Notizen und Vorlese-Knopf. GitHub zeigt HTML nur als Quelltext, also herunterladen und im Browser öffnen.
- `GhisSmartMailAI-Antworten.md`: diese Datei.
- `ghis-smart-mail-ai.json`: der Workflow zum Importieren in n8n.
