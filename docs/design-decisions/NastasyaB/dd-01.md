[← Design Decisions](../README.md)

# 001: Username für gelöschte Konten bleibt eindeutig

| Property | Value |
|--:|:--|
| **Status** | 🟢 Decided |
| **Updated** | 30.11.2026 |
| **Lead** | [Nastasya Bernadette] (docs/contributors/nastasya-bernadette.md)

## Problem Statement

Beim Löschen eines Benutzerkontos sollen die persönlichen Daten des Nutzers aus Datenschutzgründen entfernt werden. Der zugehörige Datensatz soll jedoch weiterhin in der Datenbank bestehen bleiben.

Dadurch bleiben auch die mit dem Nutzer verknüpften Daten, beispielsweise die Chatverläufe und erstellten Anfragen oder Angebote, erhalten. So müssen keine abhängigen Datensätze gelöscht werden, nur weil ein Benutzer sein Konto löscht.

Eine Herausforderung besteht dabei in der Eindeutigkeit des Usernames. Da der Username in der Datenbank als `UNIQUE` definiert ist, kann er nicht einfach geleert werden. Würden alle gelöschten Konten denselben leeren Username erhalten, wäre die Eindeutigkeitsbedingung nicht mehr erfüllt.

## Decision

Wir entschieden uns dafür, den Username eines gelöschten Kontos durch `deleted_<id>` zu ersetzen. Dabei wird die jeweilige User-ID an den Präfix `deleted_` angehängt, sodass jeder gelöschte Account einen individuellen und weiterhin eindeutigen Username erhält.

Die übrigen persönlichen Daten des Nutzers, wie E-Mail-Adresse und Passwort, werden ebenfalls gelöscht. Der Datensatz selbst bleibt jedoch in der Datenbank bestehen. Dadurch bleiben bestehende Verknüpfungen zu anderen Datensätzen, beispielsweise Chatverläufe, Anfragen und Angebote, erhalten.

*Decision was taken by:* Nastasya Bernadette

## Regarded options

We considered the following options:

+ Datensatz vollständig aus der Datenbank löschen
+ Username durch einen eindeutigen Platzhalter ersetzen

| Criterion | Datensatz löschen | Datensatz beibehalten und Username ersetzen |
| --- | --- | --- |
| **Data retention** | ❌ Verknüpfte Daten könnten ebenfalls betroffen sein | ✔️ Bestehende Datensätze bleiben erhalten |
| **Privacy** | ✔️ Persönliche Daten werden vollständig mit dem Datensatz entfernt | ✔️ Persönliche Daten können gezielt entfernt werden. Username wird anonymisiert |
| **Implementation** | ❌ Abhängige Datensätze und Foreign Keys müssen berücksichtigt werden | ✔️ Eindeutiger Platzhalter kann automatisch anhand der User-ID erstellt werden |
| **Username uniqueness** | ✔️ Username wird mit dem Datensatz entfernt | ✔️ Jeder gelöschte Account erhält einen individuellen Username |