# Nârin Edebali

## Meta-Goals

### Target grade

Meine Zielnote für dieses Modul ist 1,3 -1,7.

### Personal goals

Mein persönliches Ziel ist es, meine Programmierkenntnisse zu verbessern und mehr praktische Erfahrungen in der Webentwicklung zu sammeln. Zudem habe ich noch nie mit Python gearbeitet somit lerne ich viel neues dazu. Außerdem möchte ich lernen, wie man gemeinsam in einem Team eine Webanwendung entwickelt und dabei mit Git und GitHub arbeitet. 

---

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

---

## Vertical Feature Ownership
### Feature: Beiträge erstellen, bearbeiten und löschen (CRUD für Beiträge)

Ich habe das Feature umgesetzt, mit dem Bewohner eigene Beiträge verwalten. Über das Formular „Anfrage erstellen“ kann man auswählen, ob man Hilfe sucht oder etwas anbietet, und gibt Titel, Beschreibung, Kategorie und eine mögliche Gegenleistung an. Unter „Meine Beiträge“ sieht man alle eigenen Beiträge, kann sie nach Anfragen und Angeboten filtern, bearbeiten, als „erledigt“ markieren und löschen.

Nur die Person, die einen Beitrag erstellt hat, darf ihn ändern oder löschen. Beiträge, zu denen es schon Chatnachrichten gibt, können nicht gelöscht werden, sondern nur auf „erledigt“ gesetzt werden.

Das Feature umfasst:
- das Formular `PostForm` in `webapp/forms.py`,
- die Routen im Blueprint `webapp/posts.py`,
- die Templates in `webapp/templates/posts/` (`form.html`, `my_posts.html`, `delete.html`),
- die Datenbankzugriffe auf die Tabelle `post` (INSERT, SELECT, UPDATE, DELETE).

### Walkthrough

1. 1. App wie in der README beschrieben starten, unter http://127.0.0.1:5000/register ein Konto anlegen (mit Wohnheim-Code) und unter `/login` einloggen.
2. In der Navigationsleiste auf **„+ Anfrage erstellen“** klicken (Adresse: `/beitraege/neu?typ=request`).
3. Ohne Eingaben auf **„Anfrage veröffentlichen“** klicken → unter dem Feld „Titel“ erscheint rot „Bitte gib einen Titel ein.“
4. Bei „Gegenleistung“ **„Kleiner Geldbetrag“** wählen und „Details“ leer lassen → Fehlermeldung „Bitte gib bei Geld kurz an, wie viel du anbietest.“
5. Formular vollständig ausfüllen (z. B. „Ich suche …“, Titel „Hilfe beim Möbelaufbau“, Kategorie „Wohnen & WG“) und absenden → grüne Meldung „Dein Beitrag wurde veröffentlicht.“, Weiterleitung zu **„Meine Beiträge“** (`/beitraege/meine`). Der Beitrag steht dort mit grünem Badge **„offen“**.
6. Einen zweiten Beitrag mit **„Ich biete an …“** anlegen. Dann oben auf **„Ich suche“** bzw. **„Ich biete an“** klicken → die Liste zeigt nur Anfragen bzw. nur Angebote.
7. Bei einem Beitrag auf **„Bearbeiten“** klicken → das Formular ist mit den alten Werten ausgefüllt. Titel ändern, **„Änderungen speichern“** → Meldung „Dein Beitrag wurde aktualisiert.“, der neue Titel ist sichtbar.
8. Auf **„Als erledigt markieren“** klicken → Meldung „Status wurde geändert.“, Badge wird grau **„erledigt“**, der Button heißt jetzt **„Wieder öffnen“**.
9. Auf **„Löschen“** klicken → Seite „Beitrag wirklich löschen?“. **„Abbrechen“** führt zurück, **„Ja, endgültig löschen“** löscht den Beitrag → Meldung „Dein Beitrag wurde gelöscht.“
10. Mit einem zweiten Konto die Adresse `/beitraege/<id>/bearbeiten` eines fremden Beitrags aufrufen → Fehler **403 Forbidden**.
11. Zu einem eigenen Beitrag eine Chatnachricht schreiben lassen (zweites Konto) und dann auf **„Löschen“** klicken → keine Löschseite, sondern gelbe Meldung „Zu diesem Beitrag gibt es schon Nachrichten. Setze ihn bitte auf "erledigt", statt ihn zu löschen.“




| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| [Design Challenge research] | [Research traces](../product-discovery/01-design-challenge.md#raw-materia) | See left |
| [Refactor to use Flask Blueprints] | [d816e4](https://github.com/hwrberlin/fswd/commit/d816e4), [75a6c1](https://github.com/hwrberlin/fswd/commit/75a6c1) | [Flask Documentation](https://flask.palletsprojects.com/en/stable/blueprints/#the-concept-of-blueprints) |
|  |  |  |
|  |  |  |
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

- [00: Title](../design-decisions/dd-00.md)
- [01: How to access the database - SQL or SQLAlchemy](../design-decisions/dd-01.md)

---

## AI Directory

[You must maintain a comprehensive AI Directory, as per [FB1 Regulations on Generative AI Use](../assets/pdf/FB1_KI_Regelung_DE_ENG.pdf). "Catch-all" disclosure (like "AI Tool used for bugfixing") is generally not sufficient. You may list an *AI Tool* multiple times, e.g., if you have used it for different purposes / in different parts of your project. Any use of Agentic AI is **strictly prohibited**.]

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  |         |                |                                 |                             |
| 02  |         |                |                                 |                             |
| ... |         |                |                                 |                             |
