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

**In addition**, supply ample proof of ownership, primarily through exemplary git commit traces. For every vertical feature you owned, maintain a table like this.]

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

- [01: Username für gelöschte Konten bleibt eindeutig](../design-decisions/NastasyaB/dd-01.md)
- [02: Gemeinsames Admin-Konto](../design-decisions/NastasyaB/dd-02.md)

---

## AI Directory

[You must maintain a comprehensive AI Directory, as per [FB1 Regulations on Generative AI Use](../assets/pdf/FB1_KI_Regelung_DE_ENG.pdf). "Catch-all" disclosure (like "AI Tool used for bugfixing") is generally not sufficient. You may list an *AI Tool* multiple times, e.g., if you have used it for different purposes / in different parts of your project. Any use of Agentic AI is **strictly prohibited**.]

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  |         |                |                                 |                             |
| 02  |         |                |                                 |                             |
| ... |         |                |                                 |                             |
