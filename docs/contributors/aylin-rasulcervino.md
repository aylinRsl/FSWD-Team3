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

- **Datenbank:** Tabellen `user ` und `dormitory`, Stammdaten mit gehashten Wohnheim-Codes
- **Formulare:** `RegistrationForm` und `LoginForm`mit Validierung per Uni-Email, Passwortlänge, Passwortbestätigung, Bereinigung der Eingabe
- **Backend:** Route `/register`, `/login` , `/logout`, Passwort- und Codeprüfung, Session verlängern durch "Anmeldung speichern" 
- **Zugriffsschutz:** `auth.py` mit `load_logged_in_user` und dem Decorator `@login_required`
- **Frontend:** Templates für meine jeweiligen Routen `register.html`, `login.html`, Mitwirken am Master-Layout `layout.html`, statische Seiten `datenschutz.html`, `impressum.html`

Next, provide a **step-by-step walkthrough** of owned vertical feature(s) that examiner can follow in app. Ensure this matches actually implemented functionality.

**In addition**, supply ample proof of ownership, primarily through exemplary git commit traces. For every vertical feature you owned, maintain a table like this.]

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Datenmodell und ERD (User, Dormitory, PostHelper)  |  [494728e](https://github.com/aylinRsl/FSWD-Team3/commit/494728ed87954810e61435e1259ebb074416bdf2), [55c0cf1](https://github.com/aylinRsl/FSWD-Team3/commit/55c0cf1) | [Mermaid Quelle 1](https://mermaid.js.org/syntax/entityRelationshipDiagram.html), [Mermaid Quelle 2 (Video), ab 21:00 Min.](https://www.youtube.com/watch?v=aMMDMQvSzmc)
| Stammdaten (Dorms, Kategorien), Wohnheim Dropdown bei Register  | [e3feb46](https://github.com/aylinRsl/FSWD-Team3/commit/e3feb469f644036d359623136ed90a777f4cce33) | [FSWD Notebook, Abschnitt 2.3](https://hwrberlin.github.io/fswd/user-interfaces.html#23-another-example-form-to-edit-a-to-do-item), [Idee aus Reddit r/flask: Populating select field in forms](https://www.reddit.com/r/flask/comments/semnrv/populating_select_field_in_forms/) |
| Wohnheim-Codes als scrypt-Hashes  | [d922aa9](https://github.com/aylinRsl/FSWD-Team3/commit/d922aa9) | [Video: How NOT to Store Passwords!](https://www.youtube.com/watch?v=8ZtInClXe1Q), [DD03 Wohnheim-Codes](../design-decisions/AylinRC/dd-03.md), [Werkzeug - Security Helpers](https://werkzeug.palletsprojects.com/en/stable/utils/#module-werkzeug.security) |
| Master-Layout angefangen, Formulare (WTForms, Bootstrap) | [477422b](https://github.com/aylinRsl/FSWD-Team3/commit/477422b), [e59bd61](https://github.com/aylinRsl/FSWD-Team3/commit/e59bd61) | [FSWD Notebook User interfaces](https://hwrberlin.github.io/fswd/user-interfaces.html), [Flask Tutorial Videoreih Part 3 - Forms and User Input](https://www.youtube.com/watch?v=UIJKdCIEXUQ&list=PL-osiE80TeTs4UjLw5MM6OjgkjFeUxCYH&index=3&t=2327s) |
| Uni Domain validator | [71d2d0a](https://github.com/aylinRsl/FSWD-Team3/commit/71d2d0ad6e01fc4d41bcc9d0cb409fbec6c6b273) | KI-Verzeichnis Nr. 2 - Liste der Domains, [Flask Tutorial Videoreihe Part 6 User Authentication](https://www.youtube.com/watch?v=CSHx6eCkmv0&list=PL-osiE80TeTs4UjLw5MM6OjgkjFeUxCYH&index=6&t=2093s) |
| Logout, Templates, CSS | [caffafb](https://github.com/aylinRsl/FSWD-Team3/commit/caffafb797b3cf504831dc15890737763057fa36) | [Flask Documentation - Blueprints and Views](https://flask.palletsprojects.com/en/stable/tutorial/views/) |
| Login-Validierung, `login_required` | [46c945a](https://github.com/aylinRsl/FSWD-Team3/commit/46c945a15f20ad8fda5e278f78e32a3b512b6a35), [7b1e01d](https://github.com/aylinRsl/FSWD-Team3/commit/7b1e01d66f1fcc39f9c41a5a2af8206feabcaa06) | [Auch Flask Documentation - Blueprints and Views](https://flask.palletsprojects.com/en/stable/tutorial/views/), [Python Decorators Guide](https://www.geeksforgeeks.org/python/python-decorators-a-complete-guide/)   |
| `auth.py`ausgelagert | [964ef5b](https://github.com/aylinRsl/FSWD-Team3/commit/964ef5be03f7661df003e32db2f2cd793ad8f62e) | -- |
| Leerzeichen-Filter für Email (nach Fehlern beim Testen) | [a3aecd8](https://github.com/aylinRsl/FSWD-Team3/commit/a3aecd84ecffb80f903b0815becc7686836b2c05) | [WTForms Documentation - Fields](https://wtforms.readthedocs.io/en/main/fields/), [FSWD Notebook, Abschnitt 2.1 Lambda](https://hwrberlin.github.io/fswd/python-pt2.html#21-lambda-expressions-functions-without-a-name) |
|  |  |  |

---

## Portfolio Ownership

[Indicate your [Portfolio Ownership](https://hwrberlin.github.io/fswd/assessment.html#vertical-feature-and-portfolio-ownership). Usually, it will be sufficicent to just write something like: "I owned Portfolio **B** in our **4-person** team."

**In addition**, supply ample proof of ownership, primarily through work diary entries, git commit traces, and other useful artifacts. Maintain a table like this.]

| Portfolio Task | Proof |
| :-- | :-- |
| **Discovery Process** | |
| Plan discovery activities | [Discovery Plan](../product-discovery/material/02-up/.todo) |
| Maintain discovery evidence | *01.11.:* I reminded everybody to upload their discovery evidence |
| | *05.11.:* I checked all uploads for completeness |
**API** | |
| Integrate API behavior | [74a6b7](https://github.com/hwrberlin/fswd/commit/74a6b7) |
| | |
| | |

---

## Design Decisions that I led

- [01: Privatchat](../design-decisions/AylinRC/dd-01.md)
- [02: Speicherung der post_helper in der DB](../design-decisions/AylinRC/dd-01.md)
- [03: Wohnheim-Codes](../design-decisions/AylinRC/dd-03.md)

---

## AI Directory

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  | Claude | Liste der Studierendenwohnheime | database.py | "Liste aller berliner STW Studiwohnheimen." |
| 02  | Claude | Liste der Uni-Domains | forms.py | "Gebe mir eine Liste der Uni-Domains von berliner Unis deren Studentinnen in STW Studierendenwohnheimen wohnen können aus" |
| 03  | Claude | Hex Codes für Farben | colors.css | Bitte verschiedene Grüntöne als Hex ausgeben |
| 04  |         |                |                                 |                             |
| ... |         |                |                                 |                             |
## Other sources
TODO ordnen, labeln
https://www.youtube.com/watch?v=UIJKdCIEXUQ&t=2302s
https://www.geeksforgeeks.org/python/python-decorators-a-complete-guide/
https://flask.palletsprojects.com/en/stable/tutorial/views/
https://www.youtube.com/watch?v=8ZtInClXe1Q
https://wtforms.readthedocs.io/en/main/fields/ für filter login, register
https://flask.palletsprojects.com/en/stable/api/#flask.session.permanent session persistence