# Quellen und Drittanbieter · Sources and third parties

Stand 06.12.2026. Der Schiffskauf-Planer holt fremde Daten **beim Bau** (Python-Skripte, `urllib`) und legt sie in die Seite; im Browser lädt er zur Laufzeit nur, was unter „Zur Laufzeit nachgeladen“ steht.

**Spalte „Bedingungen“:** „nicht geprüft“ = keine Nutzungsbedingungen gefunden oder nicht gelesen (Stand 06.12.2026).

## Daten

| Quelle | Was | Weg | Bedingungen |
|---|---|---|---|
| [UEX](https://uexcorp.space) (API 2.0) | Kauf- und Mietpreise, Fahrzeugdaten, Terminals | `schiffskauf_planer_bauen.py` beim Bau | nicht geprüft |
| [Star Citizen Wiki API](https://api.star-citizen.wiki) | Komponenten, Steckplätze, Kennwerte mit UEX-Preisen je Händler | `komponenten.py` beim Bau | nicht geprüft |
| Spieldaten von Star Citizen (`Game2.dcb`) | Laderaum-Berichtigung: Frachtgitter der Standardausstattung, nur Zahlen und Kennungen | von Hand geprüft, Ergebnis in `laderaum_spiel.json` | Spieldaten © CIG |
| Spieldaten von Star Citizen (`Game2.dcb`, englische `global.ini`) | Wirkung der Materialqualität auf gecraftete Schiffsteile (`qualitaet_spiel.json`) | `werkzeuge/spieldaten/qualitaet_bauen.py` im Bauplan-Planer, Kopie hier | © Cloud Imperium Games; nur Zahlen, Kennungen und Namen |
| [FleetYards.net](https://fleetyards.net) (API v1) | Gegenprobe Laderaum und Spielkennung der Schiffe; keine Daten übernommen außer der Bestätigung | einmalige Abfrage, Ergebnis in `laderaum_spiel.json` | keine Nutzungsbedingungen für Daten gefunden (gelesen 06.12.2026); Code GPL-3.0 |
| Eigene Bildschirmfotos | Vorlage der Draufsichten | eigene Zeichnungen | eigene Werke; Spielinhalt © CIG |

## Zur Laufzeit nachgeladen

| Was | Von | Lizenz | Hinweis |
|---|---|---|---|
| Schriften Exo 2 und Rajdhani | Google Fonts (`fonts.googleapis.com`, `fonts.gstatic.com`) | SIL Open Font License | ohne Verbindung Systemschriften; Google sieht dabei deine IP-Adresse |

## Marke und Fan-Hinweis

Hinweis im Wortlaut, den CIG für Fan-Werke vorgibt (Fankit Agreement, Ziff. 2.7):

> This site is not endorsed by or affiliated with the Cloud Imperium or Roberts Space Industries group of companies. All game content and materials are copyright Cloud Imperium Rights LLC and Cloud Imperium Rights Ltd. Star Citizen®, Squadron 42®, Roberts Space Industries®, and Cloud Imperium® are registered trademarks of Cloud Imperium Rights LLC. All rights reserved.

Kostenlos, ohne Werbung, ohne Gebühren. Die Tools nutzen kein Material aus dem Fankit; Spielbilder sind von CIG geduldet, eine ausdrückliche Erlaubnis gibt es dafür nicht (Einschätzung, siehe RSI-Nutzungsbedingungen Abschnitt XIII).

---

## English

Third-party data is fetched **at build time** and baked into the page: UEX, the Star Citizen Wiki API and own drawings. A small cargo correction table (`laderaum_spiel.json`) is checked by hand against the game data (`Game2.dcb`) and FleetYards.net. Terms of use of these sources were not checked. Run-time downloads: Google Fonts (OFL). This site is not endorsed by or affiliated with the Cloud Imperium or Roberts Space Industries group of companies. All game content and materials are copyright Cloud Imperium Rights LLC and Cloud Imperium Rights Ltd. Star Citizen®, Squadron 42®, Roberts Space Industries®, and Cloud Imperium® are registered trademarks of Cloud Imperium Rights LLC. All rights reserved. Free, no ads, no fees; no Fankit material is used.
