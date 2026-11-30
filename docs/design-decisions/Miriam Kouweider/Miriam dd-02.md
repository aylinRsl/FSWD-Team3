[← Design Decisions](README.md)

# 01: Bei SQL-Plain bleiben oder auf SQL Alchemy wechseln.
| Property | Value |
|--:|:--|
| **Status** | 🟢 Decided |
| **Updated** | 16.11.2026 |
| **Lead** | [Miriam Kouweider] (docs/contributors/miriam-kouweider.md)

## Problem Statement

Bei der Gestaltung der Beitragsübersicht stellte sich die Frage, wie Nutzer\*innen passende Anfragen und Angebote möglichst einfach finden können. Dabei wollten wir sowohl das gezielte Finden bestimmter Themen als auch das offene Durchstöbern der Beiträge unterstützen. Die Oberfläche sollte übersichtlich bleiben und ohne viele Eingaben bedienbar sein.

## Decision

Wir entschieden uns für wenige, direkt sichtbare Kategorien, der den Großteil der erwarteten Anfragen abdecken sollen. Beim Erstellen eines Beitrags wählen Nutzer\*innen eine passende Kategorie aus. Für Beiträge, die sich keiner der vorgegebenen Kategorien zuordnen lassen, steht "Sonstiges“ zur Verfügung.

In der Übersicht können Nutzer\*innen mit einem Klick die Beiträge einer Kategorie anzeigen lassen. Über "Alle“ gelangen sie zurück zur vollständigen Übersicht.

Diese Lösung benötigt wenige Bedienschritte und vermeidet eine umfangreiche Filtermaske mit mehreren Auswahlmöglichkeiten. Die vorgegebenen Kategorien sorgen außerdem für eine einheitliche Zuordnung der Beiträge und erleichtern die Orientierung.

Im ursprünglichen UI-Entwurf war eine Suchleiste vorgesehen. Wir entschieden uns dagegen, da wir davon ausgehen, dass Nutzer\*innen die Plattform auch ohne konkreten Suchbegriff besuchen, um aktuelle Beiträge anzusehen und mögliche Unterstützung anzubieten. Kategorien ermöglichen ihnen einen Einstieg, ohne vorher genau wissen zu müssen, wonach sie suchen.

Außerdem können ähnliche Anfragen unterschiedlich beschrieben werden, beispielsweise als "Mathehilfe" oder "Nachhilfe in Mathematik“. Eine einfache Textsuche könnte dadurch relevante Beiträge übersehen. Eine gemeinsame Kategorie "Lernen & Nachhilfe“ bündelt diese Beiträge unabhängig von ihrer Formulierung.

*Decision was taken by:* Miriam Kouweider

## Regarded options

We considered the following options:

+ Suchleiste
+ Umfangreicher Filtermaske

| Criterion | Umfangreiche Filtermaske | Suchleiste | Kategorien |
| --- | --- | --- | --- |
| **UI-Design** | ❌ Mehrere Auswahlfelder oder separater Filterbereich erforderlich | ❌ Zusätzliches Eingabefeld und gegebenenfalls Suchbutton | ✔️ Direkt sichtbare Themenauswahl |
| **Implementation** | ❌ Mehrere Filter und deren Kombinationen verarbeiten und testen | ❌ Zusätzliche Verarbeitung von Suchbegriffen erforderlich | ✔️ Abfrage anhand einer vorgegebenen Kategorie |
| **Search interaction** | ✔️ Präzise Eingrenzung | ✔️ Konkrete Suche möglich (passender Suchbegriff nötig) | ❌ Themenauswahl mit einem Klick, aber nur grobe Eingrenzung |




← Design Decisions](README.md)

> [!WARNING]
> This is an illustrative Design Decision; replace with your own content.
>
> You may delete this `!WARNING` box.

# 000: How to access the database - SQL or SQLAlchemy 

| Property | Value |
|--:|:--|
| **Status** | 🟢 Decided |
| **Updated** | 30 Oct 2026 |
| **Lead** | [Jane Dane](../contributors/jane-dane.md) |

## Problem Statement

Should we perform database CRUD (create, read, update, delete) operations by writing plain SQL or by using SQLAlchemy as object-relational mapper?

Our web application is written in Python with Flask and connects to an SQLite database. To complete the current project, this setup is sufficient.

We intend to scale up the application later on, since we see substantial business value in it.

Therefore, we will likely:

+ Change the database schema multiple times along the way, and
+ Switch to a more capable database system at some point.

## Decision

We stick with plain SQL.

Our team still has to come to grips with various technologies new to us, like Python and CSS. Adding another element to our stack will slow us down at the moment.

Also, it is likely we will completely re-write the app after MVP validation. This will create the opportunity to revise tech choices in roughly 4-6 months from now.

*Decision was taken by:* Jane Dane, John Doe

## Regarded options

We regarded two alternative options:

+ Plain SQL
+ SQLAlchemy

| Criterion | Plain SQL | SQLAlchemy |
| --- | --- | --- |
| **Know-how** | ✔️ We know how to write SQL | ❌ We must learn ORM concept & SQLAlchemy |
| **Change DB schema** | ❌ SQL scattered across code | ❔ Good: classes, bad: need Alembic on top |
| **Switch DB engine** | ❌ Different SQL dialect | ✔️ Abstracts away DB engine |
