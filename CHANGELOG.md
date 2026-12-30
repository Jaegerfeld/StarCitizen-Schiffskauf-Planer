# Changelog

Alle nennenswerten Änderungen an diesem Projekt. Format nach [Keep a Changelog](https://keepachangelog.com/de/1.0.0/), Versionierung nach [SemVer](https://semver.org/lang/de/).

## [1.37.0] – 2026-12-30

### Hinzugefügt
- **Komponenten auch ohne Wiki-API.** Antwortet das Star Citizen Wiki nicht, nimmt der Bau dieselben Spieldaten aus dem Archiv, aus dem sich das Wiki selbst füllt ([scunpacked-data](https://github.com/StarCitizenWiki/scunpacked-data) auf GitHub). Das wirkt auch im täglichen Bau auf GitHub, wo es keinen Zwischenspeicher gibt. Im Probelauf mit gesperrtem Wiki stimmten 1.254 von 1.256 Katalogeinträgen und alle 48 Schiffe mit dem Bau aus dem Wiki überein; zwei Kanonen weichen um 1 DPS ab. Es fehlen dann die deutschen Schiffsbeschreibungen (die Seite zeigt die englische aus dem Spiel). Die Zeile „Stand“ nennt das Datum des Archivs.
- **Kaufpreise der Komponenten direkt von UEX.** Bisher kamen sie über das Wiki, jetzt fragt der Bau UEX selbst; nur wenn UEX nicht antwortet, nimmt er die Preise des Wikis. Gleiche Preise wie bisher, aber neuere Meldedaten, Orte in der Schreibweise von UEX (zum Beispiel „Area 18“ statt „Area18“) und nur Läden, die UEX aktuell führt.

## [1.36.3] – 2026-12-30

### Behoben
- **Schrotwaffen zeigen Alpha und DPS je Schuss.** Bisher stand dort der Schaden einer einzelnen Kugel, bei 8 Kugeln also ein Achtel, zum Beispiel 154 statt 1.235 Alpha bei der Dominance-1 Scattergun. Betroffen sind die 13 Schrotwaffen mit mehreren Kugeln je Schuss; die DPS entsprechen jetzt dem Wert des Feuermodus im Spiel. Andere Waffen ändern sich nicht.

## [1.36.2] – 2026-12-30

### Behoben
- **Lokaler Bau übersteht einen Ausfall der Wiki-API.** Jeder Bau hebt die Antworten des Wikis im Zwischenspeicher `kp_cache` auf. Ist das Wiki nicht erreichbar, nimmt der Bau den zuletzt aufgehobenen Stand, egal wie alt, und warnt im Bau-Log. Die Zeile „Stand“ im Reiter zeigt dann das Datum dieses Stands. Nach dem ersten Fehlschlag fragt der Bau das Wiki nicht weiter an.

## [1.36.1] – 2026-12-30

### Behoben
- **Reiter „Komponenten“ verschwindet nicht mehr, wenn das Star Citizen Wiki ausfällt.** Am 30.12. war die Wiki-API nicht erreichbar, der tägliche Bau ließ den Reiter weg. Jetzt veröffentlicht jeder Bau die Komponentendaten zusätzlich als `komponenten.json`; fällt das Wiki aus, nimmt der nächste Bau diesen Stand (die Zeile „Stand“ im Reiter zeigt sein Datum). Erst wenn es auch den nicht gibt, entfällt der Reiter wie bisher.

## [1.36.0] – 2026-12-19

### Hinzugefügt
- **Komponenten: Origin M60 vorbereitet.** Draufsicht nach eigenem Top-Screenshot, Einbauorte aus der Geometrie der Spieldaten von 5.0, Schiffsbild aus eigener Seitenansicht. Das Star Citizen Wiki führt die M60 noch ohne Steckplätze; sie erscheint im Reiter, sobald das Wiki sie nachträgt (der Planer wird täglich neu gebaut).

### Geändert
- **Komponenten:** Ein Schiff, für das das Wiki noch keine Steckplätze liefert, bleibt beim Bau außen vor, statt den ganzen Reiter zu verhindern.

## [1.35.1] – 2026-12-19

### Geändert
- **Star Citizen 5.0:** Die Laderaum-Berichtigung gilt jetzt für 5.0.0. Starlifter A2 (216 SCU) und MULE (1 SCU) haben in den Spieldaten von 5.0 dieselben Frachtgitter wie vorher, UEX meldet weiter 234 und 2.
- **Komponenten, „Rechnen mit Qualität“:** Grundwerte aus 5.0. Geändert haben sich die Schildstärke von 62 Schilden und die Zielhilfe-Reichweite von 11 Radaren. Solange die Komponentenliste aus dem Wiki noch 4.10.3 meldet, zeigt der Reiter einen Hinweis.

## [1.35.0] – 2026-12-18

### Hinzugefügt
- **Komponenten: Drake Corsair und Aegis Avenger Titan, dazu Avenger Stalker, Warlock und Titan Renegade**, damit 47 Schiffe. Draufsicht nach eigenen Top-Screenshots, Einbauorte aus der Geometrie der Spieldaten (Patch 4.10.3), Schiffsbild aus eigener Seitenansicht. Die Avenger-Varianten haben denselben Rumpf und dieselben Plätze wie die Titan.
- **Corsair:** Im Hangar stehen die Flügel hochgeklappt und wirken von oben breiter. Die Flügelwaffen und Raketenhalter sitzen deshalb an der Stelle entlang des gezeichneten Flügels, die sie in den Daten haben.

## [1.34.0] – 2026-12-16

### Hinzugefügt
- **Komponenten: Deine gecrafteten Teile.** Stücke, die du im Inventar des Handels-Planers mit ihren Werten eingetragen hast, stehen in der Auswahl ganz oben, mit Lagerort und Werten. Ein Klick weist das Stück diesem Platz zu.
- **Jedes Stück nur einmal:** Steckt es schon in einem anderen Schiff oder Platz, nennt der Planer Schiff und Platz und fragt, ob es umziehen soll. Das Inventar zeigt, wo es eingesetzt ist.
- **Qualität je Materialplatz:** Karte, Summen, Teile-Link und Materialliste rechnen auch mit verschiedenen Qualitäten in einem Teil (zum Beispiel Q 664/616/616).

## [1.33.1] – 2026-12-16

### Behoben
- **Komponenten: Qualität rechnet jetzt wie das Spiel.** Heben zwei Materialplätze denselben Wert, zählt das Spiel ihre Änderungen zusammen. Der Planer hatte sie multipliziert und lag bei hoher Qualität etwas zu hoch, zum Beispiel beim Bracer mit Q 1000 bei 41,1 statt 40,8 Kühlung. Nachgeprüft am Fabricator mit dem Schild WEB.

## [1.33.0] – 2026-12-16

### Hinzugefügt
- **Komponenten: Rechnen mit Qualität.** Gecraftete Teile können besser sein als gekaufte. In der Auswahl stellst du die Qualität ein: normal (500), 700, 800, 900, 1000 oder einen eigenen Wert. Die Liste rechnet alle craftbaren Teile um, und ein Klick baut das Teil mit dieser Qualität ein. Karte, Summen und Link rechnen mit.
- **Qualitätsstufen je Teil** zum Aufklappen: Werte von Qualität 1 bis 1000, bei Kraftwerken die Schwellen, ab denen sich die Energie ändert, dazu das Material je Platz und was es bewirkt.
- **„Selbst craften“** unter der Einkaufsliste nennt die geplanten Teile mit Qualität und Material. Sie haben keinen Kaufpreis und zählen nicht in die Summe.
- Grundlage sind die Spieldaten von Patch 4.10.3. Gerechnet wird mit derselben Qualität auf jedem Materialplatz. Heben zwei Plätze denselben Wert, werden sie multipliziert; das ist im Spiel noch nicht nachgeprüft.

### Geändert
- **Handy:** Kopf und Liste der Auswahl scrollen jetzt zusammen, das × bleibt sichtbar.

## [1.32.1] – 2026-12-15

### Geändert
- **Startsprache nach Browser.** Beim ersten Besuch erscheint die Seite jetzt in der Sprache deines Browsers: Deutsch bei einem deutschen Browser, sonst Englisch. Eine Wahl über **DE | EN** gilt weiter und bleibt gespeichert.

## [1.32.0] – 2026-12-15

### Hinzugefügt
- **„Was ist neu?“ auf Englisch.** In der englischen Ansicht steht das Changelog jetzt auf Englisch, alle Versionen bis zurück zu 1.0.0. Der Link unten führt dort auf die englische Datei auf GitHub.

## [1.31.1] – 2026-12-15

### Behoben
- **Komponenten: Energie des Reclaimers.** Beim Aegis Reclaimer und seinem Teach's Special stand „erzeugt 0“, weil das fest verbaute Kraftwerk fehlte. Jetzt zählen seine 28 Segmente mit, und der Planer nennt es unter der Energiebilanz.

## [1.31.0] – 2026-12-15

### Behoben
- **Komponenten: keine Raketenhalter fremder Schiffe mehr.** Die Auswahl zeigte auch Halter, die laut Spieldaten fest zu einem anderen Schiff gehören, zum Beispiel einen zweiten MSD-322 vom Cyclone MT oder den MSD-442 der Syulen. Jetzt stehen dort nur noch Halter, die in das gewählte Schiff passen. Beim Guardian MX ist das allein der eigene Halter.
- Hattest du einen solchen fremden Halter eingebaut, setzt der Planer diesen Platz auf den Halter ab Werk zurück, samt der Raketen darin.

## [1.30.0] – 2026-12-15

### Behoben
- **Komponenten: Plätze, die mehrere Größen aufnehmen.** Der Planer bot nur Teile der größten Größe an. Jetzt zeigt er alle Größen, die laut Spieldaten passen, und die Karte nennt die Spanne (z. B. `S2–3`):
  - **Nasenturm der Hornet Mk II** (F7C, Ghost, Tracker, Super Hornet): Waffen S2 und S3.
  - **Freelancer und Freelancer MIS, äußere Raketenplätze an den Flügeln:** Raketenhalter S3 und S4. Beim Freelancer fehlte dadurch sogar der Halter ab Werk in der Auswahl.
- **Komponenten: Raketen im Kugelturm der F7C-M.** Baust du den Anvil F7C-M Mk II Ball Turret in eine Hornet Mk II ein, erscheint jetzt auch die Karte für seine acht Raketen S1. Bei der Super Hornet stand der Raketenhalter im Turm als „leer“; jetzt zeigt der Planer Halter und Raketen, und der Raketenschaden zählt mit.

## [1.29.0] – 2026-12-15

### Hinzugefügt
- **Komponenten im Spieler-Cockpit: eigene Bilder.** Ein Klick auf das Schiffsbild oder auf das kleine Bild in „⚙ Schiffe …“ ordnet ein eigenes Bild zu (ab Cockpit 0.37.0). Auf der eigenständigen Seite ändert sich nichts.

## [1.28.0] – 2026-12-15

### Hinzugefügt
- **Komponenten: vier weitere Teach's Specials**, damit 42 Schiffe. Rumpf und Einbauorte wie das Grundschiff; ab Werk laut Spieldaten (Patch 4.10.3) anders:
  - **Aegis Reclaimer:** Cinch Scraper Module statt ReadyGrip Tractor Module.
  - **Consolidated Outland Nomad:** Kraftwerk Fortitude statt IonBurst, Schilde Bulwark statt WEB.
  - **Drake Vulture:** zweites Modul je Bergungskopf ist ein Trawler Scraper Module.
  - **MISC Starfarer:** Treibstofftanks GSX-HP statt CR-60. Tanks zeigt der Planer nicht, die Karten sind deshalb dieselben wie beim Grundschiff.
- **Flotte:** Golem und Fortune Teach's Special sind in der gemeinsamen Flotte bekannt, haben hier aber wie ihre Grundschiffe noch keine Draufsicht.

## [1.27.0] – 2026-12-15

### Hinzugefügt
- **Komponenten: Raketen und Turmwaffen mischen.** Eine Wahl gilt weiter für alle gleichen Plätze einer Halterung oder eines Turms. **Plätze einzeln wählen** in der Auswahl gibt jedem Platz eine eigene Karte, **Dieses Teil für alle Plätze** setzt sie wieder gleich.

### Behoben
- **Komponenten: Bergbaumodule einzeln wählbar.** Bei Bergbaulasern mit zwei oder drei Modulplätzen (z. B. Arbor MH2, Helix II) galt eine Wahl für alle Plätze. Jetzt hat jeder Platz eine eigene Karte. Gespeicherte Bestückungen bleiben erhalten: Das bisher gewählte Modul steht auf allen Plätzen.
- **Komponenten:** Der überzählige Punkt am Ende der Werte auf Modulkarten ist weg.

## [1.26.0] – 2026-12-15

### Hinzugefügt
- **Komponenten: Argo MOLE Teach's Special**, damit 38 Schiffe. Rumpf und Einbauorte wie die MOLE; ab Werk laut Spieldaten (Patch 4.10.3) andere Mining-Laser: vorn Helix II, links und rechts Klein-S2 statt Arbor MH2. Sie lässt sich zur Flotte hinzufügen, auch wenn UEX sie nicht als eigenes Schiff führt.

## [1.25.0] – 2026-12-15

### Hinzugefügt
- **Komponenten: Teile aus deinem Inventar.** Der Planer liest das Inventar des Fracht-Logbuchs (nur im selben Browser). In der Auswahl stehen eigene Teile oben in einer eigenen Gruppe, mit Anzahl und Lagerort; die Karten nennen, wie viele passende Teile im Inventar liegen und ob das gewählte Teil im Besitz ist.
- **Einkaufsliste zieht den Bestand ab**, stückgenau: Liegt ein Schild im Lager und sind zwei geplant, bleibt einer auf der Liste. Vorhandenes steht darunter mit Lagerort. **Ist eingebaut** merkt ein Teil als vorhanden, auch wenn es danach nicht mehr im Lager liegt; **Doch kaufen** setzt es wieder auf die Liste. Ist dasselbe Teil auch für ein anderes Schiff der Flotte geplant, steht das dabei. Die Merker im Cockpit folgen der gekürzten Liste.
- **Komponenten: Lackierung** als eigener Steckplatz unter der Draufsicht. Zur Wahl stehen alle Lackierungen, die laut Spieldaten (Patch 4.10.3) auf das Schiff passen, bei 36 von 37 Schiffen (für die Vanduul Scythe gibt es keine). Die meisten haben keinen bekannten Preis im Spiel.

## [1.24.0] – 2026-12-10

### Hinzugefügt
- **Komponenten: Flight Blades.** Unter der Draufsicht steht eine eigene Leiste **Blades**: Steckmodule ohne festen Platz am Rumpf, deshalb ohne Linie. Alle 37 Schiffe zeigen ihr Werks-Blade. Bei sieben Schiffen (Kruger L-21 Wolf und L-22 Alpha Wolf, alle drei Pisces, Arrow, Asgard) gibt es laut Spieldaten (Patch 4.10.3) heute zwei andere Blades zur Wahl: PHB (wendiger, langsamer) und TSB (schneller, weniger wendig), mit Preis und Händler. Bei 11 Schiffen ist das Blade laut Spieldaten fest verbaut; die übrigen 19 haben noch keine Alternative. Welches Blade passt, liest der Planer aus der Kennung im Spiel, nicht aus einer Liste je Schiff; neue Blades und weitere Blade-Arten (etwa für KI, Türme oder Scanner) brauchen nur einen Eintrag in der Typliste.
- **Komponenten: technische Daten je Schiff** oben als Text: Maße, Masse, Fracht (SCU), Türen und Luken, Tempo (SCM, SCM mit Nachbrenner, NAV), Beschleunigung (0→SCM, 0→NAV, Schub in g), Drehraten (Nicken, Gieren, Rollen, mit und ohne Nachbrenner). Tempo und Drehraten folgen dem eingebauten Blade; Pfeile zeigen den Unterschied zum Werks-Blade. NAV mit Nachbrenner führen die Spieldaten nicht.
- **Komponenten: Beschreibung des Schiffs** als Hovertext über dem Schiffsnamen und zum Aufklappen über den Knopf **i** daneben (auch am Handy). Wo die Spieldaten keine deutsche Beschreibung haben, steht die englische.

## [1.23.0] – 2026-12-09

### Hinzugefügt
- **Komponenten: Anvil Asgard**, damit 37 Schiffe. Draufsicht nach eigenem Top-Screenshot, Einbauorte aus der Geometrie der Spieldaten (Patch 4.10.3): Pilotenturm an der Nase, unterer Turm, vier Waffen oben, Raketen-Turm auf dem Rücken, zwei Türgeschütze. Die Waffen in Piloten- und unterem Turm sind um die Turmmitte geschätzt; Komponenten, die in den Daten auf denselben Punkt fallen, sind leicht auseinandergerückt. Ein Schiffsbild fehlt noch (kein Seiten-Screenshot).

## [1.22.0] – 2026-12-09

### Hinzugefügt
- **Komponenten: MISC Starfarer und Starfarer Gemini**, damit 36 Schiffe. Draufsicht nach eigenem Top-Screenshot, alle Einbauorte aus der Geometrie der Spieldaten (Patch 4.10.3): Seitenkanonen unter der Nase, Frontturm über der Brücke, zwei Hecktürme auf dem hinteren Querträger, je Turm zwei Waffen. Die Gemini hat denselben Rumpf und zusätzlich einen fest verbauten Raketenwerfer (S6) am Tankstutzen unter der Nase; ihr Frontturm trägt S5 statt S4. Ein Schiffsbild fehlt noch (kein Seiten-Screenshot).

## [1.21.0] – 2026-12-09

### Hinzugefügt
- **Komponenten: Anvil F7C-M Super Hornet Mk II und Vanduul Scythe**, damit 34 Schiffe. Die ersten Schiffe, die nur nach einem eigenen Top-Screenshot entstehen: Die Draufsicht ist danach gezeichnet, alle Einbauorte kommen aus der Geometrie der Spieldaten (Patch 4.10.3), maßstäblich zur gezeichneten Länge. Ein Schiffsbild fehlt beiden noch (kein Seiten-Screenshot).
- Super Hornet: Nasenturm, zwei Flügelwaffen, Kugelturm oben mit zwei Waffen und Raketenträger, zwei feste Raketenträger im Schacht darunter. Im Screenshot sind die Flügel nach hinten geklappt (geparkt); die Flügelwaffen sitzen deshalb auf zwei Dritteln des gezeichneten Flügels, wie in den Daten auf zwei Dritteln der Spannweite.
- Scythe: asymmetrisch gezeichnet (großer Flügel rechts, schmaler Ausleger links). Waffen und Raketenträger sind fest verbaut; tauschbar sind Komponenten und Raketen.

## [1.20.0] – 2026-12-09

### Hinzugefügt
- **Komponenten: neun Varianten schon erfasster Schiffe**, damit 32 Schiffe. Sie nutzen Draufsicht und Bild ihres Grundschiffs; dass Rumpf und Befestigungspunkte gleich sind, ist an der Geometrie der Spieldaten (Patch 4.10.3) geprüft.
  - Gleiche Steckplätze wie das Grundschiff: Anvil F7C-R Hornet Tracker Mk II, F7C-S Hornet Ghost Mk II, F8C Lightning Executive Edition.
  - Weniger Steckplätze: Anvil C8 Pisces (ohne die Flügelwaffen der C8X), Aegis Vanguard Hoplite (ohne die hinteren Racks).
  - Eigene Steckplätze, Lage aus den Spieldaten: MISC Freelancer MIS (zwei Raketenwerfer oben auf dem Rumpf), MISC Freelancer DUR (statt der inneren Racks je eines hinter dem äußeren), Aegis Vanguard Harbinger (Bombenschacht rechts unter dem Rumpf, eine Turmwaffe weniger), Aegis Vanguard Sentinel (zweites Kraftwerk).
- Noch nicht dabei, weil ihr Rumpf von oben anders aussieht: F7A und F7C-M Mk II, Freelancer MAX (breiter, die Racks sitzen 4,4 m weiter außen), Cutlass Black, Blue und Steel. Sie folgen mit eigenen Top-Screenshots.

## [1.19.1] – 2026-12-09

### Geändert
- **Freelancer: Einbauorte der Waffen aus den Spieldaten.** Seitenkanonen, Heckturm und die vier Flügelracks sitzen jetzt dort, wo die Geometrie des Schiffs (Patch 4.10.3) ihre Befestigungspunkte nennt, statt an den von Hand markierten Stellen. Den Maßstab gibt die Länge der Draufsicht. Die Seitenkanonen rücken damit an den Rumpf, die inneren Racks näher an die Flügelspitze. Komponenten bleiben gleichmäßig verteilt.

## [1.19.0] – 2026-12-09

### Hinzugefügt
- **Komponenten: vier neue Schiffe**: Consolidated Outland Nomad, Crusader Mercury Star Runner, MISC Freelancer und MISC Prospector. Jedes hat eine eigene Draufsicht und ein eigenes Bild nach eigenen Screenshots; die Einbauorte der Waffen, Racks und des Bergbaulasers hat der Autor markiert. Damit hat der Reiter 23 Schiffe.
- Nomad: die Raketenracks unter den Flügeln sind fest verbaut, getauscht werden nur die Raketen. Den Traktorstrahl im Fernturm führen die Spieldaten als nicht tauschbar; er bekommt keine Karte.
- Mercury Star Runner: die Draufsicht ist asymmetrisch gezeichnet (Cockpitblock links der Mitte). Die beiden Nasenwaffen sitzen in einem festen Doppelhalter und teilen sich einen Punkt. Bei den Racks sitzen 5 und 7 innen, 6 und 8 außen; die Spieldaten nennen keine Lage.
- Freelancer: Standardversion (DUR, MAX und MIS haben andere Steckplätze). Die Seitenkanonen sind feste Doppelhalter, getauscht werden die beiden Waffen.
- Prospector: der Bergbaulaser am Arm mit seinem Modulplatz.

## [1.18.0] – 2026-12-08

### Hinzugefügt
- **Komponenten: Auswahl sortieren.** In der Auswahl eines Steckplatzes steht unter „Nur ingame kaufbare zeigen“ die Zeile „Sortieren nach“. Wählbar sind alle Werte, die die passenden Teile haben (z. B. Kühlung, Strombedarf, IR-Signatur; der Hauptwert ist markiert und Vorgabe), dazu Güte (A–D), Klasse, Preis und Name. Der Knopf daneben kehrt die Reihenfolge um und sagt, wie sie gerade ist („beste zuerst“, „A zuerst“, „günstigste zuerst“ …). Bei Werten, bei denen weniger besser ist (Strombedarf, Signaturen, Anlauf …), steht der kleinste oben. Teile ohne den Wert stehen immer unten. Nach Güte und Klasse sortiert, bekommt jede Gruppe eine Überschrift; innerhalb zählt der Hauptwert. Der sortierte Wert ist in jeder Zeile fett. Die Wahl gilt je Komponententyp und bleibt gespeichert.

## [1.17.0] – 2026-12-06

### Hinzugefügt
- **Laderaum aus den Spieldaten berichtigt.** Wo die Spieldaten (Frachtgitter der Standardausstattung in `Game2.dcb`) und FleetYards.net denselben Laderaum nennen und UEX abweicht, zeigt die Liste den Spielwert und darunter klein den UEX-Wert. Das betrifft zurzeit zwei Schiffe: Crusader A2 Hercules Starlifter (216 statt 234 SCU) und Drake MULE (1 statt 2 SCU). Filter und Sortierung rechnen mit dem Spielwert.
- Die Berichtigungen stehen in `laderaum_spiel.json`. Sie gelten nur für den Patch, für den sie geprüft sind (4.10.3); bei einem anderen Spielstand setzt der Bau sie aus und warnt.

## [1.16.2] – 2026-12-06

### Geändert
- Fan-Hinweis jetzt im Wortlaut, den CIG für Fan-Werke vorgibt (Fankit Agreement, Ziff. 2.7: „This site is not endorsed by or affiliated with …“), statt des eigenen Satzes; nennt die Rechteinhaber Cloud Imperium Rights LLC und Ltd.

## [1.16.1] – 2026-12-06

### Geändert
- Quellenangaben nachgezogen: neue Datei `QUELLEN.md` (Daten, Bedingungen, Schriften), aus README und Seitenfuß verlinkt.
- Fan-Hinweis im Wortlaut der RSI-Nutzungsbedingungen („Inoffizielle Fan-Seite … Spielinhalte © CIG“).
- Fuß nennt neben UEX auch die Star Citizen Wiki API (Komponenten).

## [1.16.0] – 2026-11-27

### Hinzugefügt
- **Einkaufsliste: „Habe ich schon“.** Jedes getauschte Teil landet weiter automatisch auf der Einkaufsliste. Neu ist der Knopf **Habe ich schon** in jeder Zeile: Er nimmt das Teil von der Liste, etwa weil es schon im Schiff steckt oder bei dir im Lager liegt. Das Teil bleibt eingebaut; nur Summe, Zahl der Orte und die Merker im Cockpit rechnen ohne es.
  - Herausgenommene Teile stehen unter der Liste bei **Schon vorhanden**. **Doch kaufen** setzt ein Teil zurück auf die Liste.
  - Die Markierung gilt für genau dieses Teil in diesem Steckplatz dieses Schiffs. Belegst du den Steckplatz neu, steht das neue Teil wieder auf der Liste.
  - Bei Gruppen wie „2 × Waffe“ gilt die Markierung für die ganze Gruppe.

## [1.15.0] – 2026-11-27

### Hinzugefügt
- **Einkaufsliste: „Günstigster Preis“ oder „Wenige Orte“.** Über der Einkaufsliste steht ein Umschalter. „Günstigster Preis“ nennt wie bisher für jedes Teil den billigsten Händler. „Wenige Orte“ legt die Teile auf möglichst wenige Standorte (Station, Stadt, Außenposten), der Preis ist zweitrangig; die Liste ist dann nach Ort gruppiert, mit Zwischensumme je Ort. Beide Ansichten nennen die Zahl der Orte und sagen, was die andere Wahl an Orten und aUEC ausmachen würde. Die Wahl bleibt gespeichert, und die Merker im Cockpit folgen ihr.
- Jedes Händlerangebot trägt jetzt den Standort des Händlers; mehrere Läden an einem Standort zählen als ein Ort.

### Behoben
- **Hornet Mk II: Der Nasenturm ließ sich nicht zuweisen.** Der Steckplatz kennt genau ein passendes Teil, den „Anvil Hornet Mk II S3 Nose Turret“, und den führt kein Händler. Mit dem Haken „Nur ingame kaufbare zeigen“ (Standard) blieb die Auswahl deshalb leer. Gibt es für einen Steckplatz kein kaufbares Teil, zeigt die Auswahl jetzt alle passenden Teile und sagt das dazu. Nach der Wahl des Turms erscheint darunter die Karte für seine zwei S3-Waffen.

### Hinweis
- „Wenige Orte“ sucht die Standorte schrittweise aus (immer der Ort, der die meisten noch offenen Teile abdeckt). Das ist meist, aber nicht in jedem Fall die kleinstmögliche Zahl an Orten.

## [1.14.1] – 2026-11-26

### Geändert
- **Die Adresse dieses Tools leitet ins SC Cockpit weiter.** Der Schiffskauf-Planer ist ins [SC Cockpit](https://jaegerfeld.github.io/sc-cockpit/) eingezogen: Flotte (Meine Schiffe, Schiffskauf). Wer https://jaegerfeld.github.io/StarCitizen-Schiffskauf-Planer/ öffnet, landet dort im passenden Bereich; online sind deine Daten dieselben, weil Cockpit und Tool denselben Browser-Speicher nutzen. Bestückungs-Links (`#kp=…`) öffnen die Bestückung im Cockpit.
- Diese Seite selbst bleibt erreichbar: https://jaegerfeld.github.io/StarCitizen-Schiffskauf-Planer/app.html. Am Tool hat sich nichts geändert.

## [1.14.0] – 2026-11-26

### Hinzugefügt
- **Komponenten: Anschluss ans Cockpit.** Der Komponenten-Planer läuft jetzt auch im Bereich „Flotte“ des [SC Cockpits](https://jaegerfeld.github.io/sc-cockpit/). Dort gibt es unter der Einkaufsliste **„Einkaufsliste als Merker übernehmen“**: Je getauschtem Teil entsteht ein Merker mit Anzahl, günstigstem Händler und Preis. Danach folgen die offenen Merker der Einkaufsliste von selbst; abgehakte bleiben. Im Schiffskauf-Planer selbst ändert sich nichts, hier gibt es keine Merker.

### Behoben
- Changelog: Die Einträge 1.10.0 bis 1.13.0 trugen fortlaufende Daten bis zum 30.11.; alle vier sind am 26.11.2026 erschienen.

## [1.13.0] – 2026-11-26

### Hinzugefügt
- **Komponenten: sechs neue Schiffe**, je mit eigener Draufsicht und eigenem Bild nach eigenen Screenshots, Einbauorte vom Autor markiert. Damit hat der Reiter 19 Schiffe.
  - **Aegis Vanguard Warden:** Hauptkanone S5 und vier S2 als dichter Viererblock an der Nase, bemannter Turm (2 × S3), vier fest verbaute Racks unter den Flügeln.
  - **Anvil C8X Pisces Expedition:** zwei Kanonen an der Nase, zwei Flügelwaffen, zwei Racks unten.
  - **Anvil C8R Pisces Rescue:** zwei Kanonen an der Nase, zwei Racks an den Seiten.
  - **Anvil Arrow:** zwei Flügelwaffen S3, Kinnturm mit zwei S1, vier Racks unter den Flügeln.
  - **Drake Cutlass Red:** vier Waffen S3 unter Nase und Flügeln (laut Spieldaten keine Racks; der Turm ist ein Scanner).
  - **Aegis Reclaimer:** bemannter Turm (2 × S5), sechs Ferntürme (je 2 × S3), zwei Bergungsköpfe mit Modulen, sieben fest verbaute Punktverteidigungen.

### Behoben
- Ein Steckplatz, der laut Spieldaten mehrere Teilearten aufnimmt, bekommt jetzt die Art des eingebauten Teils. Die Raketenracks der Pisces erschienen sonst als Waffe mit falscher Auswahl. Die bisherigen 13 Schiffe sind davon nicht betroffen (geprüft).

## [1.12.0] – 2026-11-26

### Hinzugefügt
- **Komponenten: Bild des Schiffs.** Oben links neben den Summen steht eine Seitenansicht des gezeigten Schiffs, zugeschnitten aus eigenen Screenshots (je etwa 20–25 KB, in die Seite eingebettet, also auch offline da). L-22 Alpha Wolf und Guardian QI zeigen das Bild ihres Schwestermodells mit gleichem Rumpf; die Bildunterschrift sagt das. Schmale Bildschirme stapeln Bild und Summen.

## [1.11.0] – 2026-11-26

### Hinzugefügt
- **Komponenten: Scraper-Module in den Bergungsköpfen** (MOTH, Vulture). Jeder Baler-Kopf hat zwei Modulplätze; jeder Platz ist eine eigene Unterkarte, denn meist stecken zwei verschiedene Module darin (z. B. Cinch und Abrade, an der Vulture links Cinch und ReadyGrip). Zur Wahl stehen die Scraper Abrade, Cinch, Comer, Hart, Trawler und das Traktormodul ReadyGrip, mit Preis und Händler.
  - Kennwerte in Prozent des Kopfs ohne Modul: Tempo (Abtragsgeschwindigkeit), Radius und Ausbeute.
  - Die Spieldaten führen die Modulplätze als nicht tauschbar; im Spiel lassen sie sich wechseln, deshalb bietet der Planer sie an.

## [1.10.0] – 2026-11-26

### Hinzugefügt
- **Komponenten: Schiffsliste mit Suche, Filter und Sortierung.** Der Dialog heißt jetzt **Schiffe …**; unter **Alle Schiffe** filterst du nach Hersteller und Einsatz (Kampf, Industrie, Erkundung …) und sortierst nach Hersteller, Name, Größe oder Einsatz. Jede Zeile nennt Rolle und Größe aus den Spieldaten.
- **Komponenten: Schiff ansehen ohne Flotte.** **Ansehen** öffnet ein Schiff zur Probe (oben gestrichelt mit „Vorschau“). Du kannst es bestücken und jederzeit mit **+ zu meinen Schiffen** samt Bestückung übernehmen oder mit **Vorschau schließen** verwerfen. Die Vorschau übersteht ein Neuladen; ein geteilter Link öffnet ebenfalls als Vorschau.

### Geändert
- **Schiffsnamen nach Schema „Hersteller Schiffsname“** (wie UEX), z. B. „Anvil F7C Hornet Mk II“ statt „Hornet Mk II“, in Knöpfen, Liste und Flotte.
- Der Link einer Bestückung steht nicht mehr dauerhaft in der Adresszeile; er entsteht beim Kopieren. Vorher öffnete ein Neuladen das gezeigte Schiff erneut als Link-Schiff.

## [1.9.0] – 2026-11-26

### Hinzugefügt
- **Komponenten: RSI Perseus.** Eigene Draufsicht nach eigenem Screenshot, Einbauorte vom Autor in Drauf-, Seiten- und Frontansicht markiert. Damit hat der Reiter 13 Schiffe.
  - Bemannte Türme oben und unten: je zwei RSI Medusa S8 (fest) und zwei Mantis S3 (tauschbar).
  - Ferngesteuerte Türme oben und unten: je zwei Waffen S3.
  - Sechs Punktverteidigungen M2C „Swarm“ S1 (fest), zwei Torpedo-Racks S5 (fest, Torpedos tauschbar).
  - Die Torpedo-Kamera trägt keine Waffe und hat keine Karte.
- **Fest verbaute Waffen** erscheinen als Karte mit „fest“, wenn ein Schiff sie als Hauptbewaffnung trägt (zurzeit nur die Perseus). Sie zählen in Schaden/s und Alpha mit; die Auswahl zeigt nur das verbaute Teil.

### Geändert
- Gleich gebaute Türme eines Schiffs (Perseus oben/unten) bekommen getrennte Steckplätze. Gespeicherte Bestückungen der anderen Schiffe bleiben gültig.

## [1.8.0] – 2026-11-25

### Hinzugefügt
- **Komponenten: F8C Lightning, MOTH, L-21 Wolf, L-22 Alpha Wolf, Guardian und Guardian QI.** Eigene Draufsichten nach eigenen Screenshots, Einbauorte vom Autor markiert. L-22 und Guardian QI nutzen die Zeichnung ihres Grundmodells (gleiche Steckplätze laut Spieldaten). Damit hat der Reiter 12 Schiffe.
  - F8C: sechs Kanonen an Nase und Flügeln (Unterseite), Kugelturm mit zwei Waffen, zwei Raketenracks.
  - MOTH: zwei Kanonen, drei Bergungsköpfe, Raketenturm oben.
  - Wolf: zwei Kanonen unter dem Rumpf, zwei Raketenracks.
  - Guardian: zwei Kanonen S5, vier Raketenracks (zwei oben, zwei unten).
- **Fest verbaute Raketenracks** (F8C, Wolf, Raketenturm der MOTH): Das Rack selbst ist laut Spieldaten nicht tauschbar, die Raketen darin schon. Solche Racks erscheinen jetzt als Karte mit „fest“; die Auswahl zeigt nur das verbaute Rack, die Raketen wählst du in der Karte darunter.

## [1.7.0] – 2026-11-25

### Hinzugefügt
- **Komponenten: Bergbau- und Bergungswerkzeuge.** Bergbaulaser (MOLE), Bergungsköpfe (Vulture) und Traktorstrahlen (Hull B) lassen sich tauschen wie Waffen, mit Preis, Händler und Unterschied zum Standardteil.
  - Bergbaulaser: Laserleistung und Reichweite auf der Karte; in der Auswahl dazu die Wirkung auf Widerstand, Instabilität und optimales Fenster (in %, Vorzeichen wie in den Spieldaten). Die Modulplätze (je nach Laser 1–3) stehen als Unterkarte darunter; eine Wahl gilt für alle Plätze des Lasers.
  - Bergbaumodule: Änderung der Laserleistung, Widerstand, bei aktiven Modulen Ladungen und Dauer.
  - Traktorstrahlen: Zugkraft, Reichweite und Abstand voller Kraft. Bergungsköpfe: Reichweite; ihre Schabermodule sind laut Spieldaten nicht tauschbar und werden nicht angeboten.
  - Strombedarf der Werkzeuge zählt in die Energiebilanz.
- Hull B: Einbauorte der beiden Traktorstrahlen nach der Markierung des Autors.

## [1.6.0] – 2026-11-25

### Hinzugefügt
- **Komponenten: Drake Vulture und Argo MOLE.** Eigene Draufsichten nach eigenen Screenshots, Einbauorte vom Autor markiert: Vulture mit zwei Kanonen S1 am Cockpit, MOLE mit zwei Kanonen S2 vorn oben. Die Bergungsköpfe der Vulture und die drei Bergbaulaser der MOLE sind markiert, kommen aber erst mit dem Ausbau für Bergbau und Bergung in den Reiter; bis dahin zeigen beide Schiffe Kanonen, Schilde, Kühler, Kraftwerk, Quantum-Antrieb und Radar.
- **Komponenten: Drake Clipper.** Eigene Draufsicht nach eigenem Screenshot – als ganzer Umriss, weil das Schiff asymmetrisch ist: links 3, rechts 5 Racks (Spieldaten und Spiel stimmen überein). Alle 12 Waffenplätze vom Autor markiert, alle an der Unterseite: zwei Kanonen S3 an der Nase, zwei an den Flügeln, acht Racks S3 (Raketen oder Bomben). Welches Rack innen sitzt, sagen die Daten nicht; gezählt wird je Seite von innen nach außen.

### Geändert
- Breite Schiffe (Draufsicht breiter als hoch, z. B. Clipper) bekommen im Komponenten-Reiter eine breitere Mittelspalte (bis 640 statt 430 px), damit die Draufsicht lesbar bleibt.

## [1.5.0] – 2026-11-25

### Hinzugefügt
- **Komponenten: MISC Hull B.** Eigene Draufsicht nach eigenem Screenshot; Einbauorte der Waffen vom Autor markiert: zwei Kanonen S3 am Kinn (Unterseite), ferngesteuerter Turm mit zwei S3-Waffen oben, Raketenrack S6 (8 × Thunderbolt III) unter der Nase; Schilde, Kühler, Kraftwerk, Quantum-Antrieb und Radar im Rumpf. Die beiden Traktorstrahlen gehören noch nicht zum Reiter.

### Behoben
- Gemeinsame Flotte: Schiffe, die das Wiki mit Hersteller nennt („MISC Hull B“), bekommen jetzt ihre UEX-ID über den vollen UEX-Namen – vorher fehlte die Zuordnung, und die Hull B wäre nicht ins Fracht-Logbuch gekommen.

## [1.4.0] – 2026-11-24

### Hinzugefügt
- **Komponenten: „Meine Schiffe …“.** Ein Dialog stellt deine Flotte zusammen: Modelle (nach Hersteller gruppiert, mit Suche) per **+ Hinzufügen**, auch mehrfach – zum Beispiel zwei F7C Hornet Mk II. Jedes Schiff hat seine eigene Bestückung und einen Namen, den du ändern kannst; gleiche Modelle ohne Namen werden durchnummeriert („Hornet Mk II #2“). Nur die Schiffe deiner Flotte stehen oben als Knöpfe zum Umschalten. So bleibt die Leiste übersichtlich, wenn nach und nach alle Schiffe dazukommen. Ohne Auswahl zeigt der Reiter einen Hinweis mit dem Knopf **Schiffe wählen**.
- **Gemeinsame Flotte mit dem Fracht-Logbuch des Handels-Planers** (neu `flotte.py`, byte-gleich in beiden Repos): Ein Schiff, das du hier oder im Logbuch anlegst, umbenennst oder entfernst, ist im anderen Tool genauso da – online, weil beide Seiten auf jaegerfeld.github.io liegen; Offline-Kopien haben je einen eigenen Speicher. Schiffe ohne Draufsicht (z. B. Frachter aus dem Logbuch) stehen im Dialog mit dem Hinweis „noch nicht im Komponenten-Planer“. Ein Schiff mit Fracht an Bord lässt sich hier nicht entfernen.
- **Flotte und Bestückungen werden im Browser gespeichert** (je Schiff, localStorage), ebenso das zuletzt gezeigte Schiff. Nichts geht an einen Server. Entfernen eines Schiffs mit eigener Bestückung fragt vorher nach.
- **Waffen: Alpha-Schaden und Reichweite** auf jeder Waffenkarte (neben Schaden/s), Alpha auch in der Auswahlliste und als Summe **Alpha-Schaden gesamt** über der Draufsicht.

### Geändert
- Ein Bestückungs-Link hat weiter Vorrang: Er zeigt sein Schiff auch dann, wenn es nicht zu deinen Schiffen gehört (gestrichelter Knopf). **+ zu meinen Schiffen** legt es als neues Schiff mit der Link-Bestückung an; vorher wird nichts gespeichert, ein Link überschreibt also keine eigene Bestückung.

## [1.3.1] – 2026-11-22

### Behoben
- Budget: Eine Kommazahl ohne Kürzel wurde falsch gelesen (`2.5` als 25). Jetzt gilt: Punkt oder Komma vor genau drei Ziffern trennt Tausender (`2.500.000`, `2,500,000`), sonst ist es ein Dezimaltrenner. Unlesbare Eingaben (z. B. `2.5.1`) gelten wie bisher als kein Budget.

## [1.3.0] – 2026-11-21

### Hinzugefügt
- **Knopf „Anleitung + How-To“ in der Kopfzeile** (vor „Was ist neu?“): öffnet einen Dialog mit Reitern – Kurzanleitung, Tutorials Schritt für Schritt und Fragen –, auf Deutsch und Englisch; er folgt der Sprachwahl, auch wenn er offen ist. Die Texte stehen in `ANLEITUNG.md` und `MANUAL.md` und werden wie das Changelog in die Seite eingebacken, gehen also auch in der Offline-Kopie.
- Gemeinsame Kopfzeile Kit 4 (`kopfzeile.py`, byte-gleich in allen fünf Tools); der kleine Markdown-Leser kennt jetzt auch nummerierte Listen.

## [1.2.1] – 2026-11-16

### Behoben
- **Komponenten-Auswahl:** Die Leiste rechts verdeckt auf breiten Bildschirmen (ab 1280 px, z. B. Full HD) nicht mehr die rechte Kartenspalte, sondern schiebt die Seite zur Seite. Schließen geht jetzt auch über das × oben rechts, einen zweiten Klick auf dieselbe Karte, einen Klick neben die Leiste oder Esc.

## [1.2.0] – 2026-11-16

### Hinzugefügt
- **Reiter „Komponenten“ (Vorschau):** Komponenten einzelner Schiffe tauschen, zunächst F7C Hornet Mk II und Guardian MX. In der Mitte eine eigene, stilisierte Draufsicht, rundum Karten mit Linien zum Einbauort. Die Auswahl zeigt nur Teile, die in den Steckplatz passen, standardmäßig nur ingame kaufbare.
- **Turmwaffen und Raketen:** Unter jedem Turm und Raketenrack eine Unterkarte, z. B. „12 × Rakete S2“; eine Wahl gilt für alle gleichen Plätze darin.
- **Summen:** Schild-HP, Waffenschaden/s, Raketenschaden, Kühlung und eine vereinfachte Energiebilanz, jeweils mit Differenz zum Werkszustand.
- **Einkaufsliste:** günstigster Händler mit Sternsystem, alle Händler mit Preis und Preisstand zum Aufklappen. Die Bestückung steckt im Link und lässt sich teilen.

## [1.1.0] – 2026-11-10

### Hinzugefügt
- **Schalter „Leihschiffe anzeigen“:** ergänzt beide Ansichten um Tagesmieten und Mietstationen, die Sortierung um „Miete/Tag“. Ausgeschaltet bleibt alles wie bisher.
- **Merkliste:** Schiffe lassen sich auch zum Mieten vormerken. Kaufsumme und Miete pro Tag stehen getrennt, der Budget-Rest rechnet einen Tag Miete mit ein.

## [1.0.0] – 2026-11-10

### Hinzugefügt
- **Ansicht „Nach Schiff“:** alle ingame kaufbaren Schiffe und Fahrzeuge mit günstigstem Standort und den Preisen an den anderen Standorten, sortierbar nach Name, Hersteller, Preis, Standort, Fracht, Crew und Länge.
- **Ansicht „Nach Standort“:** Angebote gruppiert nach System und Standort, mit Preisvergleich zum günstigsten Ort.
- **Filter** nach Suche, System, Standort, Rolle, Budget, Hersteller, Art und Mindestfracht.
- **Merkliste** mit wählbarem Kaufort je Schiff, Kaufstopps, Summe und Budget-Rest.
- Zweisprachig (DE/EN), offline lauffähig, Daten von UEX.
