[← Contributors](README.md)

# Nârin Edebali

## Meta-Goals

### Target grade

Meine Zielnote für dieses Modul ist 1,3 -1,7.

### Personal goals

Mein persönliches Ziel ist es, meine Programmierkenntnisse zu verbessern und mehr praktische Erfahrungen in der Webentwicklung zu sammeln. Zudem habe ich noch nie mit Python gearbeitet somit lerne ich viel neues dazu. Außerdem möchte ich lernen, wie man gemeinsam in einem Team eine Webanwendung entwickelt und dabei mit Git und GitHub arbeitet. 


## Eidesstattliche Erklärung

**Nârin Edebali, Matrikelnr.: 77204697576**

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert. 

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.


## Vertical Feature Ownership
### Feature: Beiträge erstellen, bearbeiten und löschen (CRUD für Beiträge)
Ich habe das Feature „Beiträge“ vertikal von der Datenbank bis ins Frontend umgesetzt. Bewohner können eine Anfrage („Ich suche …“) oder ein Angebot („Ich biete an …“) erstellen, ihre eigenen Beiträge auf der Seite „Meine Beiträge“ ansehen und filtern, bearbeiten, als erledigt markieren und löschen. Nur die Person, die den Beitrag erstellt hat, darf ihn bearbeiten oder löschen.

- **Datenbank:** Zugriff auf die Tabelle `post` mit SQL (INSERT, SELECT, UPDATE, DELETE), Kategorien aus der Tabelle `category`
- **Formulare:** `PostForm` (Art, Titel, Beschreibung, Kategorie, Gegenleistung) mit Validierung, eigene Prüfung `validate_reward_note` (bei Geld muss ein Betrag angegeben werden), `ConfirmForm` für Status und Löschen
- **Backend:** Flask Blueprint `posts.py` mit den Routen `/beitraege/neu`, `/beitraege/meine`, `/beitraege/<id>/bearbeiten`, `/beitraege/<id>/status`, `/beitraege/<id>/loeschen`, Prüfung „nur eigene Beiträge“ (404 / 403)
- **Frontend:** Templates `posts/form.html` (Erstellen + Bearbeiten), `posts/my_posts.html`, `posts/delete.html` (Bestätigungsseite ohne JavaScript), Link „Meine Beiträge“ in `layout.html`, Links „+ Neue Anfrage“ / „+ Neues Angebot“ in `profile.html`

Mein Feature nutzt Teile aus dem Team: die Datenbankverbindung `get_db()` aus `database.py` (Miriam), `login_required` und den eingeloggten Benutzer `g.user` aus `auth.py` (Aylin), das Grundgerüst `layout.html` (Aylin, Nastasya, Miriam) und die Kategorien aus `insert_base_data.sql` (Aylin).

### Walkthrough

1. App starten (`flask run`), unter http://127.0.0.1:5000/register mit Wohnheim-Code registrieren und unter `/login` anmelden.
2. In der Navigation auf **„+ Anfrage erstellen“** klicken (URL: `/beitraege/neu?typ=request`).
3. Ohne Eingaben auf **„Anfrage veröffentlichen“** klicken → unter „Titel“ erscheint rot „Bitte gib einen Titel ein.“
4. Bei **„Gegenleistung“** den Punkt **„Kleiner Geldbetrag“** wählen und **„Details zur Gegenleistung“** leer lassen → Fehler „Bitte gib bei Geld kurz an, wie viel du anbietest.“
5. Formular vollständig ausfüllen (z. B. „Ich suche …“, Titel „Hilfe beim Möbelaufbau“, Kategorie „Wohnen & WG“) und absenden → grüne Meldung „Dein Beitrag wurde veröffentlicht.“, Weiterleitung zu **„Meine Beiträge“** (`/beitraege/meine`). Der Beitrag steht dort mit grünem Badge **„offen“**.
6. Einen zweiten Beitrag mit **„Ich biete an …“** erstellen. Oben auf **„Ich suche“** bzw. **„Ich biete an“** klicken → die Liste zeigt nur Anfragen bzw. nur Angebote.
7. Bei einem Beitrag auf **„Bearbeiten“** klicken → das Formular ist mit den alten Werten ausgefüllt. Titel ändern, **„Änderungen speichern“** → Meldung „Dein Beitrag wurde aktualisiert.“, der neue Titel wird angezeigt.
8. Auf den grünen Button **„Als erledigt markieren“** klicken → das Badge wird grau **„erledigt“**, der Button heißt jetzt **„Wieder öffnen“**.
9. **„Löschen“** klicken → Bestätigungsseite „Beitrag wirklich löschen?“. **„Abbrechen“** führt zurück, **„Ja, endgültig löschen“** löscht den Beitrag → Meldung „Dein Beitrag wurde gelöscht.“
10. Mit einem zweiten Konto anmelden und `/beitraege/<id>/bearbeiten` von einem fremden Beitrag aufrufen → Fehler **403 Forbidden**.


### Proof of Ownership
| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Formular `PostForm` (Art, Titel, Beschreibung, Kategorie, Gegenleistung) mit Validierung | [4070f4b](https://github.com/aylinRsl/FSWD-Team3/commit/4070f4b), [5ff9c5a](https://github.com/aylinRsl/FSWD-Team3/commit/5ff9c5a), [560fe19](https://github.com/aylinRsl/FSWD-Team3/commit/560fe19), [831bc6f](https://github.com/aylinRsl/FSWD-Team3/commit/831bc6f), [af9c352](https://github.com/aylinRsl/FSWD-Team3/commit/af9c352), [5dfce56](https://github.com/aylinRsl/FSWD-Team3/commit/5dfce56), [bfa8205](https://github.com/aylinRsl/FSWD-Team3/commit/bfa8205), [cdd3b56](https://github.com/aylinRsl/FSWD-Team3/commit/cdd3b56), [5f568d9](https://github.com/aylinRsl/FSWD-Team3/commit/5f568d9) | [FSWD Notebook User Interfaces 2.1 Formular-Klasse](https://hwrberlin.github.io/fswd/user-interfaces.html#21-a-minimal-example-form-to-create-a-new-to-do-item), [2.2 Fields und Validators](https://hwrberlin.github.io/fswd/user-interfaces.html#22-wtforms-fields-and-validators), [2.3 SelectField](https://hwrberlin.github.io/fswd/user-interfaces.html#23-another-example-form-to-edit-a-to-do-item) |
| Kategorien bei `flask init-db` anlegen (später in `insert_base_data.sql` übernommen) | [88bf0e3](https://github.com/aylinRsl/FSWD-Team3/commit/88bf0e3), [91a1313](https://github.com/aylinRsl/FSWD-Team3/commit/91a1313), [2140669](https://github.com/aylinRsl/FSWD-Team3/commit/2140669), [1a5bd6f](https://github.com/aylinRsl/FSWD-Team3/commit/1a5bd6f) | [FSWD Notebook Full-stack 3.3 init-db](https://hwrberlin.github.io/fswd/fswd-intro.html#33-initialize-the-database-via-command-line-script), [3.4 Beispieldaten mit INSERT](https://hwrberlin.github.io/fswd/fswd-intro.html#34-populate-the-database-with-a-sample-data-set) |
| Refactor to use Flask Blueprints: Blueprint `posts`, in `app.py` registriert | [13db1f1](https://github.com/aylinRsl/FSWD-Team3/commit/13db1f1), [b124287](https://github.com/aylinRsl/FSWD-Team3/commit/b124287) | Nicht im FSWD-Skript (dort nur erwähnt), daher [Flask Documentation](https://flask.palletsprojects.com/en/stable/blueprints/#the-concept-of-blueprints), [Flask Tutorial: Blog Blueprint](https://flask.palletsprojects.com/en/latest/tutorial/blog/), KI-Verzeichnis Nr. 01 |
| Login-Prüfung (`login_required`, Benutzer laden), später von Aylin in `auth.py` ausgelagert | [d1bc49e](https://github.com/aylinRsl/FSWD-Team3/commit/d1bc49e), [f44dd35](https://github.com/aylinRsl/FSWD-Team3/commit/f44dd35) | Nicht im FSWD-Skript, daher [Flask Documentation - Login Required Decorator](https://flask.palletsprojects.com/en/latest/patterns/viewdecorators/) |
| Kategorien für das Dropdown laden, Prüfung „nur eigene Beiträge“ (404 / 403) | [1fd26c7](https://github.com/aylinRsl/FSWD-Team3/commit/1fd26c7), [6f7f271](https://github.com/aylinRsl/FSWD-Team3/commit/6f7f271), [5f568d9](https://github.com/aylinRsl/FSWD-Team3/commit/5f568d9) | [FSWD Notebook User Interfaces 2.3 SelectField choices](https://hwrberlin.github.io/fswd/user-interfaces.html#23-another-example-form-to-edit-a-to-do-item), [FSWD Notebook Flask 8.1 abort()](https://hwrberlin.github.io/fswd/flask.html#81-programmatically-invoking-an-error-status-code), für 403: [Flask Tutorial: Blog Blueprint](https://flask.palletsprojects.com/en/latest/tutorial/blog/) |
| READ: Seite „Meine Beiträge“ mit Filter Anfragen / Angebote | [bb47b60](https://github.com/aylinRsl/FSWD-Team3/commit/bb47b60), [e85e3a4](https://github.com/aylinRsl/FSWD-Team3/commit/e85e3a4) | [FSWD Notebook Full-stack 4.4 Datenbankabfragen](https://hwrberlin.github.io/fswd/fswd-intro.html#44-database-queries-to-show-existing-lists-and-to-dos), [FSWD Notebook Flask 6.1 request.args (Filter ?typ=)](https://hwrberlin.github.io/fswd/flask.html#61-url-query-string-http-get-request) |
| CREATE: Beitrag erstellen | [a28ad0c](https://github.com/aylinRsl/FSWD-Team3/commit/a28ad0c), [9618e05](https://github.com/aylinRsl/FSWD-Team3/commit/9618e05), [5f568d9](https://github.com/aylinRsl/FSWD-Team3/commit/5f568d9) | [FSWD Notebook User Interfaces 2.1 Formular, flash, redirect](https://hwrberlin.github.io/fswd/user-interfaces.html#21-a-minimal-example-form-to-create-a-new-to-do-item), [FSWD Notebook Full-stack 3.2 Datenbankzugriff](https://hwrberlin.github.io/fswd/fswd-intro.html#32-database-handling) |
| UPDATE: Beitrag bearbeiten | [e7c4e70](https://github.com/aylinRsl/FSWD-Team3/commit/e7c4e70), [5f568d9](https://github.com/aylinRsl/FSWD-Team3/commit/5f568d9) | [FSWD Notebook User Interfaces 2.3 Formular zum Bearbeiten](https://hwrberlin.github.io/fswd/user-interfaces.html#23-another-example-form-to-edit-a-to-do-item), [FSWD Notebook Flask 5.3 Route mit <int:id>](https://hwrberlin.github.io/fswd/flask.html#53-dynamic-url-path-routing) |
| UPDATE: Status offen / erledigt | [72e289f](https://github.com/aylinRsl/FSWD-Team3/commit/72e289f), [e49a7cc](https://github.com/aylinRsl/FSWD-Team3/commit/e49a7cc), [ee7d6f1](https://github.com/aylinRsl/FSWD-Team3/commit/ee7d6f1) | [FSWD Notebook Flask 6.2 POST-Formular](https://hwrberlin.github.io/fswd/flask.html#62-html-form-http-post-request), [7 HTTP-Methoden und CRUD](https://hwrberlin.github.io/fswd/flask.html#7-http-request-methods-and-restful-apis), [DD 01 Status](../design-decisions/NarinE/dd-01.md) |
| DELETE: Beitrag löschen (mit Bestätigungsseite), an den neuen Chat ohne `post_id` angepasst | [9a7795b](https://github.com/aylinRsl/FSWD-Team3/commit/9a7795b), [7bbb158](https://github.com/aylinRsl/FSWD-Team3/commit/7bbb158) | [FSWD Notebook User Interfaces 2.3 Löschen](https://hwrberlin.github.io/fswd/user-interfaces.html#23-another-example-form-to-edit-a-to-do-item), [FSWD Notebook Flask 7 HTTP-Methoden und CRUD](https://hwrberlin.github.io/fswd/flask.html#7-http-request-methods-and-restful-apis) |
| Pagination für „Meine Beiträge“ (10 pro Seite, Weiter / Zurück) | [ff391b0](https://github.com/aylinRsl/FSWD-Team3/commit/ff391b0), [e036304](https://github.com/aylinRsl/FSWD-Team3/commit/e036304), [7bbb158](https://github.com/aylinRsl/FSWD-Team3/commit/7bbb158), [a98ad23](https://github.com/aylinRsl/FSWD-Team3/commit/a98ad23) | [FSWD Notebook Flask 5.3 und 5.4 Route mit Standardwert](https://hwrberlin.github.io/fswd/flask.html#54-default-value-in-dynamic-url-path-routes), [FSWD Notebook REST API 5.3 LIMIT/OFFSET](https://hwrberlin.github.io/fswd/api.html#53-offset-vs-cursor-based-pagination), [7.3 limit + 1](https://hwrberlin.github.io/fswd/api.html#73-retrieving-a-collection-of-to-do-items), [Bootstrap Documentation](https://getbootstrap.com/docs/) |
| Template `form.html` (Erstellen + Bearbeiten) | [113eb94](https://github.com/aylinRsl/FSWD-Team3/commit/113eb94), [561950a](https://github.com/aylinRsl/FSWD-Team3/commit/561950a), [4de76f8](https://github.com/aylinRsl/FSWD-Team3/commit/4de76f8), [4ca8ab7](https://github.com/aylinRsl/FSWD-Team3/commit/4ca8ab7), [58479f7](https://github.com/aylinRsl/FSWD-Team3/commit/58479f7), [b8778af](https://github.com/aylinRsl/FSWD-Team3/commit/b8778af), [5f568d9](https://github.com/aylinRsl/FSWD-Team3/commit/5f568d9) | [FSWD Notebook User Interfaces 2.1 CSRF-Token](https://hwrberlin.github.io/fswd/user-interfaces.html#21-a-minimal-example-form-to-create-a-new-to-do-item), [3.2 Bootstrap in Templates](https://hwrberlin.github.io/fswd/user-interfaces.html#32-apply-bootstrap-to-web-app-via-bootstrap-flask), [FSWD Notebook Flask 6.2 Submit-Button im POST-Formular](https://hwrberlin.github.io/fswd/flask.html#62-html-form-http-post-request), [DD 03 Maximale Länge](../design-decisions/NarinE/dd-03.md) |
| Template `my_posts.html` | [3c265ab](https://github.com/aylinRsl/FSWD-Team3/commit/3c265ab), [c833e65](https://github.com/aylinRsl/FSWD-Team3/commit/c833e65), [ff8096d](https://github.com/aylinRsl/FSWD-Team3/commit/ff8096d), [3bd38a2](https://github.com/aylinRsl/FSWD-Team3/commit/3bd38a2), [027a236](https://github.com/aylinRsl/FSWD-Team3/commit/027a236), [a98ad23](https://github.com/aylinRsl/FSWD-Team3/commit/a98ad23), [cdb6c25](https://github.com/aylinRsl/FSWD-Team3/commit/cdb6c25), [9f88828](https://github.com/aylinRsl/FSWD-Team3/commit/9f88828), [5f568d9](https://github.com/aylinRsl/FSWD-Team3/commit/5f568d9) | [FSWD Notebook Full-stack 4.1 Base Template](https://hwrberlin.github.io/fswd/fswd-intro.html#41-the-base-template), [FSWD Notebook User Interfaces 3.2 Bootstrap](https://hwrberlin.github.io/fswd/user-interfaces.html#32-apply-bootstrap-to-web-app-via-bootstrap-flask) |
| Template `delete.html` (Bestätigung ohne JavaScript) | [4ea901b](https://github.com/aylinRsl/FSWD-Team3/commit/4ea901b), [46167fd](https://github.com/aylinRsl/FSWD-Team3/commit/46167fd), [5f568d9](https://github.com/aylinRsl/FSWD-Team3/commit/5f568d9) | [FSWD Notebook User Interfaces 3.2 Bootstrap](https://hwrberlin.github.io/fswd/user-interfaces.html#32-apply-bootstrap-to-web-app-via-bootstrap-flask), [FSWD Notebook Flask 6.2 Submit-Button im POST-Formular](https://hwrberlin.github.io/fswd/flask.html#62-html-form-http-post-request), [DD 02 Bestätigungsseite](../design-decisions/NarinE/dd-02.md) |


### Other Activities

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Testdaten: Beiträge und Testkonten in Haus Unger und Wassertorplatz angelegt (mit Testkonten von Miriam) | [33332f4](https://github.com/aylinRsl/FSWD-Team3/commit/33332f4), [f4a218c](https://github.com/aylinRsl/FSWD-Team3/commit/f4a218c) |
| Nastasya auf JavaScript beim „Konto löschen“ hingewiesen (`confirm()` in `profile.html`), danach ohne JavaScript umgebaut | *09.12.:* Hinweis in der Gruppe | – |
| Testkonten und Testbeiträge selbst durchgeklickt und Walkthrough mit der App abgeglichen | *15.12.* | – |

---


## Portfolio Ownership

I owned Portfolio **C** in our **4-person** team.


| Portfolio Task | Proof |
| :-- | :-- |
| **User Experience** | |
| Zentrale User Journey als Ablaufdiagramm dargestellt und an die echten Seiten der App angepasst | [Ablaufdiagramm](../assets/StudyNet-Ablaufdiagramm.png) |
| Bestätigungsseite vor dem Löschen (ohne JavaScript), mit „Abbrechen“ | [4ea901b](https://github.com/aylinRsl/FSWD-Team3/commit/4ea901b), [DD 02](../design-decisions/NarinE/dd-02.md) |
| Verständliche Fehlermeldungen direkt am jeweiligen Formularfeld | [4ca8ab7](https://github.com/aylinRsl/FSWD-Team3/commit/4ca8ab7), [58479f7](https://github.com/aylinRsl/FSWD-Team3/commit/58479f7) |
| Hinweis bei leerer Liste, Filter „Ich suche“ / „Ich biete an“, Pagination mit „Weiter / Zurück“ | [c833e65](https://github.com/aylinRsl/FSWD-Team3/commit/c833e65), [a98ad23](https://github.com/aylinRsl/FSWD-Team3/commit/a98ad23) |
| Status „offen“ / „erledigt“ als farbiges Badge sichtbar und direkt in der Liste änderbar | [3bd38a2](https://github.com/aylinRsl/FSWD-Team3/commit/3bd38a2), [DD 01](../design-decisions/NarinE/dd-01.md) |
| Link „Meine Beiträge“ in der Navigation, damit man die eigenen Beiträge direkt findet | [f2bc681](https://github.com/aylinRsl/FSWD-Team3/commit/f2bc681) |
| Profilseite: „+ Neue Anfrage“ / „+ Neues Angebot“ öffnen das Formular mit der richtigen Vorauswahl | [9ec6769](https://github.com/aylinRsl/FSWD-Team3/commit/9ec6769), *27.11.:* Änderung mit Nastasya abgesprochen |
| Button „Als erledigt markieren“ grün hervorgehoben | [cdb6c25](https://github.com/aylinRsl/FSWD-Team3/commit/cdb6c25), [9f88828](https://github.com/aylinRsl/FSWD-Team3/commit/9f88828), *14.12.:* Feedback umgesetzt |
| Einheitliche Begriffe in App und Doku: „Gegenleistung“, „Ich suche / Ich biete an“, „offen / erledigt“ | [1c70541](https://github.com/aylinRsl/FSWD-Team3/commit/1c70541) |
| | *29.11.:* Miriam geholfen, „Anfrage erstellen“ bei sich zum Laufen zu bringen (`git pull`, `flask init-db`, Login) |
|  |  |
| **Design + Code Coherence** | |
| Werte im Formular passen zu den CHECK-Regeln im Datenmodell (`type`, `reward_type`) | [5ff9c5a](https://github.com/aylinRsl/FSWD-Team3/commit/5ff9c5a), [5dfce56](https://github.com/aylinRsl/FSWD-Team3/commit/5dfce56) |
| Meine Templates erben von `layout.html`, damit alle Seiten gleich aussehen | [113eb94](https://github.com/aylinRsl/FSWD-Team3/commit/113eb94) |
| Einheitliche Regeln für Login und Berechtigung nur eingeloggt (`login_required`), nur eigene Beiträge (404 / 403), CSRF-Token bei allen POST-Formularen | [d1bc49e](https://github.com/aylinRsl/FSWD-Team3/commit/d1bc49e), [6f7f271](https://github.com/aylinRsl/FSWD-Team3/commit/6f7f271), [ee7d6f1](https://github.com/aylinRsl/FSWD-Team3/commit/ee7d6f1) |
| main lauffähig gehalten: Löschen nach dem Chat-Umbau angepasst (`message.post_id` gab es nicht mehr) | [7bbb158](https://github.com/aylinRsl/FSWD-Team3/commit/7bbb158) |
| Merge-Konflikt in `forms.py` gelöst, Formulare von Aylin und Nastasya behalten | [eef0e6a](https://github.com/aylinRsl/FSWD-Team3/commit/eef0e6a) |
| Doppelte Kategorien vermieden meine `insert_categories.sql` entfernt, Kategorien kommen aus den gemeinsamen Stammdaten | [1a5bd6f](https://github.com/aylinRsl/FSWD-Team3/commit/1a5bd6f) |
| Einheitliche Namen im Datenbankschema (`category_id`, `TEXT`, `ON DELETE`) | [be917e3](https://github.com/aylinRsl/FSWD-Team3/commit/be917e3), [2eaa7e6](https://github.com/aylinRsl/FSWD-Team3/commit/2eaa7e6), [4631758](https://github.com/aylinRsl/FSWD-Team3/commit/4631758) |


---


## Design Decisions that I led
- [01: Status „offen / erledigt“ direkt in der Liste ändern](../design-decisions/NarinE/dd-01.md)
- [02: Bestätigungsseite vor dem Löschen eines Beitrags](../design-decisions/NarinE/dd-02.md)
- [03: Maximale Länge für Titel, Beschreibung und Gegenleistung](../design-decisions/NarinE/dd-03.md)


## AI Directory

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  | Claude | Code Erklärung für die Aufteilung mit Flask Blueprint| `webapp/posts.py` (Blueprint `posts` mit `url_prefix='/beitraege'`, `@bp.route`), `webapp/app.py` (`import posts`, `app.register_blueprint(posts.bp)`) ([13db1f1](https://github.com/aylinRsl/FSWD-Team3/commit/13db1f1), [b124287](https://github.com/aylinRsl/FSWD-Team3/commit/b124287)) | 22.11.2026. Blueprints stehen im FSWD-Skript nur als Hinweis, nicht als Anleitung. Dadurch brauchte ich eine genauere Erklärung um es einzusetzen.Claude hat vorgeschlagen, meine Routen in einen eigenen Blueprint `posts` auszulagern, damit sie getrennt vom Code der anderen in `app.py` sind.|
| 02  | Claude | Hilfe bei Git, Terminal und Fehlermeldungen | Arbeit mit dem Branch `feature/beitraege-crud`, Merges in `main`, Merge-Konflikte in `webapp/forms.py` ([eef0e6a](https://github.com/aylinRsl/FSWD-Team3/commit/eef0e6a)) und `studynet.sqlite`, venv und `pip install -r requirements.txt` | 22.11.–15.12.2026. Ich habe Screenshots von Terminal-Ausgaben geschickt (z. B. „not a git repository“, `FileNotFoundError`, „rejected“, Merge-Konflikt, Vim-Editor, `ModuleNotFoundError`, falscher Ordner) und nach der Ursache und den nächsten Befehlen gefragt. Die Befehle habe ich selbst ausgeführt. |
| 03  | Claude | Anleitung für kleine Verbesserungen und eine Fehlerbehebung | `webapp/templates/layout.html` (Link „Meine Beiträge“, [f2bc681](https://github.com/aylinRsl/FSWD-Team3/commit/f2bc681)), `webapp/posts.py` (Einrückungsfehler in `delete` behoben, [f39ea00](https://github.com/aylinRsl/FSWD-Team3/commit/f39ea00)), `webapp/templates/profile.html` (Profil-Links, [9ec6769](https://github.com/aylinRsl/FSWD-Team3/commit/9ec6769)) | 27.11.2026. Claude hat erklärt, wo ich die Links einfügen oder ändern muss und wie ich mit `git checkout origin/main -- posts.py` die richtige Version von `posts.py` zurückhole. Die Änderungen habe ich selbst gemacht, getestet und committet. |
| 04  | Claude | Code Erklärung für Pagination | `webapp/posts.py` (`my_posts`, `delete`), `webapp/templates/posts/my_posts.html` ([ff391b0](https://github.com/aylinRsl/FSWD-Team3/commit/ff391b0), [e036304](https://github.com/aylinRsl/FSWD-Team3/commit/e036304), [7bbb158](https://github.com/aylinRsl/FSWD-Team3/commit/7bbb158), [a98ad23](https://github.com/aylinRsl/FSWD-Team3/commit/a98ad23)) | 09.12.2026. Prompts: „Erkläre mir genau wie ich Pagination einsetzen kann und das schritt für schritt“. Claude hat die Pagination nach Flask 5.3/5.4/8.1 und REST API 5.3/7.3 erklärt , da ich es nicht ausreichend in der Vorlesung verstanden hatte. Und neue Sachen vorgeschlagen die im Skript nicht vorhanden waren.|
| 05  | Claude | Beispieltexte für Testdaten | `webapp/instance/studynet.sqlite` (Testkonten und Testbeiträge in Haus Unger und Wassertorplatz) | 10.12.2026. Prompt: „gib mal paar beiträge“. Claude hat 20 Beispiel-Beiträge (Titel, Beschreibung, Kategorie, Gegenleistung) und Vorschläge für Testkonten formuliert. Ich habe sie selbst über die App eingegeben. |
| 06  | ChatGPT | Unterstützung bei der Auswahl einer passenden Farbpalette | `webapp/templates/posts/my_posts.html` ([25bae4e](https://github.com/aylinRsl/FSWD-Team3/commit/25bae4e), [cdb6c25](https://github.com/aylinRsl/FSWD-Team3/commit/cdb6c25), [9f88828](https://github.com/aylinRsl/FSWD-Team3/commit/9f88828)) | 14.12.2026. Ich habe nach der Nummer der Farben gefragt die ich haben wollte.|

