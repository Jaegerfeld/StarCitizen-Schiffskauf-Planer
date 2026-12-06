# Quellen und Drittanbieter · Sources and third parties

Stand 06.12.2026. Der Schiffskauf-Planer holt fremde Daten **beim Bau** (Python-Skripte, `urllib`) und legt sie in die Seite; im Browser lädt er zur Laufzeit nur, was unter „Zur Laufzeit nachgeladen“ steht.

**Spalte „Bedingungen“:** „nicht geprüft“ = keine Nutzungsbedingungen gefunden oder nicht gelesen (Stand 06.12.2026).

## Daten

| Quelle | Was | Weg | Bedingungen |
|---|---|---|---|
| [UEX](https://uexcorp.space) (API 2.0) | Kauf- und Mietpreise, Fahrzeugdaten, Terminals | `schiffskauf_planer_bauen.py` beim Bau | nicht geprüft |
| [Star Citizen Wiki API](https://api.star-citizen.wiki) | Komponenten, Steckplätze, Kennwerte mit UEX-Preisen je Händler | `komponenten.py` beim Bau | nicht geprüft |
| Eigene Bildschirmfotos | Vorlage der Draufsichten | eigene Zeichnungen | eigene Werke; Spielinhalt © CIG |

## Zur Laufzeit nachgeladen

| Was | Von | Lizenz | Hinweis |
|---|---|---|---|
| Schriften Exo 2 und Rajdhani | Google Fonts (`fonts.googleapis.com`, `fonts.gstatic.com`) | SIL Open Font License | ohne Verbindung Systemschriften; Google sieht dabei deine IP-Adresse |

## Marke und Fan-Hinweis

Inoffizielle Fan-Seite, nicht mit Cloud Imperium Games verbunden (Hinweis nach Abschnitt XIII der [RSI-Nutzungsbedingungen](https://robertsspaceindustries.com/en/tos), Stand 30.10.2026). Star Citizen® ist eine Marke von Cloud Imperium Games. Kostenlos, ohne Werbung, ohne Gebühren.

---

## English

Third-party data is fetched **at build time** and baked into the page: UEX, the Star Citizen Wiki API and own drawings. Terms of use of these sources were not checked. Run-time downloads: Google Fonts (OFL). This is an unofficial Fansite, not affiliated with Cloud Imperium Games; Star Citizen® is a trademark of CIG; game content © CIG. Free, no ads, no fees.
