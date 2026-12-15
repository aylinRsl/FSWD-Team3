[← Contributors](README.md)

# Miriam Kouweider

## Meta-Goals

### Target grade

Mein Ziel ist es, das Modul erfolgreich abzuschließen mit einer sehr guten Note.

### Personal goals

Genauso wichtig wie die Note ist mir auch, die Inhalte wirklich zu verstehen, sodass ich nach Abschluss des Moduls eigenständig eine Website mit Datenbankanbindung entwickeln kann. Dabei möchte ich insbesondere die technischen Zusammenhänge wirklich verstehen, da diese Kenntnisse bereits bei mir auf der Arbeit eine wichtige Rolle spielen. Außerdem sehe ich das Modul als Chance, ein eigenes GitHub-Portfolio aufzubauen.

---

## Eidesstattliche Erklärung

**Miriam Kouweider, Matrikelnr.: 77207927994**

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert. 

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

---

## Vertical Feature Ownership

Ich habe das Feature "Anfragenübersicht und Filterung" vertikal von der DB bis ins Frontend umgesetzt. Angemeldete Bewohner\*innen können alle offenen Anfragen und Angebote ihres eigenen Wohnheims einsehen, diese nach vorgegebenen Kategorien filtern und über die Anfragenübersicht Kontakt zu den Ersteller\*innen aufnehmen.

- **Datenbank:** Abruf der Beiträge aus der Tabelle `/post` mithilfe von SQL. Tabellen `/category`, `/user` werden über Joins verknüpft, damit werden die zugehörigen Kategorien und Benutzernamen abgerufen.
- **Backend:** Implementierung der Route `/anfragen` in `/app.py`. Abruf der passenden Beiträge aus der Datenbank und Übergabe dieser an das HTML-Template. Bei ungültigen Kategorien wird man wieder zur ungefilterten Anfragenübersicht mit Warnung weitergeleitet.
- **Filterung:** Beschränkung der Beitragsanzeige auf das eigene Wohnheim, Filterung anhand vorgegebener Kategorien, Ausblenden abgeschlossener Beiträge. Auch werden die Beiträge chronologisch absteigend sortiert nach Erstellungsdatum.
- **Frontend:** Erstellung des Templates `/anfragen.html`. Dynamische Darstellung der Beiträge mittels Jinja, Unterscheidung zwischen Anfragen und Angeboten, Anzeige der Gegenleistung und des Erstellungsdatums.
- **UI-Gestaltung:** Erstellung des Templates `/anfragen.html` und `/layout.html`(diente als Grundlage für alle Seiten). Gestaltung der Beitragskarten und Kategorienavigation mittels Bootstrap und CSS, dynamische Hervorhebung der ausgewählten Kategorie, Anzeige eines Hinweises bei fehlenden Beiträgen sowie Einbindung der Kontaktaufnahme über den Chat.
- **Pagination:** Beiträge werden auf mehrere Seiten verteilt, pro Seite werden nur noch zehn Beiträge angezeigt.


### Walkthrough
**Voraussetzung:** App läuft lokal (siehe [README](../../README.md#setup))

**1. Zugriffsschutz**
1. Ohne Login `http://127.0.0.1:5000/anfragen` aufrufen
2. Weiterleitung zum Login  mit der Meldung "Bitte zuerst einloggen".

**2. Übersicht des eigenen Wohnheims**
1. Mit Test-Account 1 [siehe Testzugänge](../../README.md) einloggen und in der Navigation auf **"Anfragen"** klicken.
2. Es erscheinen alle offenen Anfragen ("Ich suche") und Angebote ("Ich biete an") aus dem eigenen Wohnheim, die neusten werden als erstes angezeigt. 
3. Jede Beitragskarte zeigt Titel, Art, Kategorie, Datum, Beschreibung, ggf. Gegenleistung und den Username der Ersteller\*in und über **"Jetzt chatten"** kann man direkt mit der jeweiligen Ersteller\*in Kontakt aufnehmen. Bei eigenen Beiträgen wird **"Jetzt chatten"** ausgeblendet.
4. Sind mehr als zehn Beiträge vorhanden, kann auf die nächste Seite geklickt werden.

**3. Filter nach Kategorie**
1. Auf **"Tools & Skills"** klicken.
2. Nur Beiträge dieser Kategorie werden angezeigt, der Button wird dunkelgrün hervorgehoben. Die URL lautet `anfragen?kategorie=Tools+%26+Skills`.
3. Falls es noch keine Beiträge in der Kategorie gibt, gibt es den Hinweis "Es gibt noch keine Beiträge."
4. Auf **"Alle"** klicken für die vollständige Übersicht, damit wird der vorherige Kategorienfilter zurückgesetzt.
5. Manuell eine Kategorie eingeben, die nicht existiert, z.B. über die URL `127.0.0.1:5000/anfragen?kategorie=Bücher`. 
6. Die Warnung "Diese Kategorie existiert nicht." erscheint und Nutzer wird zur ungefilterten Anfragenübersicht weitergeleitet.

**4. Beitrag erstellen**
1. Über **"+ Anfrage erstellen"** einen Beitrag in **"Tools & Skills"** anlegen.
2. Der Beitrag steht unter **"Anfragen"** ganz oben.

**5. Kontaktaufnahme**
1. In einem neuen privaten Browserfenster mit Test-Account 2 [siehe Testzugänge](../../README.md) einloggen und unter **"Anfragen"** beim Beitrag aus Schritt 4 **"Jetzt chatten"** klicken. Der Account befindet sich im selben Wohnheim.
2. Der Chat mit Test-Account 1 öffnet sich.

**6. Nur das eigene Wohnheim sichtbar**
1. Du kannst dich aus dem Browser aus Schritt 5 abmelden, logge dich mit dem Account Test-Account 3 ein [siehe Testzugänge](../../README.md)
2. Der Beitrag aus Schritt 4 ist dort nicht sichtbar.

**7. Erledigte Beiträge werden ausgeblendet**
1. Im Test-Account 1 unter **"Meine Beiträge"** auf **"Als erledigt markieren"** klicken.
2. Zurück zu **"Anfragen"** und dieser Beitrag wird nicht mehr angezeigt.

**8. Beiträge gelöschter Konten werden ausgeblendet**
1. Registriere ein neues Konto im Wohnheim **Haus Unger** (Wohnheim-Code: `Unge-0Yww-RZHA`) mit einer Uni-E-Mail und bestätige sie über den Link. Falls du bereits ein Konto in **Haus Unger** angelegt hast, kannst du dich auch damit einloggen. **Nicht Test-Account 1 oder Test-Account 2 löschen!**
2. Erstelle mit dem Account einen Beitrag.
3. Logge dich mit Test-Account 1 ein und überprüfe, ob der Beitrag unter **"Anfragen"** angezeigt wird.
4. Logge dich wieder mit dem neuen Konto ein und lösche es im Profil über **"Konto löschen"**.
5. Logge dich erneut mit Test-Account 1 ein. Der Beitrag des gelöschten Kontos wird nicht mehr angezeigt.

### Proof of Ownership

| Activities | Proof, e.g., git commits | Sources used | 
| :-- | :-- | :-- |
|HTML-Grundgerüst Anfrageseite (hardcodiert) | [4abe449](https://github.com/aylinRsl/FSWD-Team3/commit/4abe44994770ff727875a3a9cefb3f0895965d1e), [5b44c9](https://github.com/aylinRsl/FSWD-Team3/commit/5b44c9de20db736c68a998a0fdb92eda39e70e1b), [2dcf820](https://github.com/aylinRsl/FSWD-Team3/commit/2dcf820e79a0f58f7674ff12c9c0fd84569cde5b)|[Bootstrap Dokumentation (Card, Flex, Spacing, Borders, Background, Containers)](https://getbootstrap.com/docs/5.2/getting-started/introduction/), [Bootstrap Crash Kurs](https://www.youtube.com/watch?v=Jyvffr3aCp0)|
|CSS und Hervorhebung der ausgewählten Kategorie | [b41232d](https://github.com/aylinRsl/FSWD-Team3/commit/b41232d76827b5748ec3c388964142887958e493), [b578f38](https://github.com/aylinRsl/FSWD-Team3/commit/b578f389b00151e53465534776e87030130d564f)|[Jinja Dokumentation](https://jinja.palletsprojects.com/en/stable/), siehe KI-Verzeichnis 01|
|Abruf der Anfragen aus der Datenbank, Übergabe an das Template | [13d673d](https://github.com/aylinRsl/FSWD-Team3/commit/13d673d6b287c928251d335f1ad05ca28fb4dd6f)|-|
|Abruf der weiteren Daten aus der DB| [e73572e](https://github.com/aylinRsl/FSWD-Team3/commit/e73572ecd8fda69e742930594f2f68a6113eb974) |[Jinja Schleifen und Listen](https://edu.camuka.de/informatik/flask_kurs/flask--03-jinja-schleifen-und-listen/), [Jinja date](https://paradox.helpjuice.com/en_US/integration-center/comprehensive-jinja-date-and-time-format-specifiers)|
|Filterlogik, Anpassung der SQL-Query, Kategorienlinks|[d28c171](https://github.com/aylinRsl/FSWD-Team3/commit/d28c171e7dfbc1561b8ffb6c78bb59af9145cb33) |[Filterlogik](https://www.hintstoday.com/flask-fastapi-minimal-javascript-web-app-development/6/), [Bootstrap Dokumentation](https://getbootstrap.com/docs/5.2/getting-started/introduction/), siehe KI-Verzeichnis 03, 07|
|SQL-Query optimiert, genaue Spalten im Select ausgewählt |[9b28da7](https://github.com/aylinRsl/FSWD-Team3/commit/9b28da7c5e23261bc191b72036ef23247a9dd0c4)| -| 
|Fehlerbehebung in der SQL-Abfrage,`/anfragen.html` anpassen, aufgefallen während eines Nutzertests |[bbae42c](https://github.com/aylinRsl/FSWD-Team3/commit/bbae42cf387b7d426acd06c5d25b7d6e70845281)| -| 
|"Jetzt chatten" bei eigenen Beiträgen ausblenden, aufgrund von Nutzerfeedback|[be51661](https://github.com/aylinRsl/FSWD-Team3/commit/be51661e1a207b31ae75ce35eb09d38d8a2e7812), [Nutzertest](../product-discovery/04-tests.md)| -|
|Kategorien dynamisch aus der Datenbank laden|[39f9f75](https://github.com/aylinRsl/FSWD-Team3/commit/39f9f7521beef593c3e65f4154059d8878712581)| -|
|Bei ungültigen Kategorien Warnung und Weiterleitung zur ungefilterten Anfragenübersicht |[e52441c](https://github.com/aylinRsl/FSWD-Team3/commit/e52441cb5d58beb8de21061f519d8ed06cf6c91f)| -| 
|Pagination in Anfragenübersicht implementiert und Seitenkapazität fest auf zehn Beiträge begrenzt|[8a82d1d](https://github.com/aylinRsl/FSWD-Team3/commit/8a82d1d58eb83498ff57ccbae6d44c0e84abf2d8), [539ac1d](https://github.com/aylinRsl/FSWD-Team3/commit/539ac1d9e3960bfcefd56068a49a9f099d926bc4)| [How to use flask-paginate.](https://gist.github.com/mozillazg/69fb40067ae6d80386e10e105e6803c9)| 
|Fehlerbehebung bei Gegenleistung, dankeschön soll nicht leer bleiben dürfen|[256f873](https://github.com/aylinRsl/FSWD-Team3/commit/256f873503c179b552dfc2fbb469a2c39173f20d)| - | 

**Anmerkung:** Das [FSWD-Notebook](https://hwrberlin.github.io/fswd/) diente als Grundlage für alle Schritte. Zusätzlich verwendete Quellen sind in der jeweiligen Tabellenzeile aufgeführt.

---
### Other Activities
| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Statische Seiten Über uns, Community Richtlinien| [3a3accf](https://github.com/aylinRsl/FSWD-Team3/commit/3a3accf57a0a7023c2fb0f58d311a7bb83403f0b) | Aufbau von datenschutz.html übernommen|
|Einzelinterview mit Aron geführt| [7954705](https://github.com/aylinRsl/FSWD-Team3/commit/7954705958f8b325850fd6d6e9824eeac57eb86f) | -|
|Delete .DS_Store| [1e79524](https://github.com/aylinRsl/FSWD-Team3/commit/1e7952429f9f97df81b087ac9b49d4f7cf89c21f) | -|
|DS_Store in gitignore hinzufügen| [8ad329e](https://github.com/aylinRsl/FSWD-Team3/commit/8ad329e5d56c593a4d8f5a4da43fcacd0a92030e) | -|
|Create Tables vervollständigt + Datenbankanbindung angefangen| [c08019a](https://github.com/aylinRsl/FSWD-Team3/commit/c08019a6ba3e497b8f89213034afa9f98bcdd7b5) | [FSWD-Notebook](https://hwrberlin.github.io/fswd/), [Flask-Dokumentation](https://flask.palletsprojects.com/en/stable/tutorial/database/)|
|Datenbankanbindung, app.py & database.py vervollständigt| [d629045](https://github.com/aylinRsl/FSWD-Team3/commit/d6290450aa7b51bfc1098f744e4cf9a76300319a) | [FSWD-Notebook](https://hwrberlin.github.io/fswd/), Siehe KI-Verzeichnis 02|
|Logo hinzugefügt| [3750743](https://github.com/aylinRsl/FSWD-Team3/commit/3750743c29e1724e675e576b21b82ceae56a1a3a) | Siehe KI-Verzeichnis 05|
|Mitwirkung des Master-Layout `/layout.html` Navigationbar angepasst| [046ec37](https://github.com/aylinRsl/FSWD-Team3/commit/046ec37580ac2f65b855d26fb654352f7d7b619b) |[Bootstrap Dokumentation](https://getbootstrap.com/docs/5.2/getting-started/introduction/)|
|Mitwirkung des Master- Layout `/layout.html` CSS-Gestaltung| [4c828f5](https://github.com/aylinRsl/FSWD-Team3/commit/4c828f52d35f107713354477c29f8092a7b9b3f3) |[FSWD-Notebook](https://hwrberlin.github.io/fswd/), siehe KI Verzeichnis 01|
|Erstellung der Homepage| [1d91032](https://github.com/aylinRsl/FSWD-Team3/commit/1d9103226c214db7ce0ec69e35bc1b3a0cdc0fd0), [e52441c](https://github.com/aylinRsl/FSWD-Team3/commit/e52441cb5d58beb8de21061f519d8ed06cf6c91f) |[FSWD-Notebook](https://hwrberlin.github.io/fswd/), [Bootstrap Dokumentation](https://getbootstrap.com/docs/5.2/getting-started/introduction/), siehe KI Verzeichnis 04, 06|
|Anpassung der Schriftgrößen in 'style.css' aufgrund von Nutzerfeedback| [Nutzertest](../product-discovery/04-tests.md), [d53a13e](https://github.com/aylinRsl/FSWD-Team3/commit/d53a13efec1688bc8d060cf19809b4c986bda11d) |-|
|Entfernung der nicht verwendeten Tabelle `post_helper` aus `create_tables.sql` und Aktualisierung von Data-Model auf den aktuellen Implementierungsstand|[1baa628](https://github.com/aylinRsl/FSWD-Team3/commit/1baa6285c4b571d1c814e546a7c7be5f156e95e4) |-|


## Portfolio Ownership

I owned Portfolio **B** in our **4-person** team.

| Portfolio Task | Proof |
| :-- | :-- | 
| **App Scope**| |
|UI-Design aller Screens hochgeladen, vorher abgestimmt (am 30.10.) **Narin Edebali hat hauptsächlich das Ui-Design erstellt** | [db0fdcf](https://github.com/aylinRsl/FSWD-Team3/commit/db0fdcfc5b88eb0f9405aa934c6f08fd52759d42), [35941df](https://github.com/aylinRsl/FSWD-Team3/commit/35941dffb4185b3c8b8b11f7a3ce25a2a2994e7c) |
|Kategorien statt Suchleiste (Abweichung vom ursprünglichen UI-Entwurf) | [f2b12dc](https://github.com/aylinRsl/FSWD-Team3/commit/f2b12dc00aa2987267cf3d68c398c7dfc3b341e2), [d28c171](https://github.com/aylinRsl/FSWD-Team3/commit/d28c171e7dfbc1561b8ffb6c78bb59af9145cb33), [DD 01](../design-decisions/MiriamK/dd-01.md)| 
|ToDos festgelegt | [ebedd97](https://github.com/aylinRsl/FSWD-Team3/commit/ebedd9735b1bc270f790ac928e01df8e2709515d) |
|Technischen Umfang festgelegt: bei Plain SQL bleiben, kein Umstieg auf SQLAlchemy, um keine zusätzliche Technologie einzuführen | [f594f71](https://github.com/aylinRsl/FSWD-Team3/commit/f594f711962223773148ae0c731b448092c37ce8), [DD 02](../design-decisions/MiriamK/dd-02.md) |
|Doch für eine öffentliche Startseite entschieden  | [1d91032](https://github.com/aylinRsl/FSWD-Team3/commit/1d9103226c214db7ce0ec69e35bc1b3a0cdc0fd0), [DD 03](../design-decisions/MiriamK/dd-03.md)|
|Entscheidung für eine separate Startseite durch positives Nutzerfeedback gestützt | [Nutzertest](../product-discovery/04-tests.md), [03: Einführung der Startseite vor dem Login](../design-decisions/MiriamK/dd-03.md) |
|Potenzielle Erweiterung für die Zukunft durch eine "Passwort vergessen" Funktion anhand von Nutzerfeedback (Übersteigt unser App Scope)|[Nutzertest](../product-discovery/04-tests.md) |
|**Data Integration**| |
| Projekt-Setup (venv, Flask) eingerichtet | [225830f](https://github.com/aylinRsl/FSWD-Team3/commit/225830fd8dd825cb8f98072aa3a1d55fb0716eac) |
| `database.py` erstellt, `create_tables.sql` vervollständigt | [c08019a](https://github.com/aylinRsl/FSWD-Team3/commit/c08019a6ba3e497b8f89213034afa9f98bcdd7b5) |
| Datenbank angebunden| [d629045](https://github.com/aylinRsl/FSWD-Team3/commit/d6290450aa7b51bfc1098f744e4cf9a76300319a) |
| Entscheidung für Plain SQL statt SQLAlchemy |[f594f71](https://github.com/aylinRsl/FSWD-Team3/commit/f594f711962223773148ae0c731b448092c37ce8), [DD 02](../design-decisions/MiriamK/dd-02.md)|
|Beiträge aus der Datenbank geladen und ans Frontend übergeben | [197446e](https://github.com/aylinRsl/FSWD-Team3/commit/197446e), [13d673d](https://github.com/aylinRsl/FSWD-Team3/commit/13d673d) |
|Filter nach eigenem Wohnheim, Kategorie und Status (done ausgeblendet) | [d28c171](https://github.com/aylinRsl/FSWD-Team3/commit/d28c171) |
|JOINs auf `category` und `user` (Kategorie, Ersteller, Gegenleistung in Anfragen) | [e73572e](https://github.com/aylinRsl/FSWD-Team3/commit/e73572e) |
|Testdaten in die SQLite-Datenbank eingepflegt | [f594f71](https://github.com/aylinRsl/FSWD-Team3/commit/f594f71), [7ecdcde](https://github.com/aylinRsl/FSWD-Team3/commit/7ecdcde) |
|SQL-Query optimiert, nur die benötigten Spalten aus `post`, `category` und `user` ausgewählt| [9b28da7](https://github.com/aylinRsl/FSWD-Team3/commit/9b28da7c5e23261bc191b72036ef23247a9dd0c4) |
|`drop_tables.sql` an  `create_tables` angepasst, um eine fehlerfreie Neuinitialisierung der DB zu ermöglichen| [2046146](https://github.com/aylinRsl/FSWD-Team3/commit/2046146c1157640f0496d35bfa4f749f196a4342) |
|Tabelle `user` in `create_tables.sql` um das Attribut `status` erweitert | [6e4170d](https://github.com/aylinRsl/FSWD-Team3/commit/6e4170d53929c138279f5b3e510919f7827f7063) |
---

## Design Decisions that I led

- [01: Kategorien statt Suchleiste](../design-decisions/MiriamK/dd-01.md)
- [02: Bei Plain SQL bleiben oder auf SQL Alchemy wechseln](../design-decisions/MiriamK/dd-02.md)
- [03: Einführung der Startseite vor dem Login](../design-decisions/MiriamK/dd-03.md)


## AI Directory

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  | ChatGPT | Farben für CSS |colors.css  | "Gebe mir verschiedene Grüntöne und eine Cremefarbige Farbe für mein CSS aus" |
| 02  | ChatGPT | Secret-Key | app.py| "Ist es jetzt schon während der Datenbankanbindung sinnvoll einen secret key in app.py festzulegen (flask-anwendung) --> app. secret_key = "dev-secret-key" " |
| 03 | ChatGPT | Quelle für Filterlogik gesucht (Quelle: [HintsToday](https://www.hintstoday.com/flask-fastapi-minimal-javascript-web-app-development/6/))| app.py | "Kannst du mir ein paar Webseiten oder youtube videos empfehlen die erklären wie man eine dynamische Filterfunktion mit Python, Flask und SQLite implementiert? Ich verwende außerdem plain sql" |
| 04 | ChatGPT | Abstand entfernen | layout.html | "wie kann ich den unteren Abstand von der navbar zum Inhalt nur auf der Startseite entfernen, obwohl ich sie vom master layout Erbe" |
| 05 | Claude | Logo erstellen | Images |"Generiere mir dieses Logo (UI-Design), verwende dafür grüne Farben"|
| 06 | Claude |BildHomepage | Images |"Generiere mir eine Anfragenansicht für meine Homepage"|
| 07 | ChatGPT |Wohnheimfiltern | app.py |"Wie kann ich in Flask die Beiträge aus meiner Datenbank so filtern, dass nur Beiträge aus dem Wohnheim des angemeldeten Nutzers angezeigt werden?"|
| 08 | ChatGPT |Rechtschreibung| miriam-kouweider.md, dd-01 bis dd.03 (MiriamK), 04-test |"Überprüfe auf Grammatik und Rechtschreibfehler"|

