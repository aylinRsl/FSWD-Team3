[← Documentation Home](README.md)

# Value Proposition
>StudyNet - eine Plattform für gegenseitige Unterstützung, Vernetzung und Gemeinschaft in Studierendenwohnheimen.

## Target Users and Their Problems

Die Plattform richtet sich an zwei Nutzer\*Innengruppen, die beide im selben Studierendenwohnheim leben: Bewohner\*Innen, die Hilfe brauchen, und Bewohner\*Innen, die Hilfe, Dinge oder Fähigkeiten abieten können. Eine Person kann auch je nach Situation beide Rollen einnehmen.

### Demand Side: Hilfesuchende Student\*Innen

Das sind Studierende, die im Wohnheim leben und im Alltag auf kleine Probleme stoßen, z.B. Möbelaufbau, fehlendes Werkzeug, ein Paket, welches nicht angenommen werden kann, oder ein verlorener Gegenstand. Für solche Kleinigkeiten professionelle Dienstleister\*Innen zu beauftragen ist oft unverhältnismäßig teuer und aufwändig. Hilfe von Mitbewohner\*Innen des Wohnheims wäre praktischer, aber ohne direkten bestehenden Kontakt kann es mit Unsicherheiten verbunden sein, andere anzusprechen. Besonders internationale Student\*Innen, die neu in der Stadt sind und noch niemanden kennen, können diese Hemmschwelle haben.

### Supply Side: Hilfsbereite Bewohner\*Innen

Das sind Studierende im selben Wohnheim, die Zeit, Werkzeug oder Know-how haben wie z.B. handwerkliche oder technische Fähigkeiten und diese gerne einsetzen würden, um anderen zu helfen. Ihnen fehlt nur ein einheitlicher Ort, an dem sichtbar wird, wer gerade Hilfe benötigt. Sie wollen sich nützlich machen (z.B. weil sie einen niche Skill haben), Leute kennenlernen und Teil einer Gemeinschaft sein, sei es durch gegenseitige Hilfe, Ausdrücke der Dankbarkeit (z.B. ein selbst gekochtes Essen) oder auch eine kleine finanzielle Gegenleistung.

## Our Platform Solution

Unsere Plattform soll solche Informationen an einem einheitlichen Ort bündeln, sodass sich die Studierenden untereinander vernetzen können. 
Bewohner\*Innen können:
* __Hilfe anbieten oder suchen__ - z.B. beim Möbelaufbau oder technischen Problemen
* __verlorene Gegenstände__ wiederfinden oder gefundene Dinge melden
* __Tools und Skills__ miteinander teilen 
* Direkt miteinander __kommunizieren__ und sich unterstützen

Dabei muss Hilfe nicht immer auf einer sofortigen Gegenleistung beruhen, wer beispielsweise heute jemanden unterstützt erhält morgen vielleicht selbst Hilfe. Auch ein selbst gekochtes Essen oder eine kleine Aufmerksamkeit kann Dankbarkeit zum Ausdruck bringen. Selbstverständlich besteht dennoch die Option, eine monetäre Gegenleistung anzubieten.


### Solution for the Demand Side

Hilfesuchende können ihr Anliegen als Beitrag einstellen und kategorisieren (z.B. Hilfe gesucht, Materialien gesucht, verlorener Gegenstand), statt einzelne Personen direkt ansprechen zu müssen. Durch die Filterung nach Kategorien finden sie passende Angebote und über einen Privatchat können sie Kontakt aufnehmen. So sparen sie Zeit und eventuell Geld und ihre Hemmschwelle sinkt, da die Hilfsbereitschaft durch die Plattform bereits sichtbar wird.

### Solution for the Supply Side

Hilfsbereite Personen sehen auf der Plattform, wo Hilfe gebraucht wird, und sie können Beiträge nach passenden Kategorien filtern. Sie können selbst Angebote erstellen oder gefundene Gegenstände melden. Über die Statusverwaltung (z.B. offen, erledigt) bleiben die Anzeigen übersichtlich und sie können Mitbewohner\*Innen kennenlernen und Teil einer unterstützenden Community werden.

### Mehrwert
* __Hilfsbereitschaft__ wird sichtbar
* __Kontaktaufnahme und Vernetzung__ innerhalb der Community wird ermöglicht
* Nutzer\*Innen __sparen Zeit und Geld__
* Es wird __Unsicherheiten und sozialer Isolation__ entgegengewirkt
* __Persönliche Beziehungen und ein Gefühl von Gemeinschaft werden aufgebaut__

### Kernfunktionen
* __Registrierung und Login__
* __Überprüfung der Zugangsberechtigung__
* __Beiträge erstellen und kategorisieren__
* __Beiträge nach Kategorien filtern__
* __Privatnachrichten verschicken__
* __Statusverwaltung__

## Happy Paths

### Demand-Side Happy Path

1. Bewohner\*In registriert sich und loggt sich ein
2. Die Person erstellt einen Beitrag, z.B. "Hilfe beim Möbelaufbau gesucht" und wählt die passende Kategorie aus
3. Eine hilfsbereite Person meldet sich per Privatnachricht
4. Details werden im Privatchat ausgetauscht
5. Die Hilfe findet statt und der Beitrag wird auf "erledigt" gesetzt

### Supply-Side Happy Path
1. Bewohner*In registriert sich und loggt sich ein
2. Die Person sieht sich die Beiträge an und kann diese auch nach Kategorien filtern.
3. Ein passender Beitrag wird gefunden, die Person schreibt eine Privatnachricht
4. Nach Absprache hilft die Person vor Ort und erhält ggf. eine Gegenleistung (oder auch nicht)
5. Optional: Die Person kann selber eigene Angebote einstellen

### Ablaufdiagramm

![Ablaufdiagramm StudyNet](assets/StudyNet-Ablaufdiagramm.png)

---

## Initial Target Scope (as per Assignment)

Der ursprüngliche UI-Entwurf diente als Grundlage für die Festlegung des Funktionsumfangs und Design von StudyNet. Zu Beginn waren sechs Ansichten geplant:

- **Registrierung:** Erstellung eines Benutzerkontos mit Vor- Nachname,Uni-Mail und Passwort.
- **Login:** Anmeldung mit Uni-Mail und Passwort.
- **Anfragenübersicht:** Darstellung aktueller Anfragen und Angebote mit einer Suchfunktion.
- **Anfrage erstellen:** Möglichkeit Unterstützung zu suchen oder anzubieten. Anfrage mit Titel, Beschreibung, Standort und Datumsangabe. 
- **Chat:** Kommunikation zwischen den Bewohner\*innen.
- **Profil:** Übersicht über das eigene Benutzerkonto, eigene Anfragen, Angebote und Chats.

<img src="assets/UI-Design/Ui-DesignKomplett.png" width="60%">


## Final Scope

Im laufe der Implementierung wurder der ursprüngliche geplante Umfang von StudyNet angepasst und erweitert. Die finale Anwenung umfasst folgende Ansichten und Funktionen:

- **Startseite:** Öffentlich erreichbare Startseite, hier wird die Anwendung kurz vorgestellt. Navigationsleiste unterscheidet sich je nach Anmeldestatus.
- **Registrierung:** Erstellung eines Benutzerkontos mit Username, Uni-Mail, Wohnheimauswahl, Wohnheimcode und Passwort.
- **Login:** Anmeldung mit Uni-Mail und Passwort, möglichkeit angemeldet zu bleiben.
- **Anfragenübersicht:** Darstellung aktueller Anfragen und Angebote mit Filterung nach vorgegebenen Kategorien und man kann direkt Kontakt aufnehmen
- **Anfrage erstellen:** Möglichkeit Unterstützung zu suchen oder anzubieten. Anfrage mit Titel, Beschreibung, Kategorie, Gegenleistung und optional Details zur Gegenleistung.
- **Meine Beiträge:** Übersicht über die eigenen Beiträge, filtern zwischen Suche und Angebot. Auch hat man die Möglichkeit die Anfrage zu Bearbeiten, löschen und als erledigt zu markieren.
- **Chat:** Kommunikation zwischen den Bewohner\*innen.
- **Profil:** Übersicht über das eigene Benutzerkonto, eigene Anfragen, Angebote und Chats und die Möglichekit sein Konto zu löschen
- **Informationsseiten** Zusätzliche Informationen über StudyNet, Community-Richtlinien, Datenschutz, Impressum und ein Kontaktformular. 
