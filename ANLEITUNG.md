# SC Schiffskauf-Planer – Anleitung

## Kurzanleitung

Der Planer zeigt dir, wo jedes ingame kaufbare Schiff am günstigsten ist und was an einem Standort verkauft wird. Deine Auswahl sammelst du auf einer Merkliste mit Budget.

### Bereiche

- **Nach Schiff:** jedes Schiff und Fahrzeug einmal, mit dem günstigsten Standort innerhalb deiner Filter und den Preisen anderswo (**Auch:**).
- **Nach Standort:** alle Angebote, gruppiert nach Sternsystem und Standort. Die Spalte **Vergleich** zeigt **günstigster Ort**, **nur hier** oder den Aufschlag in Prozent.
- **Komponenten:** Schilde, Kraftwerke, Kühler, Quantum-Antrieb, Radar, Waffen, Türme und Raketen eines Schiffs tauschen, dazu Bergbaulaser mit ihren Modulen, Bergungsköpfe mit ihren Scraper-Modulen und Traktorstrahlen, dazu Flight Blades; oben stehen die technischen Daten des Schiffs. Das ist eine Vorschau, zurzeit mit **Aegis Avenger Stalker**, **Aegis Avenger Titan**, **Aegis Avenger Titan Renegade**, **Aegis Avenger Warlock**, **Aegis Reclaimer**, **Aegis Reclaimer Teach's Special**, **Aegis Vanguard Harbinger**, **Aegis Vanguard Hoplite**, **Aegis Vanguard Sentinel**, **Aegis Vanguard Warden**, **Anvil Arrow**, **Anvil Asgard**, **Anvil C8 Pisces**, **Anvil C8R Pisces Rescue**, **Anvil C8X Pisces Expedition**, **Anvil F7C Hornet Mk II**, **Anvil F7C-M Super Hornet Mk II**, **Anvil F7C-R Hornet Tracker Mk II**, **Anvil F7C-S Hornet Ghost Mk II**, **Anvil F8C Lightning**, **Anvil F8C Lightning Executive Edition**, **Argo MOLE**, **Argo MOLE Teach's Special**, **Argo MOTH**, **Consolidated Outland Nomad**, **Consolidated Outland Nomad Teach's Special**, **Crusader Mercury Star Runner**, **Drake Clipper**, **Drake Corsair**, **Drake Cutlass Red**, **Drake Vulture**, **Drake Vulture Teach's Special**, **Kruger L-21 Wolf**, **Kruger L-22 Alpha Wolf**, **Mirai Guardian**, **Mirai Guardian MX**, **Mirai Guardian QI**, **MISC Freelancer**, **MISC Freelancer DUR**, **MISC Freelancer MIS**, **MISC Hull B**, **MISC Prospector**, **MISC Starfarer**, **MISC Starfarer Teach's Special**, **MISC Starfarer Gemini**, **RSI Perseus** und **Vanduul Scythe**. Die **Origin M60** ist vorbereitet und erscheint, sobald das Star Citizen Wiki ihre Steckplätze führt.
- **Merkliste:** rechts neben der Liste. Hier wählst du den Kaufort je Schiff und siehst **Kaufstopps**, **Summe** und dein Budget.
- Auf schmalen Bildschirmen wechselst du oben mit **Schiffe** und **Merkliste** zwischen Liste und Merkliste.

### Häufige Aktionen

- Oben filtern: **Suche**, **System**, **Standort**, **Rolle** und **Budget max. (aUEC)**.
- **Weitere Filter** aufklappen für **Hersteller**, **Art** und **Fracht mind. (SCU)**.
- Steht unter der Fracht klein **UEX: …**, weicht UEX von den Spieldaten ab. Die große Zahl ist der Wert aus den Spieldaten, von FleetYards bestätigt.
- Sortieren mit **Sortieren nach** und dem Knopf daneben (**↑ Aufsteigend** / **↓ Absteigend**). Ein Klick auf eine Spaltenüberschrift sortiert auch, ein zweiter Klick dreht die Richtung um.
- **Leihschiffe anzeigen** ergänzt Tagesmieten und Mietstationen.
- **Filter zurücksetzen** leert alle Filter. Ansicht und Sortierung bleiben.
- In der Kopfzeile: **DE** / **EN** für die Sprache, **Hell / Dunkel** für die Farben, **Was ist neu?** für die Änderungen. Solange du nichts gewählt hast, gilt die Sprache deines Browsers.

### Daten und Speicherung

- Preise, Standorte und Fahrzeugdaten kommen von [UEX](https://uexcorp.space). Das sind Community-Meldungen. Prüfe den Preis vor dem Kauf im Spiel.
- Komponentendaten kommen aus der [Star Citizen Wiki API](https://api.star-citizen.wiki), die Kaufpreise der Komponenten von UEX.
- Die Datenzeile in der Kopfzeile zeigt Anzahl der Fahrzeuge und Standorte, den Spielstand, den Zeitraum der Preismeldungen und die Bauzeit.
- **Neuesten Stand laden (GitHub)** holt die täglich neu gebauten Daten. Dafür brauchst du Internet.
- Dein Browser speichert lokal (localStorage): Sprache, Farbschema, Filter, Merkliste und die zuletzt geladenen Daten. Nichts davon geht an einen Server.
- Im Reiter **Komponenten** speichert der Browser auch deine Flotte und die Bestückung je Schiff. Die Flotte teilt er online mit dem Fracht-Logbuch des Handels-Planers: ein Schiff, ein Name, in beiden Tools. Zum Mitnehmen oder Teilen gibt es den Link.
- Offline: Lade `SC_Schiffskauf_Planer.html` aus dem [Repository](https://github.com/Jaegerfeld/StarCitizen-Schiffskauf-Planer) herunter und öffne die Datei per Doppelklick. Auch dort funktioniert **Neuesten Stand laden (GitHub)**, wenn du online bist.

## Tutorial: Schiff kaufen

Ziel: Du suchst zwei Schiffe aus, legst ein Budget fest und findest heraus, wo du sie am günstigsten kaufst.

1. Öffne den Reiter **Nach Schiff**.
2. Trag dein Geld in **Budget max. (aUEC)** ein, zum Beispiel `5m` oder `2.500.000`. Die Liste zeigt jetzt nur noch Angebote bis zu diesem Preis. Die Merkliste rechnet mit demselben Betrag.
3. Wähl unter **Rolle** eine Aufgabe, zum Beispiel **Fracht**.
4. Stell **Sortieren nach** auf **Preis**. Das günstigste Schiff steht oben.
5. Klick bei einem Schiff auf **Merken**. Der Knopf zeigt danach **Gemerkt ✓**. Das Schiff steht jetzt in der **Merkliste**, mit dem günstigsten Standort innerhalb deiner Filter.
6. Merk dir ein zweites Schiff auf die gleiche Weise.
7. Sieh dir die **Merkliste** an. Die Schiffe sind nach Kaufstopp gruppiert. Unten stehen **Kaufstopps**, **Summe**, **Budget** und **Bleibt übrig** oder **Fehlt**.
8. Willst du an einem anderen Ort kaufen, wähl ihn im Auswahlfeld unter dem Schiff. Jeder Eintrag zeigt Ort und Preis.
9. Kaufst du an mehreren Orten und gibt es einen Ort, der alle Schiffe verkauft, erscheint ein Hinweis mit dem Mehrpreis. Mit **Alles dort kaufen** setzt du alle Schiffe auf diesen Ort.
10. Hast du Orte von Hand geändert, setzt **Alle auf günstigsten Ort setzen** alles wieder auf den günstigsten Preis.
11. Wechsle zu **Nach Standort** und stell **System** auf dein Sternsystem. Dort siehst du, was an jedem Standort verkauft wird. **Merken** in dieser Ansicht legt das Schiff genau an diesem Standort fest.

### Tipps

- Das Budget versteht `750k`, `5m`, `2,5 Mio`, `2.500.000` und `2,500,000`. Kommazahlen brauchen ein Kürzel: `2,5` allein sind 2,5 aUEC.
- Wenn du **System** änderst, springt **Standort** auf **Alle Standorte** zurück.
- Mit **Leihschiffe anzeigen** kannst du ein Schiff auch zum Mieten merken: Wähl in der Merkliste einen Eintrag mit **Miete:**. Dann stehen **Summe Kauf** und **Miete pro Tag** getrennt, und der Budget-Rest rechnet einen Tag Miete mit ein.
- In **Nach Standort** kannst du einzelne Standorte zuklappen.
- **Liste leeren** löscht die ganze Merkliste nach einer Rückfrage.

## Tutorial: Komponenten

Ziel: Du baust bei der Hornet Mk II einen anderen Schild ein und findest heraus, wo du ihn kaufst.

1. Öffne den Reiter **Komponenten**. Filter, Liste und Merkliste sind hier ausgeblendet.
2. Klick auf **Schiffe …** (beim ersten Mal auf **Schiffe wählen**). Unter **Alle Schiffe** findest du ein Schiff über **Suchen**, die Filter **Hersteller** und **Einsatz** und die **Sortierung** (Hersteller, Name, Größe, Einsatz).
   - **Ansehen** öffnet das Schiff zur Probe, ohne es in die Flotte zu nehmen. Oben steht es gestrichelt mit „Vorschau“. Du kannst es bestücken; mit **+ zu meinen Schiffen** übernimmst du es jederzeit samt Bestückung, mit **Vorschau schließen** verwirfst du es. Es gibt immer nur eine Vorschau, sie übersteht auch ein Neuladen.
   - **+ Flotte** fügt das Schiff gleich deiner Flotte hinzu, zum Beispiel die **Anvil F7C Hornet Mk II**. Oben stehen deine Schiffe als Knöpfe; damit schaltest du um. Hast du ein Modell zweimal, füg es zweimal hinzu: Jedes Schiff hat seine eigene Bestückung, und unter **Deine Flotte** kannst du ihm einen Namen geben. Oben links siehst du ein Bild des gezeigten Schiffs (eigener Screenshot).
3. In der Mitte siehst du eine Draufsicht. Rundum stehen Karten für jeden Steckplatz, mit Typ, Größe (`S1`, `S2` …) und dem verbauten Teil. Linien führen zum Einbauort.
4. Klick auf eine Karte vom Typ **Schild**. Rechts öffnet sich eine Auswahl mit allen Teilen, die in diesen Steckplatz passen.
5. Jede Zeile zeigt Name, Preis, Händler und die Werte. Die Zahlen mit + oder - sind der Unterschied zum Standardteil. Die Marken **Standard** und **verbaut** zeigen, was ab Werk drin ist und was gerade eingebaut ist.
6. Klick auf ein Teil, um es einzubauen. Die Karte zeigt danach **geändert**.
7. Schließ die Auswahl mit **Schließen**, mit dem × oben rechts, mit Esc, mit einem zweiten Klick auf dieselbe Karte oder mit einem Klick daneben.
8. Prüf die Summen über der Draufsicht: **Schild-HP gesamt**, **Waffenschaden/s**, **Alpha-Schaden gesamt**, **Raketenschaden gesamt**, **Kühlung** und die Energiebilanz (erzeugt / Bedarf). Pfeile zeigen den Unterschied zum Werkszustand. **⚠ zu wenig** heißt, das Kraftwerk liefert weniger, als die Teile brauchen.
9. Scroll zur **Einkaufsliste**. Wähl darüber **Günstigster Preis** oder **Wenige Orte**: Die erste Wahl nennt für jedes getauschte Teil den billigsten Händler, die zweite legt die Teile auf möglichst wenige Standorte und gruppiert die Liste nach Ort. Unter der Liste steht, was die andere Wahl an Orten und aUEC ausmachen würde. **Habe ich schon** nimmt ein Teil von der Liste, wenn du es nicht kaufen musst; es bleibt eingebaut und steht danach unter **Schon vorhanden**, von wo **Doch kaufen** es zurückholt. Mit **alle … Händler** klappst du alle Händler mit Preis und Datum der Preismeldung auf.
10. Deine Bestückung merkt sich der Browser von selbst. Zum Teilen oder für ein anderes Gerät klick auf **Link zu dieser Bestückung kopieren**. Wer den Link öffnet, sieht das Schiff als Vorschau und kann es in seine Flotte übernehmen.

### Tipps

- Unter jedem Turm und Raketenwerfer steht eine Unterkarte, zum Beispiel für die Raketen. Eine Wahl dort gilt für alle gleichen Plätze darin. Willst du mischen, klick in der Auswahl auf **Plätze einzeln wählen**; jeder Platz bekommt dann eine eigene Karte. **Dieses Teil für alle Plätze** setzt sie wieder gleich.
- Manche Plätze nehmen mehrere Größen auf, zum Beispiel der Nasenturm der Hornet Mk II (`S2–3`). Die Auswahl zeigt dann die Teile aller passenden Größen; in jeder Zeile steht die Größe des Teils.
- Bergbau- und Bergungsmodule haben immer je Platz eine eigene Karte, weil man sie oft mischt.
- Baust du einen anderen Turm oder Raketenwerfer ein, wird die Wahl der Waffen oder Raketen darin zurückgesetzt.
- Die Auswahl zeigt zuerst nur ingame kaufbare Teile. Entferne den Haken bei **Nur ingame kaufbare zeigen**, um auch Loot, Crafting und Werksteile anderer Varianten zu sehen.
- **Sortieren nach** ordnet die Auswahl nach einem Wert (Vorgabe: der Hauptwert, z. B. Kühlung), nach Güte, Klasse, Preis oder Name. Der Knopf daneben kehrt die Reihenfolge um. Die Wahl merkt sich der Planer je Komponententyp.
- **Gecraftete Teile:** Mit **Rechnen mit Qualität** stellst du ein, mit welcher Qualität die Liste rechnet. 500 ist normal, also wie gekauft. Wählst du zum Beispiel 900, zeigt jede Zeile die Werte eines mit Q 900 gecrafteten Teils, und ein Klick baut es so ein. **eigener Wert** nimmt jede Zahl von 1 bis 1000. Teile ohne passenden Bauplan behalten ihre normalen Werte, das steht dann dabei.
- **Qualitätsstufen** unter einem Teil zeigt alle Stufen, das Material je Platz und was es bewirkt. Bei Kraftwerken ändert sich die Energie nur an Schwellen, dazwischen bringt besseres Material dort nichts.
- Geplante Teile mit anderer Qualität stehen nicht auf der Einkaufsliste, sondern darunter unter **Selbst craften**. Hast du das Teil schon, klick auf **Habe ich schon**. Was du im Inventar mit Qualität eingetragen hast, zählt als vorhanden.
- **Deine gecrafteten Teile:** Trag sie im Handels-Planer unter **Fracht-Logbuch → Inventar** mit **🛠 Gecraftet** ein. Danach stehen sie hier oben in der Auswahl, mit Lagerort und Werten. Ein Klick weist das Stück dem Platz zu. Steckt es schon woanders, fragt der Planer, bevor es umzieht; am alten Platz kommt wieder das Standardteil hinein. Das gilt nur für deinen Plan: Im Spiel baust du selbst um.
- **Rechnen mit Qualität** nimmt dieselbe Qualität auf jedem Materialplatz an, deine eigenen Teile rechnen mit ihrer Qualität je Platz. Heben zwei Plätze denselben Wert, zählen ihre Änderungen zusammen. Das ist im Spiel an einem Schild nachgeprüft, bei den anderen Teilen nehmen wir dasselbe an.
- **Standard wiederherstellen** setzt einen Steckplatz zurück, **Alles auf Standard** das ganze Schiff.
- Ganz oben stehen die technischen Daten des Schiffs: Maße, Masse, Fracht, Türen und Luken, Tempo, Beschleunigung und Drehraten. Fährst du mit der Maus über den Schiffsnamen, erscheint die Beschreibung; der Knopf **i** daneben klappt sie auf.
- **Teile aus deinem Inventar:** Führst du im Handels-Planer (oder im Cockpit) das Inventar im Fracht-Logbuch, kennt der Planer es im selben Browser. Eigene Teile stehen in der Auswahl oben, mit Anzahl und Lagerort. Die Einkaufsliste zieht sie ab, stückgenau: Liegt ein Schild im Lager und planst du zwei, bleibt einer zu kaufen. Vorhandenes steht darunter. Hast du das Teil eingebaut, klick auf **Ist eingebaut**; dann zählt es weiter als vorhanden, auch wenn es nicht mehr im Lager liegt.
- Unter der Draufsicht steht die Leiste **Lackierung und Blades**. Bei **Lackierung** findest du alle Lackierungen, die laut Spieldaten auf das Schiff passen. Die meisten haben keinen bekannten Preis im Spiel (meist Echtgeld). Das Flight Blade bestimmt Tempo und Wendigkeit. Wählst du ein anderes (PHB: wendiger, TSB: schneller), ändern sich Tempo und Drehraten oben, mit Pfeil für den Unterschied zum Werks-Blade. Hat ein Schiff noch kein anderes Blade oder ist es fest verbaut, sagt das die Auswahl.
- Die Energiebilanz ist vereinfacht: alle Verbraucher außer dem Quantum-Antrieb laufen gleichzeitig, ohne Waffen-Energiepool.
- Die Draufsicht ist eine eigene, stilisierte Zeichnung und nicht maßstäblich.

## Fragen

### Warum fehlt ein Schiff?

- Die Liste zeigt nur Schiffe, die mindestens ein Standort im Live-Spiel verkauft. Schiffe, die man nur mieten kann, stehen nicht drin.
- Prüf deine Filter. **Filter zurücksetzen** zeigt wieder alles.

### Stimmen die Preise?

- Die Preise sind Community-Meldungen bei UEX und können dem Spiel hinterherhinken. Prüf den Preis vor dem Kauf im Spiel.

### Was passiert mit meiner Merkliste nach einem Update?

- Die Merkliste bleibt in deinem Browser. Wird ein Schiff nicht mehr verkauft, fällt es heraus. Verkauft dein gewählter Ort es nicht mehr, springt der Eintrag auf den günstigsten Ort.

### Ich sehe meine Daten auf einem anderen Gerät nicht.

- Merkliste, Filter, deine Schiffe und Bestückungen liegen nur im Browser, in dem du sie angelegt hast. Eine Bestückung aus **Komponenten** nimmst du per Link mit.

### Was zeigt „Neuesten Stand laden (GitHub)“?

- Der Knopf lädt die Daten des letzten täglichen Baus. Klappt das nicht, bleiben die eingebauten Daten aktiv. Geladene Daten nutzt der Browser auch beim nächsten Öffnen, solange sie neuer sind als die eingebauten.
