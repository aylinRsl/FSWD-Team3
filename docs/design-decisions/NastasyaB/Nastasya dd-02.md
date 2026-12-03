[← Design Decisions](../README.md)

# 002: Gemeinsames Admin-Konto

| Property | Value |
|--:|:--|
| **Status** | 🟢 Decided |
| **Updated** | 30.11.2026 |
| **Lead** | [Nastasya Bernadette] (docs/contributors/nastasya-bernadette.md)

## Problem Statement

Für die Verwaltung der Plattform wird ein Admin-Zugang benötigt, über den administrative Funktionen ausgeführt werden können.

Ursprünglich war vorgesehen, für jede Person mit administrativen Aufgaben ein eigenes Benutzerkonto mit entsprechenden Admin-Berechtigungen zu erstellen. Dies hätte jedoch zusätzlichen Implementierungsaufwand bedeutet, da neben der normalen Benutzerverwaltung auch individuelle Admin-Konten und deren Berechtigungen berücksichtigt werden müssten.

## Decision

Wir entschieden uns stattdessen für ein gemeinsames Admin-Konto, auf das alle Personen mit administrativen Aufgaben zugreifen können.

Dadurch muss nur ein einziges Konto mit Admin-Berechtigungen eingerichtet und verwaltet werden. Diese Lösung reduziert den Implementierungsaufwand und vereinfacht die Verwaltung der administrativen Zugänge.

*Decision was taken by:* Nastasya Bernadette

## Regarded options

We considered the following options:

+ Individuelle Admin-Konten für jede Person
+ Ein gemeinsames Admin-Konto für alle Administrator*innen

| Criterion | Individuelle Admin-Konten | Gemeinsames Admin-Konto |
| --- | --- | --- |
| **Implementation** | ❌ Zusätzliche Einrichtung und Verwaltung mehrerer Admin-Konten | ✔️ Nur ein Admin-Konto muss eingerichtet werden |
| **Account management** | ❌ Jedes Konto muss einzeln verwaltet werden | ✔️ Gemeinsamer Zugang für alle Administrator*innen |
| **Access control** | ✔️ Individuelle Zuordnung von Admin-Berechtigungen möglich | ✔️ Alle Administrator*innen haben dieselben Berechtigungen |