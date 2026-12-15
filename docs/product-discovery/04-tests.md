[← Product Discovery](README.md)

# Tests

## Testvorgehen

- **Datum:** Stand vom 11.12.2026 vor Einführung der E-Mail-Verifizierung [siehe DD-04 ](../design-decisions/AylinRC/dd-04.md)
- **Durchführende Person:** Miriam K.
- **Was wurde getestet:** Funktion, Benutzerfreundlichkeit und ob alle Kernfunktionen funktionieren. 
- **Mit wem:** Mohammed K. (fachfremde Person ohne Vorkenntnisse über das Projekt, verfügt über eine der zugelassenen Uni-E-Mails). Dadurch soll überprüft werden, ob die Anwendung auch für Personen, die sie zum ersten Mal nutzen, verständlich und intuitiv bedienbar ist. 

<br>

**Aufgaben:**
1. Registriere dich mit deiner Uni Email und dem Wohnheim-Code.
2. Erstelle eine Anfrage, z.B. "Suche Bohrmaschine".
3. Öffne die Anfragenübersicht.
4. Filtere deine Beiträge nach deiner ausgewählten Kategorie.
5. Probiere eine andere Kategorie aus, um die Anwendung zu überprüfen.
6. Suche eine Anfrage und schreibe der Person. 
7. Bearbeite deine Anfrage, überprüfe ob sie sich verändert hat.
8. Markiere deine Anfrage als erledigt.
9. Überprüfe ob deine Anzeige wirklich nicht mehr angezeigt wird. 

<br>

## Ergebnisse

| Aufgabe | Erwartetes Ergebnis |Beobachtung/ Feedback | Änderung daraufhin |
| --- | --- | --- | --- |
| Registrieren | Weiterleitung zum Login mit dem Hinweis: "Registrierung erfolgreich. Bitte einloggen." | Funktioniert wie erwartet | keine |
| Anfrage erstellen | Anfrage wird erfolgreich erstellt| Funktioniert wie erwartet. Der Tester empfand das Formular als sehr übersichtlich und intuitiv. Zitat: "Ich konnte meine Anfrage schnell rausschicken"|keine |
|Anfragenübersicht aufrufen | Alle offenen Beiträge des Wohnheims werden angezeigt, auch die neu erstellte Anfrage. |Nach der Fehlerbehebung **(1)** funktioniert die Übersicht wie erwartet. Der Tester empfand die direkte Auswahl der Kategorien als unkompliziert, da die Beiträge mit einem einzigen Klick gefiltert werden können, ohne eine Umfangreiche Filtermaske ausfüllen zu müssen. Kritik: "Warum kann ich mit mir selbst chatten?" | "Jetzt chatten" bei eigenen Beiträgen ausblenden [be51661](https://github.com/aylinRsl/FSWD-Team3/commit/be51661e1a207b31ae75ce35eb09d38d8a2e7812)|
| Beiträge nach Kategorie filtern | Nur die Beiträge der ausgewählten Kategorie werden angezeigt | Funktioniert wie erwartet. | keine|
| Kategoriefilter ändern| Der zuvor erstellte Beitrag wird nicht mehr angezeigt und es werden auch nur Beiträge der jeweiligen Kategorie angezeigt | Funktioniert wie erwartet| keine|
| Mit einer Person chatten | Nachricht wird erfolgreich übermittelt| Funktioniert wie erwartet | keine |
| Anfrage bearbeiten | Veränderungen werden angezeigt |Funktioniert wie erwartet | keine |
| Anfrage als erledigt markieren| Anfrage wird nicht mehr in der Anfragenübersicht angezeigt |Funktioniert wie erwartet. Besonders positiv empfand der Tester die Funktion, dass man die Anfrage wieder öffnen kann, falls eine Person kurzfristig abspringt, ohne dass man nochmal alles neu schreiben muss. Anmerkung: "Als erledigt markieren" eine andere Farbe geben, grau geht etwas unter |Farbe wurde von Grau auf Grün geändert [cdb6c25](https://github.com/aylinRsl/FSWD-Team3/commit/cdb6c256b799bd68144ed6c2eeb0c173252c8611)|
| Anfragenübersicht erneut aufrufen| Erledigte Anfrage wird nicht mehr angezeigt. | Funktioniert wie erwartet| keine|

<br>
<br>

**Weitere Anmerkungen**

Der Tester konnte die Anwendung selbständig und ohne Unterstützung bedienen. Ihm wurde lediglich der Wohnheimcode mitgeteilt und das Wohnheim vorgegeben, in dem bereits Beiträge vorhanden sind. Und wo ich selbst ein Account habe, um die Chatfunktion testen zu können.

<br>

**Positiv aufgefallen** 

Der Tester empfand die Anwendung als intuitiv und leicht verständlich. Durch die Startseite wurde schnell klar, welchen Zweck die Anwendung erfüllt. Die übersichtliche Gestaltung "ohne viel Schnick Schnack" wurde besonders gelobt. Darüber hinaus fand er die Idee der Anwendung sinnvoll.

<br>

**Kritik und Verbesserungsvorschläge** 

1. Die Schrift in der Navigationsleiste und auf der Startseite empfand der Tester als etwas zu klein. Nutzerfeedback wurde umgesetzt [d53a13e](https://github.com/aylinRsl/FSWD-Team3/commit/d53a13efec1688bc8d060cf19809b4c986bda11d)

2. Der Tester fragte nach einer "Passwort vergessen" Funktion. Diese Funktion ist bisher nicht Bestandteil des festgelegten App Scope. Die Anwendung könnte jedoch in Zukunft erweitert werden.

<br>
<br>

**(1)*** Zu Beginn des Nutzertests trat eine Fehlermeldung auf, als der Tester die Anfragenübersicht öffnen wollte. Nach der ersten Korrektur fiel mir auf, dass die Kategoriennamen nicht mehr angezeigt wurden. Beide Fehler waren durch eine kurz vor dem Nutzertest vorgenommene Optimierung der SQL-Abfrage entstanden. Ich hatte die Anwendung vergessen erneut zu prüfen. Die Fehler wurden während des Nutzertests behoben (siehe [bbae42c](https://github.com/aylinRsl/FSWD-Team3/commit/bbae42cf387b7d426acd06c5d25b7d6e70845281))


