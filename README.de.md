# StarCitizen-Schiffskauf-Planer

**Version 1.2.1** · 🇩🇪 Deutsch · [🇬🇧 English](README.md)

Ein Schiffskauf-Planer für *Star Citizen*: Du siehst, **wo jedes Schiff am günstigsten ist** und
**was an deinem Standort verkauft wird**, und sammelst deine Auswahl auf einer Merkliste mit Budget.

**▶ Online nutzen:** im SC Cockpit: https://jaegerfeld.github.io/sc-cockpit/#/flotte/schiffskauf · Einzelseite: https://jaegerfeld.github.io/StarCitizen-Schiffskauf-Planer/app.html
**▶ Offline nutzen:** [`SC_Schiffskauf_Planer.html`](SC_Schiffskauf_Planer.html) herunterladen und per Doppelklick öffnen.

Die App ist **eine einzige HTML-Datei**, ohne Installation und ohne Server. Die Oberfläche ist
**zweisprachig (Deutsch/Englisch)** und wird in der Kopfzeile umgeschaltet.

## Funktionen

- **Nach Schiff:** alle ingame kaufbaren Schiffe und Fahrzeuge mit günstigstem Standort und den Preisen anderswo.
- **Nach Standort:** Angebote gruppiert nach System und Standort, verglichen mit dem günstigsten Ort.
- **Sortieren** nach Name, Hersteller, Preis, Standort, Fracht, Crew oder Länge.
- **Filtern** nach Suche, System, Standort, Rolle, Budget, Hersteller, Art und Mindestfracht.
- **Leihschiffe (optional):** Ein Schalter ergänzt beide Ansichten um Tagesmieten und Mietstationen.
- **Merkliste:** Kaufort je Schiff wählen, Kaufstopps, Summe und Budget-Rest sehen.
- **Komponenten (Vorschau):** Schilde, Kraftwerke, Kühler, Quantum, Radar, Waffen, Türme, Raketen, Bergbaulaser mit Modulen, Bergungsköpfe mit Scraper-Modulen und Traktorstrahlen eines
  Schiffs tauschen, nur passende Teile, mit Summen und Einkaufsliste (günstigster Händler, alle Händler zum
  Aufklappen). Zunächst 47 Schiffe von Aegis, Anvil, Argo, Consolidated Outland, Crusader, Drake, Kruger, Mirai, MISC, RSI und Vanduul (Namen nach Schema „Hersteller Schiffsname“); Schiffsliste mit Suche, Filter und Sortierung, Ansehen zur Probe ohne Flotte; eigene Flotte (gleiche Modelle mehrfach möglich), Bestückung je Schiff im Browser gespeichert und als Link teilbar; Waffen mit Schaden/s, Alpha und Reichweite.
- **Tägliche Daten:** Die Online-Version wird jeden Tag neu gebaut. Der Knopf in der App lädt deren
  `data.json`, auch aus einer Offline-Kopie.

## Daten neu bauen

- **Windows:** [`Schiffskauf_Planer_aktualisieren.bat`](Schiffskauf_Planer_aktualisieren.bat) doppelklicken
- **Linux/macOS:** `./Schiffskauf_Planer_aktualisieren.sh`
- **direkt:** `python schiffskauf_planer_bauen.py`

Braucht **Python 3.9+**, nur Standardbibliothek.

## Datenquellen

Kauf- und Mietpreise, Fahrzeugdaten und Terminals: [UEX](https://uexcorp.space) (öffentliche API). Die Preise
sind Community-Meldungen und können dem Spiel hinterherhinken, also vor dem Kauf im Spiel gegenprüfen.
Komponenten, Steckplätze und Kennwerte: [Star Citizen Wiki API](https://api.star-citizen.wiki) (Spieldaten des
Live-Patches, mit den UEX-Preisen je Händler). Die Draufsichten sind eigene Zeichnungen nach eigenen Screenshots.
Wirkung der Materialqualität auf gecraftete Teile: Spieldaten (`qualitaet_spiel.json`). Die Datei entsteht im
[Bauplan-Planer](https://github.com/Jaegerfeld/StarCitizen-Bauplan-Planer) mit `werkzeuge/spieldaten/qualitaet_bauen.py`; nach jedem Patch neu bauen und hierher kopieren.
Laderaum-Berichtigung (`laderaum_spiel.json`): Wo die Spieldaten (`Game2.dcb`) und [FleetYards.net](https://fleetyards.net)
denselben, von UEX abweichenden Laderaum nennen, zeigt die Seite den Spielwert und darunter den UEX-Wert.

## Hinweis

Alle Quellen mit Bedingungen: [QUELLEN.md](QUELLEN.md). This site is not endorsed by or affiliated with the Cloud Imperium or Roberts Space Industries group of companies. All game content and materials are copyright Cloud Imperium Rights LLC and Cloud Imperium Rights Ltd. Star Citizen®, Squadron 42®, Roberts Space Industries®, and Cloud Imperium® are registered trademarks of Cloud Imperium Rights LLC. All rights reserved.

Größtenteils mit KI entwickelt ([Claude Code](https://claude.com/claude-code)). Lizenz: BSD-3-Clause.
