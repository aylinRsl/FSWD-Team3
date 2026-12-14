![StudyNet-Logo](webapp/static/css/Images/StudyNetLogo.png)

Eine Plattform für gegenseitige Unterstützung, Vernetzung und Gemeinschaft in Studierendenwohnheimen.

Bewohner\*Innen können Hilfe suchen oder anbieten, verlorene und gefundene Gegenstände melden sowie Tools und Skills teilen. 

Mehr dazu in der [Dokumentation](docs/README.md) sowie in der  [Value Proposition](docs/01-value-proposition.md).

> Projekt im Rahmen des Moduls Full-Stack Web Development (HWR Berlin), Team 3 "StudyNet".

## Team

* [Aylin Rasul C.](docs/contributors/aylin-rasulcervino.md)
* [Miriam Kouweider](docs/contributors/miriam-kouweider.md)
* [Nastasya Bernadette](docs/contributors/nastasya-bernadette.md)
* [Narin Edebali](docs/contributors/narin-edebali.md)

## Features

* Registrierung nur mit Uni-E-Mail und Wohnheim-Code (Identitätsprüfung)
* Login, Logout, „Anmeldung speichern“ (14 Tage)
* Beiträge („Ich suche“ / „Ich biete an“) erstellen, bearbeiten, löschen
* Status offen / erledigt
* Beiträge des eigenen Wohnheims nach Kategorie filtern
* Privatchat zwischen zwei Bewohner\*Innen
* Profil mit eigenen Anfragen, Angeboten und Chats, Konto löschen
* Kontaktformular

## Tech Stack

* __Frontend:__ Jinja2-Templates, Bootstrap 5.3 (CDN), CSS
* __Backend:__ Python, Flask 3.1, Flask-WTF / WTForms, Flask-Mail
* __Database:__ SQLite mit Plain SQL (siehe [DD Plain SQL](docs/design-decisions/MiriamK/dd-02.md))
* __Other:__ Werkzeug (Passwort- und Code-Hashing mit scrypt), python-dotenv

## Setup

**Voraussetzungen:** Python 3.10 oder neuer, Git

1. Repository klonen:
   ```
   git clone https://github.com/aylinRsl/FSWD-Team3.git
   cd FSWD-Team3
   ```
2. Virtuelle Umgebung erstellen und aktivieren:

   Windows (CMD):
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
   Windows (PowerShell):
   ```
   python -m venv venv
   venv\Scripts\Activate.ps1
   ```
   macOS:
   ```
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Abhängigkeiten installieren (im Ordner `FSWD-Team3`):
   ```
   pip install -r requirements.txt
   ```
4. In den App-Ordner wechseln:
   ```
   cd webapp
   ```
5. Datenbank: Die Datei `webapp/instance/studynet.sqlite` ist bereits mit Testdaten im Repository enthalten. Es ist **kein** weiterer Schritt nötig.

   Optional, um die Datenbank neu aufzusetzen (**löscht alle Testdaten und Test-Accounts**):
   ```
   flask init-db
   ```
6. Optional, für den E-Mail-Versand (Bestätigungslink bei der Registrierung, Kontaktformular): Im Ordner `webapp` eine Datei `.env` mit folgendem Inhalt anlegen und eigene Gmail-Zugangsdaten eintragen:
   ```
   MAIL_USERNAME=adresse@gmail.com
   MAIL_PASSWORD=app-passwort
   ```
   Nicht das normale Gmail-Passwort verwenden, sondern ein App-Passwort:
   ```
   Google-Konto → Sicherheit → Bestätigung in zwei Schritten → App-Passwörter
   ```
   Die `.env`-Datei darf nicht auf GitHub hochgeladen werden.

   Ohne `.env` läuft die App trotzdem: Bei der Registrierung wird der Bestätigungslink im Terminal ausgegeben (Zeile `Verifizierungslink: ...`) und kann im Browser geöffnet werden. Die Test-Accounts unten sind bereits bestätigt.

7. App starten:
   ```
   flask run
   ```
8. Im Browser öffnen: http://127.0.0.1:5000/

## Test-Zugänge

**Hinweis**
- **Test-Account 1:** Einen Beitrag erstellen
- **Test-Account 2:** Dem zuvor erstellten Beitrag suchen und einen Chat starten.
- **Test-Account 3:** Einen Account in einem anderen Wohnheim registrieren, um die Wohnheimbeschränkung zu überprüfen. Der zuvor erstellte Beitrag darf dort nicht angezeigt werden.

| E-Mail | Passwort | Wohnheim |
| :-- | :-- | :-- |
| test1@stud.hwr-berlin.de | 12345678 |Wohnheim Haus Unger |
| test2@stud.hwr-berlin.de | 12345678 |Wohnheim Haus Unger |
| Freiwählbar | Freiwählbar | Oberfeldstraße (Victor Jara), Wassertorplatz |



Wohnheim-Codes für eine eigene Registrierung (Projektkontext, keine echten Codes):

| Wohnheim | Code |
| :-- | :-- |
| Oberfeldstraße (Victor Jara) | Ober-ahWJ-4rTd |
| Wassertorplatz | Wass-4FkV-m9tT |
| Haus Unger | Unge-0Yww-RZHA |

## Usage (Happy Path)

1. Mit Test-Account 1 einloggen.
2. Unter **„Anfragen“** die Beiträge des eigenen Wohnheims ansehen und nach Kategorie filtern.
3. Über **„+ Anfrage erstellen“** einen Beitrag veröffentlichen, z. B. „Suche Bohrmaschine“, Kategorie „Tools & Skills“.
4. In einem privaten Browserfenster mit Test-Account 2 (selbes Wohnheim) einloggen, den Beitrag unter „Anfragen“ finden und **„Jetzt chatten“** klicken, Nachricht senden.
5. Als Test-Account 1 unter **„Chats“** antworten.
6. Unter **„Meine Beiträge“** den Beitrag **„Als erledigt markieren“** → er verschwindet aus „Anfragen“.

## Projektstruktur

```
FSWD-Team3/
├── README.md
├── LICENSE
├── requirements.txt          # Abhängigkeiten
├── docs/                     # Projektdokumentation
└── webapp/
    ├── app.py                # App, Konto-, Chat-, Profil-, API- und statische Routen
    ├── auth.py               # load_logged_in_user, @login_required
    ├── chat.py               # Datenbankzugriffe für den Chat
    ├── database.py           # DB-Verbindung, flask init-db
    ├── forms.py              # WTForms-Formulare
    ├── posts.py              # Blueprint: CRUD für Beiträge
    ├── instance/
    │   └── studynet.sqlite   # Datenbank mit Testdaten
    ├── sql/                  # Schema und Stammdaten
    ├── static/
    │   ├── api/              # OpenAPI-Spezifikation der REST-API
    │   └── css/              # Stylesheets und Bilder
    └── templates/            # Jinja2-Templates
```

## Lizenz

[MIT](LICENSE)