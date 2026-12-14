[← Contributors](README.md)

# Aylin Rasul Cervino

## Meta-Goals

### Target grade

Meine angestrebte Note ist im guten Einserbereich.

### Personal goals

 Mein Ziel ist es, am Ende des Projekts mein theoretisches Wissen anwenden und verknüpfen zu können. Insbesondere möchte ich technisch sauber sowie realitätsgetreu Arbeiten und dabei so viel wie möglich über wichtige Programmier-Prinzipien mitnehmen.
 Da meine Stärke eher im Backend liegt und es mir schwer fällt, andere Aspekte zu priorisieren, möchte ich mir Mühe geben und mir Gedanken machen, um an meinen Defiziten zu arbeiten.

---

## Eidesstattliche Erklärung

__Aylin Rasul C., Matrikelnr.: 77206469981__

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

### Feature: Konto (Registrierung, Login, Zugriffsschutz)

Ich habe das Feature "Konto" vertikal von der DB bis ins Frontend umgesetzt.

- **Datenbank:** Tabellen `user ` und `dormitory`, Stammdaten mit gehashten Wohnheim-Codes, `is_verified` für die Email-Bestätigung
- **Formulare:** `RegistrationForm` und `LoginForm`mit Validierung per Uni-Email, Passwortlänge, Passwortbestätigung, Bereinigung der Eingabe, reservierter Username `deleted_`
- **Backend:** Route `/register`, `/login` , `/logout`, Passwort- und Codeprüfung, Session verlängern durch "Anmeldung speichern", Bestätigungslink mit signiertem Token und Versand per Flask-Mail
- **Zugriffsschutz:** `auth.py` mit `load_logged_in_user` und dem Decorator `@login_required`
- **Frontend:** Templates für meine jeweiligen Routen `register.html`, `login.html`, Mitwirken am Master-Layout `layout.html`, statische Seiten `datenschutz.html`, `impressum.html`

### Walkthrough
**Voraussetzung:** App läuft lokal (siehe [README](../../README.md#setup))

**1. Zugriffsschutz**
1. Ohne Login `http://127.0.0.1:5000/anfragen` aufrufen
2. → Weiterleitung zum Login mit der Meldung "Bitte zuerst einloggen". In der Navigation stehen nur "Login" und "Registrieren"

**2. Registrierung: Unhappy**
1. Auf "Registrieren" klicken
2. Als Username **deleted_user1** eingeben → "Dieser Username ist nicht erlaubt."
3. Mit einer privaten E-Mail (**test@gmail.com**) absenden → "Bitte deine Uni-Email verwenden!"
4. Einen falschen Wohnheim-Code eingeben (**Eich-MtW3-2UöO**) → "Falscher Wohnheim-Code"
5. Unterschiedliche Passwörter oder ein Passwort mit weniger als 8 Zeichen eingeben → Fehlermeldungen

**3. Registrierung: Happy**
1. Gültigen usernamen eingeben
2. Uni-Email eingeben (**@hwr-berlin.de** ist explizit erlaubt)
3. Als Wohnheim z.B. **Wohnheim Oberfeldstraße (Victor Jara)** auswählen
4. Wohnheim-Code eingeben **Ober-ahWJ-4rTd** (*weitere Wohnheim-Codes [hier](../../README.md#test-zugänge))
5. Gültige Passwörter eingeben
6. Email-Postfach prüfen, Verifizierungslink klicken (ohne `.env` wird der Link im Terminal ausgegeben: `Verifizierungslink: ...`). Login vor der Bestätigung → "Bitte bestätige deine E-Mail Adresse."
7. Mit den angelegten Daten erfolgreich einloggen

**4. Login**
1. Mit falschem Passwort einloggen → "Email oder Passwort ist falsch."
2. Mit korrekten Daten einloggen und Häkchen bei "Anmeldung Speichern" setzen → "Erfolgreich eingeloggt"
3. Browser schließen und wieder öffnen (bei gesetztem Häkchen) → weiterhin eingeloggt

**5. Logout**
1. Auf "Logout" klicken → "Du wurdest ausgeloggt"
2. `/anfragen` erneut aufrufen → Weiterleitung zuum Login mit "Bitte zuerst einloggen."

### Proof of Ownership

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Datenmodell und ERD (User, Dormitory, PostHelper)  |  [494728e](https://github.com/aylinRsl/FSWD-Team3/commit/494728ed87954810e61435e1259ebb074416bdf2), [55c0cf1](https://github.com/aylinRsl/FSWD-Team3/commit/55c0cf1) | [Mermaid Quelle 1](https://mermaid.js.org/syntax/entityRelationshipDiagram.html), [Mermaid Quelle 2 (Video), ab 21:00 Min.](https://www.youtube.com/watch?v=aMMDMQvSzmc) |
| Stammdaten (Dorms, Kategorien), Wohnheim Dropdown bei Register  | [e3feb46](https://github.com/aylinRsl/FSWD-Team3/commit/e3feb469f644036d359623136ed90a777f4cce33) | [FSWD Notebook, Abschnitt 2.3](https://hwrberlin.github.io/fswd/user-interfaces.html#23-another-example-form-to-edit-a-to-do-item), [Idee aus Reddit r/flask: Populating select field in forms](https://www.reddit.com/r/flask/comments/semnrv/populating_select_field_in_forms/) |
| Wohnheim-Codes als scrypt-Hashes  | [d922aa9](https://github.com/aylinRsl/FSWD-Team3/commit/d922aa9) | [Video: How NOT to Store Passwords!](https://www.youtube.com/watch?v=8ZtInClXe1Q), [DD03 Wohnheim-Codes](../design-decisions/AylinRC/dd-03.md), [Werkzeug - Security Helpers](https://werkzeug.palletsprojects.com/en/stable/utils/#module-werkzeug.security) |
| Master-Layout angefangen, Formulare (WTForms, Bootstrap) | [477422b](https://github.com/aylinRsl/FSWD-Team3/commit/477422b), [e59bd61](https://github.com/aylinRsl/FSWD-Team3/commit/e59bd61) | [FSWD Notebook User interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), [Flask Tutorial Videoreih Part 3 - Forms and User Input](https://www.youtube.com/watch?v=UIJKdCIEXUQ&list=PL-osiE80TeTs4UjLw5MM6OjgkjFeUxCYH&index=3&t=2327s) |
| Uni Domain validator | [71d2d0a](https://github.com/aylinRsl/FSWD-Team3/commit/71d2d0ad6e01fc4d41bcc9d0cb409fbec6c6b273) | KI-Verzeichnis Nr. 2, 7 - Liste der Domains, [Flask Tutorial Videoreihe Part 6 User Authentication](https://www.youtube.com/watch?v=CSHx6eCkmv0&list=PL-osiE80TeTs4UjLw5MM6OjgkjFeUxCYH&index=6&t=2093s) |
| Logout, Templates | [caffafb](https://github.com/aylinRsl/FSWD-Team3/commit/caffafb797b3cf504831dc15890737763057fa36) | [Flask Documentation - Blueprints and Views](https://flask.palletsprojects.com/en/stable/tutorial/views/) |
| Login-Validierung, `login_required` | [46c945a](https://github.com/aylinRsl/FSWD-Team3/commit/46c945a15f20ad8fda5e278f78e32a3b512b6a35), [7b1e01d](https://github.com/aylinRsl/FSWD-Team3/commit/7b1e01d66f1fcc39f9c41a5a2af8206feabcaa06) | [Auch Flask Documentation - Blueprints and Views](https://flask.palletsprojects.com/en/stable/tutorial/views/), [Python Decorators Guide](https://www.geeksforgeeks.org/python/python-decorators-a-complete-guide/)   |
| `auth.py`ausgelagert | [964ef5b](https://github.com/aylinRsl/FSWD-Team3/commit/964ef5be03f7661df003e32db2f2cd793ad8f62e) | -- |
| Leerzeichen-Filter für Email (nach Fehlern beim Testen) | [a3aecd8](https://github.com/aylinRsl/FSWD-Team3/commit/a3aecd84ecffb80f903b0815becc7686836b2c05) | [WTForms Documentation - Fields](https://wtforms.readthedocs.io/en/main/fields/), [FSWD Notebook, Abschnitt 2.1 Lambda](https://hwrberlin.github.io/fswd/python-pt2.html#21-lambda-expressions-functions-without-a-name) |
| "Anmeldung Speichern" session Persistence | [5305ece](https://github.com/aylinRsl/FSWD-Team3/commit/5305ece95ed5b3a84e12227fdea58720580599e6) | [Flask Documentation - API ](https://flask.palletsprojects.com/en/stable/api/#flask.session.permanent)|
| Email-verification bei der Registrierung | [c8366c1](https://github.com/aylinRsl/FSWD-Team3/commit/c8366c1f69eed14d12e5119b0d946400e0c9b8a2) | [ItsDangerous Dokumentation - Signing With Timestamps](https://itsdangerous.palletsprojects.com/en/stable/timed/), [Flask Mail Dokumentation](https://flask-mail.readthedocs.io/en/latest/), [Flask Dokumentation - handling users](https://exploreflask.readthedocs.io/en/latest/users.html),  [Video: Flask-Mail Tutorial](https://www.youtube.com/watch?v=OlVwN2THs3U) |
| DD-04 E-Mail-Verifizierung (Optionen abgewogen, Entscheidung dokumentiert) | [6b87e6e](https://github.com/aylinRsl/FSWD-Team3/commit/6b87e6e) | -- |
| Username `deleted_` für Registrierung gesperrt (reserviert für gelöschte Konten), weitere Uni-Domains ergänzt | [2c84a3c](https://github.com/aylinRsl/FSWD-Team3/commit/2c84a3c) | [WTForms Documentation - Custom Validators](https://wtforms.readthedocs.io/en/main/validators/#custom-validators) |
| Prototyp der Alternative "Registrierung ohne Wohnheim-Code" für DD-03 (Branch `dd-03-no-dorm-codes`, nicht gemergt) | [2cf60fe](https://github.com/aylinRsl/FSWD-Team3/commit/2cf60fe) | -- |


### Other Activities
| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Statische Seiten Datenschutz, Impressum | [05a3217](https://github.com/aylinRsl/FSWD-Team3/commit/05a32173c3221b8d68e584433d8d1b006b70de71) | [eRecht 24 Impressumspflicht](https://www.e-recht24.de/artikel/datenschutz/209.html#2), [Datenschutz Generator](https://datenschutz-generator.de/) |
| `colors.css` Farbschema, Footer mit Links für statische Seiten | [caffafb](https://github.com/aylinRsl/FSWD-Team3/commit/caffafb797b3cf504831dc15890737763057fa36) | KI Verzeichnis Nr. 3  |
| `app.py` aufgeräumt, kommentiert  | [2f18b54](https://github.com/aylinRsl/FSWD-Team3/commit/2f18b54af14ddff464b4ef3a229d47f8f8639779) | -- |
| `posts.py` angepasst, doppelte Login Logik entfernt | selber Commit wie oben [964ef5b](https://github.com/aylinRsl/FSWD-Team3/commit/964ef5be03f7661df003e32db2f2cd793ad8f62e) | -- |
---

## Portfolio Ownership

I owned Portfolio **D** in our **4-person** team.

| Portfolio Task | Proof |
| :-- | :-- |
| **Product Rules** | |
| Regeln für die Registrierung: nur Uni-E-Mail-Adressen, Wohnheim-Code pro Wohnheim | [71d2d0a](https://github.com/aylinRsl/FSWD-Team3/commit/71d2d0a), [d922aa9](https://github.com/aylinRsl/FSWD-Team3/commit/d922aa9), [DD-03 Wohnheim-Codes](../design-decisions/AylinRC/dd-03.md) |
| Rechtliche Seiten: Datenschutzerklärung und Impressum | [05a3217](https://github.com/aylinRsl/FSWD-Team3/commit/05a3217) |
| Community-Richtlinien angelegt (Inhalt: Miriam Kouweider) | [caffafb](https://github.com/aylinRsl/FSWD-Team3/commit/caffafb) |
| Regeln für Helfer\*innen und Privatchat festgelegt | [DD-01 Privatchat](../design-decisions/AylinRC/dd-01.md), [DD-02 post_helper](../design-decisions/AylinRC/dd-02.md) |
|  |  |
| **Documentation Quality** | |
| Datenmodell beschrieben, ERD als Mermaid-Diagramm, an Implementierung angepasst | [494728e](https://github.com/aylinRsl/FSWD-Team3/commit/494728e), [55c0cf1](https://github.com/aylinRsl/FSWD-Team3/commit/55c0cf1), [71d2d0a](https://github.com/aylinRsl/FSWD-Team3/commit/71d2d0a) |
| Design-Decision-Struktur und -Übersicht gepflegt | [494728e](https://github.com/aylinRsl/FSWD-Team3/commit/494728e), [46b73ec](https://github.com/aylinRsl/FSWD-Team3/commit/46b73ec), [2fd8f9a](https://github.com/aylinRsl/FSWD-Team3/commit/2fd8f9a) |
| Assets-Übersicht und KI-Prompt-Verzeichnis angelegt | [71d2d0a](https://github.com/aylinRsl/FSWD-Team3/commit/71d2d0a), [bd634c9](https://github.com/aylinRsl/FSWD-Team3/commit/bd634c9), [c4e4194](https://github.com/aylinRsl/FSWD-Team3/commit/c4e4194) |
| Product Discovery: Umfrage-Auswertung, Solution Elements, Tests-Vorlage | [35384a7](https://github.com/aylinRsl/FSWD-Team3/commit/35384a7), [b067bb6](https://github.com/aylinRsl/FSWD-Team3/commit/b067bb6), [9b57bcf](https://github.com/aylinRsl/FSWD-Team3/commit/9b57bcf) |
|  |  |
| **Repository Delivery** | |
| Genau eine SQLite-Datei in Repo hinzugefügt (`.gitignore` angepasst), Test-User angelegt | [04af84f](https://github.com/aylinRsl/FSWD-Team3/commit/04af84f), [9754ff9](https://github.com/aylinRsl/FSWD-Team3/commit/9754ff9) |
| Abhängigkeiten in `requirements.txt` gepflegt | [d922aa9](https://github.com/aylinRsl/FSWD-Team3/commit/d922aa9) |
| Repo aufgeräumt: versehentlich committete Datei entfernt, fehlerhaften Commit rückgängig gemacht | [8b31e09](https://github.com/aylinRsl/FSWD-Team3/commit/8b31e09), [7bad1fd](https://github.com/aylinRsl/FSWD-Team3/commit/7bad1fd) |

---

## Design Decisions that I led

- [01: Privatchat](../design-decisions/AylinRC/dd-01.md)
- [02: Speicherung der post_helper in der DB](../design-decisions/AylinRC/dd-02.md)
- [03: Wohnheim-Codes](../design-decisions/AylinRC/dd-03.md)
- [04: E-Mail Verifizierung beim Registrieren](../design-decisions/AylinRC/dd-04.md)

---

## AI Directory

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  | Claude | Liste der Studierendenwohnheime | database.py | "Liste aller berliner STW Studiwohnheimen." |
| 02  | Claude | Liste der Uni-Domains | forms.py | "Gebe mir eine Liste der Uni-Domains von berliner Unis deren Studentinnen in STW Studierendenwohnheimen wohnen können aus" |
| 03  | Claude | Hex Codes für Farben | colors.css | Bitte verschiedene Grüntöne als Hex ausgeben |
| 04  | Claude | Überprüfen, ob der DB Entwurf richtig ist | ursprüngliches RM | [Tabellen eingefügt] ist das richtig (abgesehen von unvollständig) wenn ja/nein, warum? |
| 05  | Claude | Suchanzeigen erstellen | Anzeigen-Feed | bitte 15 beispielhafte Suchanzeigen für folgende Kategorien erstellen: [Screenshot der Kategorien]  |
| 06  | Claude | "Ich biete" Anzeigen erstellen | Anfragen-Feed | 15 "ich biete" anzeigen |
| 07  | Claude | Aufbau der Uni-Emails | Test-User Accounts| zeige mir bitte kurz den aufbau der email adressen der verschiedenen uni-domains, die in STW Wohnheimen wohnen können. z.B. vorname.nachname@zedat.fu-berlin.de oder so|
| 08 | Claude | Weitere Anfragen für Test-User erstellen | Anfragen-Feed  | Bitte mehr "ich suche" und "ich biete" Anfragen in unterschiedlichen Stilen |
| 09 | Claude | Vor der Abgabe Repo überprüfen | GitHub repository|  bitte durchgehen und grobe Fehler aufzeigen, die wir übersehen haben, insbesondere da ich gerade einen branch gemerged habe (email verifizierung - da funktioniert alles, habe ich getestet)|
