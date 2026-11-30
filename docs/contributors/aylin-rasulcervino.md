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

[First, briefly describe the vertical feature(s) that you owned.

Next, provide a **step-by-step walkthrough** of owned vertical feature(s) that examiner can follow in app. Ensure this matches actually implemented functionality.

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

- [00: Privatchat](../design-decisions/dd-00.md)
- [01: Speicherung der post_helper in der DB](../design-decisions/dd-01.md)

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