[← Design Decisions](../README.md)

# 01: Bei Plain SQL bleiben oder auf SQL Alchemy wechseln.
| Property | Value |
|--:|:--|
| **Status** | 🟢 Decided |
| **Updated** | 16.11.2026 |
| **Lead** | [Miriam Kouweider] (docs/contributors/miriam-kouweider.md)

## Problem Statement
Wir mussten uns die Frage stellen, wie wir die Datenbankzugriffe gestalten möchten. Dabei hatten wir die Wahl zwischen Plain SQL und SQLAlchemy. Wir wollten früh mit der Implementierung unserer Webanwendung beginnen. Deshalb entschieden wir uns vor der Vorlesung SQLAlchemy, die Datenbank mit SQL aufzusetzten. Nach der VL zu SQLAlchemy stellte sich jedoch erneut die Frage ob wir nun bei SQL plain bleiben wollen oder doch umsteigen möchten.

## Decision

Wir entschieden uns bei Plain SQL zu bleiben, dies hatte mehrere Gründe. Der entscheidenste Grund war, dass wir im letztes Semester ein sehr umfangreiches Datenbankmodul hatten, was wir alle gut abgeschlossen hatten. Deshalb sind wir schon vertraut mit SQL und fühlen uns auch sicher in der Anwendung.

Auch waren die ganzen vielen neuen Tehmen in Full-Stack für uns schon sehr anspruchsvoll, sodass wir keine weitere Technologie hinzunehmen wollten. Da die zusätzliche Einarbeitung uns möglicherweise überfordert hätte und auch dasngesamte Projekt verzögern hätte können. 

Außerdem hatten wir usnere Datenbank bereits mit Plain SQL aufgesetzt, weshalb wir uns auch aus Zeitgründen, gegen SQLAlchemy entschieden.

*Decision was taken by:* Miriam Kouweider

## Regarded options

We considered the following options:

+ Plain SQL
+ SQLAlchemy

| Criterion | Plain SQL| SQLAlchemy |
| --- | --- | --- |
| **Know-how** |✔️ Vorhandene SQL-Kenntnisse aus dem letzten Semester | ❌ Zusätzliche Einarbeitung erforderlich |
| **Implementation** |✔️ Bereits aufgesetzte Datenbank und bisherige Implementierung können weiterverwendet werden| ❌ Zusätzlicher Anpassungsaufwand bei der bisherigen Implementierung |
| **Maintainability** | ❌ Bei Änderungen der Datenbankstruktur müssen mehrere SQL-Abfragen angepasst werden| ✔️ Zentrale Definition der Datenbankmodelle reduziert Anpassungsaufwand |
