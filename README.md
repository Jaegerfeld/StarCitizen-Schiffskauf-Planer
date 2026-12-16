# StarCitizen-Schiffskauf-Planer

**Version 1.2.1** · 🇬🇧 English · [🇩🇪 Deutsch](README.de.md)

A ship purchase planner for *Star Citizen*: see **where each ship is cheapest** and **what is sold at
your location**, then collect your picks on a wishlist with a budget.

**▶ Use online:** in the SC Cockpit: https://jaegerfeld.github.io/sc-cockpit/#/flotte/schiffskauf · single page: https://jaegerfeld.github.io/StarCitizen-Schiffskauf-Planer/app.html
**▶ Use offline:** download [`SC_Schiffskauf_Planer.html`](SC_Schiffskauf_Planer.html) and open it (double-click).

The whole app is **one self-contained HTML file**: no install, no server. The interface is
**bilingual (English/German)**, switchable in the header.

## Features

- **By ship:** every ship and vehicle sold in game with its cheapest location and the prices elsewhere.
- **By location:** offers grouped by star system and location, compared to the cheapest place.
- **Sort** by name, manufacturer, price, location, cargo, crew or length.
- **Filter** by search, system, location, role, budget, manufacturer, type and minimum cargo.
- **Rentals (optional):** a switch adds daily rental prices and rental stations to both views.
- **Wishlist:** choose the buying location per ship and see buying stops, total and remaining budget.
- **Components (preview):** swap a ship's shields, power plants, coolers, quantum drive, radar, weapons,
  turrets, missiles, mining lasers with modules, salvage heads with scraper modules and tractor beams, only parts that fit, with totals and a shopping list (cheapest shop, all shops to
  expand). First 42 ships by Aegis, Anvil, Argo, Consolidated Outland, Crusader, Drake, Kruger, Mirai, MISC, RSI and Vanduul (named "Manufacturer Ship name"); ship list with search, filters and sorting, view for a try without a fleet; own fleet (the same model more than once), loadout per ship stored in the browser and shareable as a link; weapons with damage/s, alpha and range.
- **Daily data:** the online version is rebuilt every day. The in-app button loads that build's
  `data.json`, also from an offline copy.

## Rebuild / update the bundled data

- **Windows:** double-click [`Schiffskauf_Planer_aktualisieren.bat`](Schiffskauf_Planer_aktualisieren.bat)
- **Linux/macOS:** `./Schiffskauf_Planer_aktualisieren.sh`
- **direct:** `python schiffskauf_planer_bauen.py`

Requires **Python 3.9+**, standard library only.

## Data sources & credits

Purchase and rental prices, vehicle data and terminals: [UEX](https://uexcorp.space) (public API). Prices are
community reports and can lag behind the game, so verify in game before buying.
Components, slots and key values: [Star Citizen Wiki API](https://api.star-citizen.wiki) (live-patch game data,
including UEX prices per shop). The top views are own drawings made from own screenshots.
Effect of material quality on crafted parts: game data (`qualitaet_spiel.json`). The file is built in the
[Blueprint Planner](https://github.com/Jaegerfeld/StarCitizen-Bauplan-Planer) with `werkzeuge/spieldaten/qualitaet_bauen.py`; rebuild it on each patch and copy it here.
Cargo corrections (`laderaum_spiel.json`): where the game data (`Game2.dcb`) and [FleetYards.net](https://fleetyards.net)
agree on a cargo value that differs from UEX, the page shows the game value with the UEX value below it.

## Disclaimer

All sources with their terms: [QUELLEN.md](QUELLEN.md). This site is not endorsed by or affiliated with the Cloud Imperium or Roberts Space Industries group of companies. All game content and materials are copyright Cloud Imperium Rights LLC and Cloud Imperium Rights Ltd. Star Citizen®, Squadron 42®, Roberts Space Industries®, and Cloud Imperium® are registered trademarks of Cloud Imperium Rights LLC. All rights reserved.
Developed largely with AI ([Claude Code](https://claude.com/claude-code)). License: BSD-3-Clause.
