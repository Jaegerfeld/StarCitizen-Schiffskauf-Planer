# Changelog

All notable changes to this project. Format based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), versions follow [SemVer](https://semver.org/). German version: [CHANGELOG.md](CHANGELOG.md).

## [1.37.0] – 2026-12-30

### Added
- **Components without the Wiki API.** If the Star Citizen Wiki does not answer, the build takes the same game data from the archive the Wiki itself is filled from ([scunpacked-data](https://github.com/StarCitizenWiki/scunpacked-data) on GitHub). This also works in the daily build on GitHub, which has no cache. In a test run with the Wiki blocked, 1,254 of 1,256 catalog entries and all 48 ships matched the build from the Wiki; two cannons differ by 1 DPS. German ship descriptions are missing then (the page shows the English one from the game). The "As of" line shows the archive's date.
- **Component prices straight from UEX.** They used to come through the Wiki; now the build asks UEX itself and only takes the Wiki's prices if UEX does not answer. Same prices as before, but newer report dates, places spelt as UEX spells them (for example "Area 18" instead of "Area18") and only shops UEX currently lists.

## [1.36.3] – 2026-12-30

### Fixed
- **Scatter guns show alpha and DPS per shot.** Until now the value was the damage of a single pellet, an eighth with 8 pellets, for example 154 instead of 1,235 alpha on the Dominance-1 Scattergun. This affects the 13 scatter guns that fire several pellets per shot; their DPS now match the fire mode value in the game. Other weapons are unchanged.

## [1.36.2] – 2026-12-30

### Fixed
- **A local build survives a Wiki API outage.** Every build keeps the Wiki's answers in the cache `kp_cache`. If the Wiki is unreachable, the build takes the last kept answers, however old, and warns in the build log. The tab's “As of” line then shows the date of that data. After the first failed request the build stops asking the Wiki.

## [1.36.1] – 2026-12-30

### Fixed
- **The “Components” tab no longer disappears when the Star Citizen Wiki is down.** On 30 Dec the Wiki API was unreachable and the daily build left the tab out. Now every build also publishes the component data as `komponenten.json`; if the Wiki is down, the next build takes that data (the “As of” line in the tab shows its date). Only if that is missing too does the tab drop out as before.

## [1.36.0] – 2026-12-19

### Added
- **Components: Origin M60 prepared.** Top view from an own top screenshot, mount positions from the geometry in the 5.0 game data, ship picture from an own side view. The Star Citizen Wiki still lists the M60 without slots; it appears in the tab as soon as the wiki adds them (the planner is rebuilt daily).

### Changed
- **Components:** a ship for which the wiki has no slots yet is left out of the build instead of stopping the whole tab.

## [1.35.1] – 2026-12-19

### Changed
- **Star Citizen 5.0:** the cargo correction now applies to 5.0.0. In the 5.0 game data the Starlifter A2 (216 SCU) and the MULE (1 SCU) have the same cargo grids as before; UEX still reports 234 and 2.
- **Components, “Calculate with quality”:** base values from 5.0. The shield strength of 62 shields and the aim-assist range of 11 radars have changed. While the component list from the wiki still reports 4.10.3, the tab shows a note.

## [1.35.0] – 2026-12-18

### Added
- **Components: Drake Corsair and Aegis Avenger Titan, plus Avenger Stalker, Warlock and Titan Renegade**, 47 ships in all. Top view from own top screenshots, mount positions from the geometry in the game data (patch 4.10.3), ship picture from an own side view. The Avenger variants have the same hull and the same slots as the Titan.
- **Corsair:** in the hangar the wings stand folded up and look wider from above. Wing guns and missile racks therefore sit at the point along the drawn wing that they have in the data.

## [1.34.0] – 2026-12-16

### Added
- **Components: your crafted parts.** Pieces you entered with their values in the Trade Planner's inventory are at the very top of the selection, with storage place and values. A click assigns the piece to this slot.
- **Every piece only once:** if it already sits in another ship or slot, the planner names ship and slot and asks whether to move it. The inventory shows where it is fitted.
- **Quality per material slot:** card, totals, parts link and material list also calculate with different qualities in one part (for example Q 664/616/616).

## [1.33.1] – 2026-12-16

### Fixed
- **Components: quality now calculates like the game.** Where two material slots raise the same value, the game adds their changes. The planner had multiplied them and was slightly too high at high quality, for example 41.1 instead of 40.8 cooling for the Bracer at Q 1000. Verified at the Fabricator with the WEB shield.

## [1.33.0] – 2026-12-16

### Added
- **Components: calculate with quality.** Crafted parts can be better than bought ones. In the selection you set the quality: normal (500), 700, 800, 900, 1000 or your own value. The list recalculates all craftable parts, and a click fits the part with that quality. Card, totals and link follow.
- **Quality levels per part** to unfold: values from quality 1 to 1000, for power plants the thresholds at which the power changes, plus the material per slot and what it does.
- **“To craft yourself”** below the shopping list names the planned parts with quality and material. They have no purchase price and do not count in the total.
- Based on the game data of patch 4.10.3. The calculation uses the same quality in every material slot. Where two slots raise the same value, they are multiplied; this has not been verified in the game yet.

### Changed
- **Phone:** head and list of the selection now scroll together, the × stays in view.

## [1.32.1] – 2026-12-15

### Changed
- **Starts in your browser's language.** On the first visit the page now appears in the language of your browser: German for a German browser, otherwise English. A choice with **DE | EN** still applies and stays saved.

## [1.32.0] – 2026-12-15

### Added
- **“What's new?” in English.** In the English view the changelog now reads in English, all versions back to 1.0.0. The link at the bottom leads to the English file on GitHub.

## [1.31.1] – 2026-12-15

### Fixed
- **Components: the Reclaimer's power.** The Aegis Reclaimer and its Teach's Special said “output 0” because the built-in power plant was missing. Its 28 segments now count, and the planner names it below the power balance.

## [1.31.0] – 2026-12-15

### Fixed
- **Components: no more missile racks from other ships.** The selection also showed racks that, according to the game data, belong firmly to another ship, for example a second MSD-322 from the Cyclone MT or the MSD-442 of the Syulen. Now only racks that fit the chosen ship are listed. On the Guardian MX that is just its own rack.
- If you had fitted such a foreign rack, the planner resets that slot to the factory rack, including the missiles in it.

## [1.30.0] – 2026-12-15

### Fixed
- **Components: slots that take several sizes.** The planner only offered parts of the largest size. Now it shows all sizes that fit according to the game data, and the card names the range (for example `S2–3`):
  - **Nose turret of the Hornet Mk II** (F7C, Ghost, Tracker, Super Hornet): weapons S2 and S3.
  - **Freelancer and Freelancer MIS, outer missile slots on the wings:** missile racks S3 and S4. On the Freelancer even the factory rack was missing from the selection because of this.
- **Components: missiles in the ball turret of the F7C-M.** If you fit the Anvil F7C-M Mk II Ball Turret to a Hornet Mk II, the card for its eight S1 missiles now appears too. On the Super Hornet the missile rack in the turret was listed as “empty”; now the planner shows rack and missiles, and the missile damage counts.

## [1.29.0] – 2026-12-15

### Added
- **Components in the player cockpit: your own pictures.** A click on the ship's picture or on the small picture in “⚙ Ships …” assigns a picture of your own (from cockpit 0.37.0 on). Nothing changes on the standalone page.

## [1.28.0] – 2026-12-15

### Added
- **Components: four more Teach's Specials**, 42 ships in total. Hull and mounting points as on the base ship; different from the factory according to the game data (patch 4.10.3):
  - **Aegis Reclaimer:** Cinch Scraper Module instead of ReadyGrip Tractor Module.
  - **Consolidated Outland Nomad:** power plant Fortitude instead of IonBurst, shields Bulwark instead of WEB.
  - **Drake Vulture:** the second module of each salvage head is a Trawler Scraper Module.
  - **MISC Starfarer:** fuel tanks GSX-HP instead of CR-60. The planner does not show tanks, so the cards are the same as on the base ship.
- **Fleet:** Golem and Fortune Teach's Special are known in the shared fleet, but like their base ships they have no top view here yet.

## [1.27.0] – 2026-12-15

### Added
- **Components: mix missiles and turret weapons.** One choice still applies to all equal slots of a rack or turret. **Choose the … mounts one by one** in the selection gives every slot a card of its own, **This part for all … mounts** makes them equal again.

### Fixed
- **Components: mining modules can be chosen one by one.** On mining lasers with two or three module slots (for example Arbor MH2, Helix II) one choice applied to all slots. Now every slot has a card of its own. Saved loadouts are kept: the module chosen so far is in all slots.
- **Components:** the stray dot at the end of the values on module cards is gone.

## [1.26.0] – 2026-12-15

### Added
- **Components: Argo MOLE Teach's Special**, 38 ships in total. Hull and mounting points as on the MOLE; from the factory, according to the game data (patch 4.10.3), different mining lasers: Helix II at the front, Klein-S2 left and right instead of Arbor MH2. It can be added to the fleet even though UEX does not list it as a ship of its own.

## [1.25.0] – 2026-12-15

### Added
- **Components: parts from your inventory.** The planner reads the cargo ledger's inventory (only in the same browser). In the selection your own parts are at the top in a group of their own, with number and storage place; the cards say how many matching parts are in the inventory and whether you own the chosen part.
- **The shopping list subtracts what you have**, piece by piece: if one shield is in storage and two are planned, one stays on the list. What you have is listed below with its storage place. **Is fitted** remembers a part as owned even if it is no longer in storage afterwards; **Buy after all** puts it back on the list. If the same part is also planned for another ship of the fleet, it says so. The reminders in the cockpit follow the shortened list.
- **Components: livery** as a slot of its own below the top view. You can choose from all liveries that fit the ship according to the game data (patch 4.10.3), on 36 of 37 ships (there are none for the Vanduul Scythe). Most have no known price in the game.

## [1.24.0] – 2026-12-10

### Added
- **Components: Flight Blades.** Below the top view there is a bar of its own, **Blades**: plug-in modules without a fixed place on the hull, hence without a line. All 37 ships show their factory blade. For seven ships (Kruger L-21 Wolf and L-22 Alpha Wolf, all three Pisces, Arrow, Asgard) the game data (patch 4.10.3) currently has two other blades to choose from: PHB (more agile, slower) and TSB (faster, less agile), with price and dealer. On 11 ships the blade is built in according to the game data; the remaining 19 have no alternative yet. The planner reads which blade fits from the ID in the game, not from a list per ship; new blades and further kinds of blades (for example for AI, turrets or scanners) only need one entry in the list of types.
- **Components: technical data per ship** as text at the top: dimensions, mass, cargo (SCU), doors and hatches, speed (SCM, SCM with afterburner, NAV), acceleration (0→SCM, 0→NAV, thrust in g), turn rates (pitch, yaw, roll, with and without afterburner). Speed and turn rates follow the fitted blade; arrows show the difference from the factory blade. The game data has no NAV with afterburner.
- **Components: description of the ship** as hover text above the ship's name and to fold out with the **i** button next to it (also on the phone). Where the game data has no German description, the English one is shown.

## [1.23.0] – 2026-12-09

### Added
- **Components: Anvil Asgard**, 37 ships in total. Top view from our own top screenshot, mounting points from the geometry in the game data (patch 4.10.3): pilot turret at the nose, lower turret, four weapons on top, missile turret on the back, two door guns. The weapons in the pilot turret and the lower turret are estimated around the middle of the turret; components that fall on the same point in the data are moved slightly apart. A picture of the ship is still missing (no side screenshot).

## [1.22.0] – 2026-12-09

### Added
- **Components: MISC Starfarer and Starfarer Gemini**, 36 ships in total. Top view from our own top screenshot, all mounting points from the geometry in the game data (patch 4.10.3): side cannons below the nose, front turret above the bridge, two rear turrets on the rear cross beam, two weapons per turret. The Gemini has the same hull and additionally a built-in missile launcher (S6) at the refueling nozzle below the nose; its front turret carries S5 instead of S4. A picture of the ship is still missing (no side screenshot).

## [1.21.0] – 2026-12-09

### Added
- **Components: Anvil F7C-M Super Hornet Mk II and Vanduul Scythe**, 34 ships in total. The first ships made from just one top screenshot of our own: the top view is drawn from it, all mounting points come from the geometry in the game data (patch 4.10.3), to scale with the drawn length. Both still lack a picture of the ship (no side screenshot).
- Super Hornet: nose turret, two wing weapons, ball turret on top with two weapons and a missile rack, two fixed missile racks in the bay below. In the screenshot the wings are folded back (parked); the wing weapons therefore sit at two thirds of the drawn wing, just as they sit at two thirds of the span in the data.
- Scythe: drawn asymmetrically (large wing on the right, narrow outrigger on the left). Weapons and missile racks are built in; components and missiles can be swapped.

## [1.20.0] – 2026-12-09

### Added
- **Components: nine variants of ships already covered**, 32 ships in total. They use the top view and picture of their base ship; that hull and attachment points are the same has been checked against the geometry in the game data (patch 4.10.3).
  - Same slots as the base ship: Anvil F7C-R Hornet Tracker Mk II, F7C-S Hornet Ghost Mk II, F8C Lightning Executive Edition.
  - Fewer slots: Anvil C8 Pisces (without the wing weapons of the C8X), Aegis Vanguard Hoplite (without the rear racks).
  - Slots of their own, position from the game data: MISC Freelancer MIS (two missile launchers on top of the hull), MISC Freelancer DUR (instead of the inner racks one behind each outer rack), Aegis Vanguard Harbinger (bomb bay on the right below the hull, one turret weapon fewer), Aegis Vanguard Sentinel (second power plant).
- Not included yet because their hull looks different from above: F7A and F7C-M Mk II, Freelancer MAX (wider, the racks sit 4.4 m further out), Cutlass Black, Blue and Steel. They follow with top screenshots of their own.

## [1.19.1] – 2026-12-09

### Changed
- **Freelancer: mounting points of the weapons from the game data.** Side cannons, rear turret and the four wing racks now sit where the ship's geometry (patch 4.10.3) names their attachment points, instead of at the spots marked by hand. The length of the top view sets the scale. This moves the side cannons to the hull and the inner racks closer to the wing tip. Components stay evenly spread.

## [1.19.0] – 2026-12-09

### Added
- **Components: four new ships**: Consolidated Outland Nomad, Crusader Mercury Star Runner, MISC Freelancer and MISC Prospector. Each has its own top view and picture from our own screenshots; the author marked the mounting points of the weapons, racks and the mining laser. The tab now has 23 ships.
- Nomad: the missile racks below the wings are built in, only the missiles are swapped. The game data lists the tractor beam in the remote turret as not swappable; it gets no card.
- Mercury Star Runner: the top view is drawn asymmetrically (cockpit block left of the middle). The two nose weapons sit in a fixed twin mount and share one point. Of the racks, 5 and 7 are on the inside, 6 and 8 on the outside; the game data names no position.
- Freelancer: standard version (DUR, MAX and MIS have other slots). The side cannons are fixed twin mounts, the two weapons are swapped.
- Prospector: the mining laser on the arm with its module slot.

## [1.18.0] – 2026-12-08

### Added
- **Components: sort the selection.** In the selection for a slot, below “Only show parts buyable in game”, there is the row “Sort by”. You can choose any value the matching parts have (for example cooling, power draw, IR signature; the main value is marked and is the default), plus grade (A–D), class, price and name. The button next to it reverses the order and says what it currently is (“best first”, “A first”, “cheapest first” …). For values where less is better (power draw, signatures, spool time …) the smallest is at the top. Parts without the value are always at the bottom. Sorted by grade or class, every group gets a heading; within it the main value counts. The sorted value is bold in every row. The choice applies per component type and stays saved.

## [1.17.0] – 2026-12-06

### Added
- **Cargo hold corrected from the game data.** Where the game data (cargo grid of the standard loadout in `Game2.dcb`) and FleetYards.net name the same cargo hold and UEX differs, the list shows the game's value and below it, in small print, the UEX value. This currently concerns two ships: Crusader A2 Hercules Starlifter (216 instead of 234 SCU) and Drake MULE (1 instead of 2 SCU). Filter and sorting use the game's value.
- The corrections are in `laderaum_spiel.json`. They only apply to the patch they were checked for (4.10.3); with another game version the build suspends them and warns.

## [1.16.2] – 2026-12-06

### Changed
- The fan notice now uses the wording CIG requires for fan works (Fankit Agreement, section 2.7: “This site is not endorsed by or affiliated with …”) instead of a sentence of our own; it names the rights holders Cloud Imperium Rights LLC and Ltd.

## [1.16.1] – 2026-12-06

### Changed
- Sources brought up to date: new file `QUELLEN.md` (data, terms, fonts), linked from the README and the page footer.
- Fan notice in the wording of the RSI terms of service (“Unofficial fan site … game content © CIG”).
- Besides UEX the footer also names the Star Citizen Wiki API (components).

## [1.16.0] – 2026-11-27

### Added
- **Shopping list: “I have it”.** Every swapped part still goes onto the shopping list automatically. New is the button **I have it** in every row: it takes the part off the list, for example because it is already in the ship or in your storage. The part stays fitted; only the total, the number of places and the reminders in the cockpit leave it out.
  - Parts taken off are listed below under **Already owned**. **Buy after all** puts a part back on the list.
  - The mark applies to exactly this part in this slot of this ship. If you fill the slot with something new, the new part is on the list again.
  - For groups such as “2 × weapon” the mark applies to the whole group.

## [1.15.0] – 2026-11-27

### Added
- **Shopping list: “Lowest price” or “Fewest places”.** Above the shopping list there is a switch. “Lowest price” names the cheapest dealer for every part, as before. “Fewest places” puts the parts on as few locations as possible (station, city, outpost), the price comes second; the list is then grouped by place, with a subtotal per place. Both views name the number of places and say what difference the other choice would make in places and aUEC. The choice stays saved, and the reminders in the cockpit follow it.
- Every dealer's offer now carries the dealer's location; several shops at one location count as one place.

### Fixed
- **Hornet Mk II: the nose turret could not be assigned.** The slot knows exactly one matching part, the “Anvil Hornet Mk II S3 Nose Turret”, and no dealer stocks it. With “Only show parts buyable in game” ticked (default) the selection therefore stayed empty. If there is no buyable part for a slot, the selection now shows all matching parts and says so. After choosing the turret, the card for its two S3 weapons appears below it.

### Note
- “Fewest places” picks the locations step by step (always the place that covers the most parts still open). That is usually, but not in every case, the smallest possible number of places.

## [1.14.1] – 2026-11-26

### Changed
- **This tool's address now redirects to the SC Cockpit.** The Ship Purchase Planner has moved into the [SC Cockpit](https://jaegerfeld.github.io/sc-cockpit/): Fleet (My ships, Ship purchase). If you open https://jaegerfeld.github.io/StarCitizen-Schiffskauf-Planer/, you land in the matching area there; online your data is the same because cockpit and tool use the same browser storage. Loadout links (`#kp=…`) open the loadout in the cockpit.
- This page itself can still be reached: https://jaegerfeld.github.io/StarCitizen-Schiffskauf-Planer/app.html. Nothing has changed in the tool.

## [1.14.0] – 2026-11-26

### Added
- **Components: connection to the cockpit.** The component planner now also runs in the “Fleet” area of the [SC Cockpit](https://jaegerfeld.github.io/sc-cockpit/). There, below the shopping list, you find **“Take the shopping list over as reminders”**: each swapped part becomes a reminder with number, cheapest dealer and price. After that the open reminders follow the shopping list by themselves; ticked ones stay. Nothing changes in the ship purchase planner itself, there are no reminders here.

### Fixed
- Changelog: the entries 1.10.0 to 1.13.0 carried consecutive dates up to 30 Nov; all four were released on 26 Nov 2026.

## [1.13.0] – 2026-11-26

### Added
- **Components: six new ships**, each with its own top view and picture from our own screenshots, mounting points marked by the author. The tab now has 19 ships.
  - **Aegis Vanguard Warden:** main cannon S5 and four S2 as a tight block of four at the nose, manned turret (2 × S3), four built-in racks below the wings.
  - **Anvil C8X Pisces Expedition:** two cannons at the nose, two wing weapons, two racks below.
  - **Anvil C8R Pisces Rescue:** two cannons at the nose, two racks on the sides.
  - **Anvil Arrow:** two wing weapons S3, chin turret with two S1, four racks below the wings.
  - **Drake Cutlass Red:** four S3 weapons below nose and wings (no racks according to the game data; the turret is a scanner).
  - **Aegis Reclaimer:** manned turret (2 × S5), six remote turrets (2 × S3 each), two salvage heads with modules, seven built-in point defenses.

### Fixed
- A slot that takes several kinds of parts according to the game data now gets the kind of the fitted part. Otherwise the missile racks of the Pisces appeared as a weapon with the wrong selection. The previous 13 ships are not affected (checked).

## [1.12.0] – 2026-11-26

### Added
- **Components: picture of the ship.** At the top left next to the totals there is a side view of the ship shown, cropped from our own screenshots (about 20–25 KB each, embedded in the page, so it is there offline too). L-22 Alpha Wolf and Guardian QI show the picture of their sister model with the same hull; the caption says so. Narrow screens stack picture and totals.

## [1.11.0] – 2026-11-26

### Added
- **Components: scraper modules in the salvage heads** (MOTH, Vulture). Every Baler head has two module slots; each slot is a card of its own because there are usually two different modules in it (for example Cinch and Abrade, on the Vulture Cinch and ReadyGrip on the left). You can choose from the scrapers Abrade, Cinch, Comer, Hart, Trawler and the tractor module ReadyGrip, with price and dealer.
  - Values in percent of the head without a module: speed (rate of removal), radius and yield.
  - The game data lists the module slots as not swappable; in the game they can be changed, which is why the planner offers them.

## [1.10.0] – 2026-11-26

### Added
- **Components: ship list with search, filter and sorting.** The dialog is now called **Ships …**; under **All ships** you filter by manufacturer and use (combat, industry, exploration …) and sort by manufacturer, name, size or use. Every row names role and size from the game data.
- **Components: view a ship without a fleet.** **View** opens a ship on trial (dashed at the top with “Preview”). You can fit it out and at any time take it over with its loadout using **+ add to my ships** or drop it with **Close preview**. The preview survives a reload; a shared link also opens as a preview.

### Changed
- **Ship names follow the pattern “manufacturer ship name”** (like UEX), for example “Anvil F7C Hornet Mk II” instead of “Hornet Mk II”, in buttons, list and fleet.
- The link to a loadout is no longer permanently in the address bar; it is created when you copy it. Previously a reload opened the ship shown again as a link ship.

## [1.9.0] – 2026-11-26

### Added
- **Components: RSI Perseus.** Its own top view from our own screenshot, mounting points marked by the author in top, side and front view. The tab now has 13 ships.
  - Manned turrets top and bottom: two RSI Medusa S8 (fixed) and two Mantis S3 (swappable) each.
  - Remote turrets top and bottom: two S3 weapons each.
  - Six M2C “Swarm” S1 point defenses (fixed), two torpedo racks S5 (fixed, torpedoes swappable).
  - The torpedo camera carries no weapon and has no card.
- **Built-in weapons** appear as a card marked “fixed” if a ship carries them as its main armament (currently only the Perseus). They count in damage/s and alpha; the selection only shows the built-in part.

### Changed
- Turrets of the same build on one ship (Perseus top/bottom) get separate slots. Saved loadouts of the other ships remain valid.

## [1.8.0] – 2026-11-25

### Added
- **Components: F8C Lightning, MOTH, L-21 Wolf, L-22 Alpha Wolf, Guardian and Guardian QI.** Their own top views from our own screenshots, mounting points marked by the author. L-22 and Guardian QI use the drawing of their base model (same slots according to the game data). The tab now has 12 ships.
  - F8C: six cannons at nose and wings (underside), ball turret with two weapons, two missile racks.
  - MOTH: two cannons, three salvage heads, missile turret on top.
  - Wolf: two cannons below the hull, two missile racks.
  - Guardian: two S5 cannons, four missile racks (two on top, two below).
- **Built-in missile racks** (F8C, Wolf, missile turret of the MOTH): according to the game data the rack itself cannot be swapped, the missiles in it can. Such racks now appear as a card marked “fixed”; the selection only shows the built-in rack, you choose the missiles in the card below.

## [1.7.0] – 2026-11-25

### Added
- **Components: mining and salvage tools.** Mining lasers (MOLE), salvage heads (Vulture) and tractor beams (Hull B) can be swapped like weapons, with price, dealer and difference from the standard part.
  - Mining lasers: laser power and range on the card; in the selection also the effect on resistance, instability and optimal window (in %, sign as in the game data). The module slots (1–3 depending on the laser) are a sub-card below; one choice applies to all slots of the laser.
  - Mining modules: change in laser power, resistance, for active modules charges and duration.
  - Tractor beams: pull, range and full-force distance. Salvage heads: range; their scraper modules are not swappable according to the game data and are not offered.
  - The tools' power draw counts in the power balance.
- Hull B: mounting points of the two tractor beams as marked by the author.

## [1.6.0] – 2026-11-25

### Added
- **Components: Drake Vulture and Argo MOLE.** Their own top views from our own screenshots, mounting points marked by the author: Vulture with two S1 cannons at the cockpit, MOLE with two S2 cannons at the front on top. The salvage heads of the Vulture and the three mining lasers of the MOLE are marked but only enter the tab with the extension for mining and salvage; until then both ships show cannons, shields, coolers, power plant, quantum drive and radar.
- **Components: Drake Clipper.** Its own top view from our own screenshot – as a full outline because the ship is asymmetrical: 3 racks on the left, 5 on the right (game data and game agree). All 12 weapon slots marked by the author, all on the underside: two S3 cannons at the nose, two on the wings, eight S3 racks (missiles or bombs). The data does not say which rack is on the inside; they are counted from the inside out on each side.

### Changed
- Wide ships (top view wider than tall, for example the Clipper) get a wider middle column in the components tab (up to 640 instead of 430 px) so that the top view stays readable.

## [1.5.0] – 2026-11-25

### Added
- **Components: MISC Hull B.** Its own top view from our own screenshot; mounting points of the weapons marked by the author: two S3 cannons at the chin (underside), remote turret with two S3 weapons on top, missile rack S6 (8 × Thunderbolt III) below the nose; shields, coolers, power plant, quantum drive and radar in the hull. The two tractor beams are not part of the tab yet.

### Fixed
- Shared fleet: ships the wiki lists with their manufacturer (“MISC Hull B”) now get their UEX ID through the full UEX name – previously the match was missing, and the Hull B would not have reached the cargo ledger.

## [1.4.0] – 2026-11-24

### Added
- **Components: “My ships …”.** A dialog puts your fleet together: models (grouped by manufacturer, with search) with **+ Add**, also more than once – for example two F7C Hornet Mk II. Every ship has its own loadout and a name you can change; equal models without a name are numbered (“Hornet Mk II #2”). Only the ships of your fleet are at the top as buttons to switch between. That keeps the bar tidy as all ships are added bit by bit. Without a selection the tab shows a hint with the button **Choose ships**.
- **Shared fleet with the trade planner's cargo ledger** (new `flotte.py`, byte-identical in both repositories): a ship you add, rename or remove here or in the ledger is there in the other tool too – online, because both pages are on jaegerfeld.github.io; offline copies each have storage of their own. Ships without a top view (for example freighters from the ledger) are listed in the dialog with the note “not in the component planner yet”. A ship with cargo on board cannot be removed here.
- **Fleet and loadouts are saved in the browser** (per ship, localStorage), as is the ship shown last. Nothing goes to a server. Removing a ship with a loadout of its own asks first.
- **Weapons: alpha damage and range** on every weapon card (next to damage/s), alpha also in the selection list and as the sum **Total alpha damage** above the top view.

### Changed
- A loadout link still takes precedence: it shows its ship even if it is not one of yours (dashed button). **+ add to my ships** creates it as a new ship with the loadout from the link; nothing is saved before that, so a link does not overwrite a loadout of your own.

## [1.3.1] – 2026-11-22

### Fixed
- Budget: a decimal number without an abbreviation was read wrongly (`2.5` as 25). Now a dot or comma before exactly three digits separates thousands (`2.500.000`, `2,500,000`), otherwise it is a decimal separator. Unreadable entries (for example `2.5.1`) count as no budget, as before.

## [1.3.0] – 2026-11-21

### Added
- **“Manual + how-to” button in the header** (before “What's new?”): opens a dialog with tabs – quick guide, step-by-step tutorials and questions – in German and English; it follows the language setting even while it is open. The texts are in `ANLEITUNG.md` and `MANUAL.md` and are baked into the page like the changelog, so they also work in the offline copy.
- Shared header kit 4 (`kopfzeile.py`, byte-identical in all five tools); the small Markdown reader now also knows numbered lists.

## [1.2.1] – 2026-11-16

### Fixed
- **Component selection:** on wide screens (from 1280 px, for example Full HD) the bar on the right no longer covers the right-hand column of cards but pushes the page aside. You can now also close it with the × at the top right, a second click on the same card, a click next to the bar or Esc.

## [1.2.0] – 2026-11-16

### Added
- **“Components” tab (preview):** swap components of single ships, for now F7C Hornet Mk II and Guardian MX. In the middle a stylised top view of our own, around it cards with lines to the mounting point. The selection only shows parts that fit the slot, by default only those you can buy in the game.
- **Turret weapons and missiles:** below every turret and missile rack a sub-card, for example “12 × missile S2”; one choice applies to all equal slots in it.
- **Totals:** shield HP, weapon damage/s, missile damage, cooling and a simplified power balance, each with the difference from the factory state.
- **Shopping list:** cheapest dealer with star system, all dealers with price and date of the price to fold out. The loadout is in the link and can be shared.

## [1.1.0] – 2026-11-10

### Added
- **“Show rentals” switch:** adds daily rents and rental stations to both views and “Rent/day” to the sorting. Switched off, everything stays as before.
- **Wish list:** ships can also be marked for renting. Purchase total and rent per day are shown separately, the remaining budget includes one day of rent.

## [1.0.0] – 2026-11-10

### Added
- **“By ship” view:** all ships and vehicles you can buy in the game with the cheapest location and the prices at the other locations, sortable by name, manufacturer, price, location, cargo, crew and length.
- **“By location” view:** offers grouped by system and location, with a price comparison to the cheapest place.
- **Filters** for search, system, location, role, budget, manufacturer, kind and minimum cargo.
- **Wish list** with a choice of where to buy each ship, purchase stops, total and remaining budget.
- Bilingual (DE/EN), runs offline, data from UEX.
