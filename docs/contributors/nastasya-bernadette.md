[← Contributors](README.md)

# Nastasya Bernadette

## Meta-Goals

### Target grade

Ich strebe an eine gute Note zu kriegen und das Projekt mit Erfolg abzuschließen.

### Personal goals

Gleichzeitig ist es mir wichtig, nicht nur die Anforderungen zu erfüllen, sondern auch möglichst viel aus dem Projekt zu lernen. Ich möchte mein bisheriges Wissen praktisch anwenden, neue Programmierkenntnisse sammeln und mein technisches Verständnis erweitern. Darüberhinaus strebe ich eine reibungslose Kommunikation innerhalb des Teams an und möchte meine Aufgaben eigenständig und verantwortungsbewusst bearbeiten.

---

## Eidesstattliche Erklärung

**[Nastasya Bernadette, Matrikelnr.: 77202938969]**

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

### Feature: Benutzerprofil und Private Chats

Ich habe die Profilseite und die private Chat-Funktion erweitert. Angemeldete Nutzer können über ihr Profil ihre eigenen Beiträge und letzten Unterhaltungen einsehen und über die Chat-Übersicht private Nachrichten mit anderen Bewohnern austauschen. Zusätzlich können Nutzer direkt über die Anfragenübersicht mit dem Ersteller einer Anfrage Kontakt aufnehmen. Dabei wird automatisch eine neue Unterhaltung erstellt oder eine bereits bestehende geöffnet.

- **Datenbank:** Speicherung der Unterhaltungen in `chat` und der Nachrichten in `message`. Verknüpfung der Chats mit den jeweiligen Nutzern.
- **Backend:** Abruf der Profilinformationen, eigenen Beiträge und letzten Chats über `/profile`. Chat-Verwaltung über `chat.py` und die Routen `/chat`, `/chat/<chat_id>` und `/chat/start/<post_id>`. Erstellung oder Wiederverwendung von Unterhaltungen anhand der Nutzer-IDs.
- **Frontend:** Dynamische Darstellung der Profilinformationen und letzten Chats in `profile.html`. Chat-Übersicht, Nachrichtenverlauf und Nachrichtenformular in `chat.html`. Integration des Buttons **„Jetzt chatten“** in der Anfragenübersicht.

### Walkthrough

**Voraussetzung:** App läuft lokal. (siehe [README](../../README.md#setup))

**1. Profil aufrufen**
1. `http://127.0.0.1:5000/profile` ohne Login aufrufen.
2. Weiterleitung zum Login -> Mit einem Account anmelden und das Profil öffnen.

**2. Chat-Übersicht öffnen**
1. Im Profil auf **„Alle Chats öffnen“** klicken.
2. Die Chat-Seite (`/chat`) wird geöffnet.
3. Bestehende Unterhaltungen werden angezeigt oder ein Hinweis erscheint, falls noch keine Chats vorhanden sind.

**3. Chat über eine Anfrage starten**
1. Über die Navigationsleiste zu **„Anfragen“** wechseln.
2. Eine Anfrage eines anderen Nutzers auswählen.
3. Auf **„Jetzt chatten“** klicken.
4. Eine neue Unterhaltung zwischen beiden Nutzern wird erstellt und geöffnet. Existiert bereits eine Unterhaltung, wird diese wiederverwendet.

**4. Nachrichten versenden**
1. Eine Nachricht eingeben und auf **„Senden“** klicken.
2. Die Nachricht wird gespeichert und im Chatverlauf angezeigt.

## Proof of Ownership

| Activities | Proof, e.g., git commits | Sources used |
|---|---|---|
| Profilseite mit Benutzerinformationen, eigenen Beiträgen und letzten Chats implementieren. | [8af81ec](https://github.com/aylinRsl/FSWD-Team3/commit/8af81ecd891de39bbba80c59693946ff7e650ebf) | [FSWD Notebook](https://hwrberlin.github.io/fswd/flask.html), [Flask Documentation](https://flask.palletsprojects.com/en/stable/) |
| Private Chat-Funktion mit Chat-Erstellung, Nachrichtenspeicherung, Nachrichtenabruf und Zugriffsschutz implementieren. | [f935b56](https://github.com/aylinRsl/FSWD-Team3/commit/f935b56865100b4006fea7a6149bbc3589b25e23), [9ffee29](https://github.com/aylinRsl/FSWD-Team3/commit/9ffee291c12c0b5d88492d3c230909558986e3f2)   | [Python – sqlite3](https://docs.python.org/3/library/sqlite3.html), [SQLite – Foreign Keys](https://www.sqlite.org/foreignkeys.html) |
| Chat-Funktion gemeinsam mit der Anfragenübersicht verknüpfen (Shared Ownership). | [e579bbf](https://github.com/aylinRsl/FSWD-Team3/commit/e579bbf644c1681e2bb44b86229d77051b0362e4) | Siehe KI-Verzeichnis 1 |
| Funktion zur Anonymisierung von Benutzerkonten implementieren, wobei bestehende Beiträge und Nachrichten erhalten bleiben. | [1ec3f4a](https://github.com/aylinRsl/FSWD-Team3/commit/1ec3f4acc872cdfd107717e1dc2fc18a87978b33 )  | [dd-01](NastasyaB/dd-01.md) |
| Implementierung einer Checklistenfunktion zur Bestätigung der Löschung eines Kontos | [44faed1](https://github.com/aylinRsl/FSWD-Team3/commit/44faed1761070173c2b6b6508dfd3b600f22fd17)  | Siehe KI-Verzeichnis 4 |
| Implementierung einer Admin-Funktion, mit der Administratoren ihr eigenes zugewiesenes Wohnheim wechseln können. . | [96e56bd](https://github.com/aylinRsl/FSWD-Team3/commit/96e56bd968d7976e72cf1f3c0aa4bfb8a1288257)  | [dd-03](NastasyaB/dd-03.md), Siehe KI-Verzeichnis 6 |


## Other Activities

| Activities | Proof, e.g., git commits | Sources used |
|---|---|---|
| Kontaktformular mit automatischem E-Mail-Versand über Flask-Mail und SMTP implementieren. | [03a372f](https://github.com/aylinRsl/FSWD-Team3/commit/03a372f14e9bb5904dc60ab3bd09008c5603b17d), [46e9797](https://github.com/aylinRsl/FSWD-Team3/commit/46e9797e92151fe53ec97133a0da7bb17c9d5477), [54df3a4](https://github.com/aylinRsl/FSWD-Team3/commit/54df3a423afa8f961d7c0298dd51e653ca155955)    | [Flask-Mail Documentation](https://flask-mail.readthedocs.io/en/latest/), [E-Mails mit Flask senden](https://youtu.be/OlVwN2THs3U?si=aUIKBMPk0O76d3KJ) |
| Umgebungsvariablen zur sicheren Verwaltung sensibler Anwendungseinstellungen mithilfe von `.env` konfigurieren. | [1a4963d](https://github.com/aylinRsl/FSWD-Team3/commit/1a4963dfcd48d201960ccae6094f1e5ef045be8c) | [E-Mails mit Flask senden](https://youtu.be/OlVwN2THs3U?si=aUIKBMPk0O76d3KJ) |
| OpenAPI-Spezifikation erstellen und GET-Endpunkte zum Abrufen aller Beiträge sowie einzelner Beiträge im JSON-Format implementieren. | [790f84e](https://github.com/aylinRsl/FSWD-Team3/commit/790f84e16930c31cb3776b8fcb99548f356c2b4a)  | [FSWD Notebook](https://hwrberlin.github.io/fswd/), [Swagger – Paths and Operations](https://swagger.io/docs/specification/v3_0/paths-and-operations/), [API Crashcourse](https://youtu.be/Ha3ls0EAtW8?si=EX7x_sqqYK2UnL42), Siehe KI Verzeichnis 5 |


## Portfolio Ownership

I owned Portfolio **A** in our **4-person** team.

**In addition**, supply ample proof of ownership, primarily through work diary entries, git commit traces, and other useful artifacts. Maintain a table like this.]

| Portfolio Task | Proof |
|---|---|
| **Discovery Process** | |
| Erste Ideen und Konzepte für StudyNet entwickelt, um mögliche Funktionen und Lösungsansätze für die Anwendung zu identifizieren. | [01-dc](https://github.com/aylinRsl/FSWD-Team3/blob/main/docs/product-discovery/material/01-dc/dc.jpeg) |
| Nutzerumfrage konzipiert und durchgeführt, um Bedürfnisse, Erwartungen und Erfahrungen potenzieller Nutzer zu erfassen. Erstellt von: Miriam Kouweider  | [02-up](https://github.com/aylinRsl/FSWD-Team3/tree/main/docs/product-discovery/material/02-up), [Target Users + Problems](https://github.com/aylinRsl/FSWD-Team3/blob/main/docs/product-discovery/02-users-problems.md) |
| Lösungsvorschläge und Empfehlungen auf Grundlage der identifizierten Nutzerprobleme und Rechercheergebnisse entwickelt. Erstellt von: Aylin Rasul Cervino | [Solution Elements](https://github.com/aylinRsl/FSWD-Team3/blob/main/docs/product-discovery/03-solution-elements.md) |
| **API-Entwicklung** | |
| OpenAPI-Spezifikation (`openapi.yaml`) erstellt, um die Struktur und Funktionalität der StudyNet-API zu dokumentieren. | [790f84e](https://github.com/aylinRsl/FSWD-Team3/commit/790f84e16930c31cb3776b8fcb99548f356c2b4a#diff-55f12a9f17b4ba61d3e37852150b7d78b8aedbe3629bc4ce8173d4b572297a54) |
| Zwei GET-Endpunkte implementiert: `GET /api/posts` zum Abrufen aller Beiträge und `GET /api/posts/{post_id}` zum Abrufen eines einzelnen Beitrags. | [790f84e](https://github.com/aylinRsl/FSWD-Team3/commit/790f84e16930c31cb3776b8fcb99548f356c2b4a#diff-55f12a9f17b4ba61d3e37852150b7d78b8aedbe3629bc4ce8173d4b572297a54) |
| Zugriff auf die API durch Login-Prüfungen und wohnheimbezogene Datenfilter eingeschränkt, sodass Nutzer ausschließlich Beiträge ihres eigenen Wohnheims abrufen können. | [1662eb8](https://github.com/aylinRsl/FSWD-Team3/commit/1662eb8fff6aec4fdd9987e9adb26645f4b692ca) |

---

## Design Decisions that I led

- [01: Username und E-Mail für gelöschte Konten bleibt eindeutig](../design-decisions/NastasyaB/dd-01.md)
- [02: Gemeinsames Admin-Konto](../design-decisions/NastasyaB/dd-02.md)
- [03: Zentrale Administration mehrerer Wohnheime über ein Dropdown-Menü](../design-decisions/NastasyaB/dd-03.md)
---

## AI Directory

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
|---|---|---|---|---|
| 01 | ChatGPT | Chat-Verknüpfung | `app.py`, `anfragen.html` | "ich habe chat funktionen erstellen jetzt wollte ich diese mit jetzt chatten button in anfragen verknüpfen damit beim klicken werden einen chat zwischen user erstellt" |
| 02 | ChatGPT | Profil-Layout zentrieren. | `profile.html` | "diese war früher zentriert, wie kann ich das machen damit es wieder central ist?" |
| 03 | ChatGPT | Kontoanonymisierung | `app.py`, `profile.html` | Unterstützung bei der dazugehörigen Bestätigungsfunktion mit Checkliste. |
| 04 | ChatGPT | API-Dokumentation | `openapi.yaml` | Unterstützung bei der Erstellung und Strukturierung der OpenAPI-Spezifikation. |
| 05 | ChatGPT | Admin-Funktion zum Dormitorieswechseln | `app.py`, `profile.html` | "ich erstelle eine dropdown funktion zum dormitorieswechseln, wie beschränke ich diese damit es nur für admin gilt?" |
| 06 | ChatGPT | Grammatik- und Formulierungshilfe | Dokumentation | Unterstützung bei der Korrektur grammatikalischer Fehler und der Verbesserung von Satzformulierungen. |
| 07 | ChatGPT | CSRF-Schutz | `app.py`, `profile.html`, `anfragen.html` | "was ich mich immer so verwirre ist mit dem csrf schutz. hast du gesehen wo diese woanders implementiert werden und mir erklären?" |

