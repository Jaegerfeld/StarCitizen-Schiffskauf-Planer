# SC Ship Purchase Planner – Manual

## Quick guide

The planner shows you where each ship sold in game is cheapest and what is sold at a location. You collect your picks on a wishlist with a budget.

### Areas

- **By ship:** every ship and vehicle once, with the cheapest location within your filters and the prices elsewhere (**Also:**).
- **By location:** all offers, grouped by star system and location. The **Comparison** column shows **cheapest**, **only here** or the surcharge in percent.
- **Components:** swap a ship's shields, power plants, coolers, quantum drive, radar, weapons, turrets and missiles, plus mining lasers with their modules, salvage heads with their scraper modules and tractor beams, plus flight blades; the ship's specifications are shown at the top. This is a preview, currently with the **Aegis Avenger Stalker**, **Aegis Avenger Titan**, **Aegis Avenger Titan Renegade**, **Aegis Avenger Warlock**, **Aegis Reclaimer**, **Aegis Reclaimer Teach's Special**, **Aegis Vanguard Harbinger**, **Aegis Vanguard Hoplite**, **Aegis Vanguard Sentinel**, **Aegis Vanguard Warden**, **Anvil Arrow**, **Anvil Asgard**, **Anvil C8 Pisces**, **Anvil C8R Pisces Rescue**, **Anvil C8X Pisces Expedition**, **Anvil F7C Hornet Mk II**, **Anvil F7C-M Super Hornet Mk II**, **Anvil F7C-R Hornet Tracker Mk II**, **Anvil F7C-S Hornet Ghost Mk II**, **Anvil F8C Lightning**, **Anvil F8C Lightning Executive Edition**, **Argo MOLE**, **Argo MOLE Teach's Special**, **Argo MOTH**, **Consolidated Outland Nomad**, **Consolidated Outland Nomad Teach's Special**, **Crusader Mercury Star Runner**, **Drake Clipper**, **Drake Corsair**, **Drake Cutlass Red**, **Drake Vulture**, **Drake Vulture Teach's Special**, **Kruger L-21 Wolf**, **Kruger L-22 Alpha Wolf**, **Mirai Guardian**, **Mirai Guardian MX**, **Mirai Guardian QI**, **MISC Freelancer**, **MISC Freelancer DUR**, **MISC Freelancer MIS**, **MISC Hull B**, **MISC Prospector**, **MISC Starfarer**, **MISC Starfarer Teach's Special**, **MISC Starfarer Gemini**, **RSI Perseus** and **Vanduul Scythe**. The **Origin M60** is prepared and appears as soon as the Star Citizen Wiki lists its slots.
- **Wishlist:** to the right of the list. Here you choose the buying location per ship and see **Buying stops**, **Total** and your budget.
- On narrow screens, use **Ships** and **Wishlist** at the top to switch between the list and the wishlist.

### Frequent actions

- Filter at the top: **Search**, **System**, **Location**, **Role** and **Max. budget (aUEC)**.
- Open **More filters** for **Manufacturer**, **Type** and **Min. cargo (SCU)**.
- A small **UEX: …** below the cargo means UEX differs from the game data. The large number is the game-data value, confirmed by FleetYards.
- Sort with **Sort by** and the button next to it (**↑ Ascending** / **↓ Descending**). Clicking a column header also sorts, a second click reverses the order.
- **Show rentals** adds daily rental prices and rental stations.
- **Reset filters** clears all filters. View and sort order stay.
- In the header: **DE** / **EN** for the language, **Light / Dark** for the colours, **What’s new?** for the changes. Until you choose one, the page follows your browser's language.

### Data and storage

- Prices, locations and vehicle data come from [UEX](https://uexcorp.space). These are community reports. Check the price in game before buying.
- Component data comes from the [Star Citizen Wiki API](https://api.star-citizen.wiki), the component prices from UEX.
- The data line in the header shows the number of vehicles and locations, the game version, the period of the price reports and the build time.
- **Load latest build (GitHub)** fetches the data that is rebuilt every day. You need an internet connection for this.
- Your browser stores locally (localStorage): language, colour scheme, filters, wishlist and the most recently loaded data. None of it is sent to a server.
- In the **Components** tab the browser also stores your fleet and the loadout per ship. Online it shares the fleet with the cargo ledger of the Trade Planner: one ship, one name, in both tools. To take it along or share it, use the link.
- Offline: download `SC_Schiffskauf_Planer.html` from the [repository](https://github.com/Jaegerfeld/StarCitizen-Schiffskauf-Planer) and open the file with a double-click. **Load latest build (GitHub)** also works there when you are online.

## Tutorial: Buy a ship

Goal: you pick two ships, set a budget and find out where to buy them for the lowest price.

1. Open the **By ship** tab.
2. Enter your money in **Max. budget (aUEC)**, for example `5m` or `2,500,000`. The list now only shows offers up to this price. The wishlist uses the same amount.
3. Choose a job under **Role**, for example **Cargo**.
4. Set **Sort by** to **Price**. The cheapest ship is at the top.
5. Click **Save** on a ship. The button then shows **Saved ✓**. The ship is now on the **Wishlist**, at the cheapest location within your filters.
6. Save a second ship the same way.
7. Look at the **Wishlist**. The ships are grouped by buying stop. At the bottom you see **Buying stops**, **Total**, **Budget** and **Left over** or **Short by**.
8. To buy somewhere else, choose the place in the selection box under the ship. Each entry shows place and price.
9. If you buy at more than one place and one location sells all your ships, a hint with the extra cost appears. **Buy everything there** sets all ships to that location.
10. If you changed places by hand, **Set all to cheapest location** puts everything back on the lowest price.
11. Switch to **By location** and set **System** to your star system. There you see what each location sells. **Save** in this view fixes the ship to exactly that location.

### Tips

- The budget accepts `750k`, `5m`, `2.5m`, `2,500,000` and `2.500.000`. Decimals need a suffix: `2.5` on its own means 2.5 aUEC.
- When you change **System**, **Location** goes back to **All locations**.
- With **Show rentals** you can also save a ship for renting: choose an entry starting with **Rental:** on the wishlist. **Purchase total** and **Rent per day** are then shown separately, and the remaining budget includes one day of rent.
- In **By location** you can collapse single locations.
- **Clear list** deletes the whole wishlist after asking you.

## Tutorial: Components

Goal: you fit a different shield to the Hornet Mk II and find out where to buy it.

1. Open the **Components** tab. Filters, list and wishlist are hidden here.
2. Click **Ships …** (the first time **Choose ships**). Under **All ships** you find a ship with **Search**, the **Manufacturer** and **Use** filters and **Sort by** (manufacturer, name, size, use).
   - **View** opens the ship for a try without adding it to your fleet. It appears at the top dashed, marked "preview". You can fit it; **+ add to my ships** takes it over any time, loadout included, **Close preview** discards it. There is only one preview at a time, and it survives a reload.
   - **+ Fleet** adds the ship to your fleet right away, for example the **Anvil F7C Hornet Mk II**. Your ships appear at the top as buttons; use them to switch. If you own a model twice, add it twice: every ship has its own loadout, and under **Your fleet** you can give it a name. At the top left you see a picture of the shown ship (own screenshot).
3. In the middle you see a top view. Around it are cards for each slot, with type, size (`S1`, `S2` …) and the fitted part. Lines lead to the mounting point.
4. Click a card of type **Shield**. A selection opens on the right with all parts that fit this slot.
5. Each row shows name, price, shop and the values. The numbers with + or - are the difference to the stock part. The tags **Stock** and **fitted** show what comes from the factory and what is fitted right now.
6. Click a part to fit it. The card then shows **changed**.
7. Close the selection with **Close**, the × at the top right, Esc, a second click on the same card or a click next to it.
8. Check the totals above the top view: **Total shield HP**, **Weapon damage/s**, **Total alpha damage**, **Total missile damage**, **Cooling** and the power balance (output / draw). Arrows show the difference to the stock loadout. **⚠ too little** means the power plant delivers less than the parts need.
9. Scroll to the **Shopping list**. Above it choose **Lowest price** or **Fewest places**: the first names the cheapest shop for each swapped part, the second puts the parts on as few places as possible and groups the list by place. Below the list you see what the other choice would mean in places and aUEC. **I have it** takes a part off the list when you do not need to buy it; it stays fitted and then sits under **Already owned**, from where **Buy after all** brings it back. **all … shops** expands all shops with price and date of the price report.
10. The browser remembers your loadout by itself. To share it or use another device, click **Copy link to this loadout**.

### Tips

- Below each turret and missile rack there is a sub-card, for example for the missiles. A choice there applies to all identical mounts inside. To mix, click **Choose the mounts one by one** in the selection; each mount then gets its own card. **This part for all mounts** makes them equal again.
- Some mounts take several sizes, for example the nose turret of the Hornet Mk II (`S2–3`). The selection then shows the parts of all fitting sizes; each row names the size of the part.
- Mining and salvage modules always have one card per mount, because they are often mixed.
- If you fit a different turret or missile rack, the choice of weapons or missiles inside it is reset.
- At first the selection shows only parts you can buy in game. Untick **Only show parts buyable in game** to also see loot, crafting and stock parts of other variants.
- **Sort by** orders the selection by a value (default: the main value, e.g. cooling), by grade, class, price or name. The button next to it reverses the order. The planner remembers the choice per component type.
- **Crafted parts:** with **Calculate with quality** you set the quality the list calculates with. 500 is normal, as bought. Pick 900, for example, and every row shows the values of a part crafted with Q 900; a click fits it like that. **own value** takes any number from 1 to 1000. Parts without a suitable blueprint keep their normal values, the row says so.
- **Quality levels** below a part shows all levels, the material per slot and what it does. For power plants the power only changes at thresholds; between them, better material gains nothing there.
- Planned parts of another quality are not on the shopping list but below it under **To craft yourself**. If you already have the part, click **I have it**. What you entered in the inventory with its quality counts as owned.
- **Your crafted parts:** enter them in the Trade Planner under **Cargo ledger → Inventory** with **🛠 Crafted**. They then appear at the top of the selection here, with storage place and values. A click assigns the piece to the slot. If it already sits elsewhere, the planner asks before moving it; the stock part goes back into the old slot. This only changes your plan: in the game you refit it yourself.
- **Calculate with quality** assumes the same quality in every material slot; your own parts calculate with their quality per slot. Where two slots raise the same value, their changes add up. This has been verified in the game with a shield; we assume the same for the other parts.
- **Restore stock part** resets one slot, **Reset all to stock** the whole ship.
- At the very top are the ship's specifications: dimensions, mass, cargo, doors and hatches, speed, acceleration and turn rates. Hover over the ship name to see its description; the **i** button next to it expands it.
- **Parts from your inventory:** If you keep the inventory of the cargo ledger in the Trade Planner (or the cockpit), this planner knows it in the same browser. Your own parts come first in the choice, with count and place. The shopping list subtracts them piece by piece: with one shield in storage and two planned, one is left to buy. What you own is listed below. Once a part is built in, click **Is fitted**; it then keeps counting as owned, even when it has left the storage.
- The card **Livery** in the bar below the top view offers all liveries that fit the ship according to the game data. Most have no known in-game price (mostly real money).
- Below the top view is the **Livery and blades** bar. The flight blade sets speed and agility. If you pick another one (PHB: more agile, TSB: faster), speed and turn rates at the top change, with an arrow for the difference to the stock blade. If a ship has no other blade yet or the blade is built in, the selection says so.
- The power balance is simplified: all consumers except the quantum drive run at once, without the weapon power pool.
- The top view is an own, stylised drawing and not to scale.

## FAQ

### Why is a ship missing?

- The list only shows ships that at least one location in the live game sells. Ships you can only rent are not listed.
- Check your filters. **Reset filters** shows everything again.

### Are the prices correct?

- The prices are community reports on UEX and can lag behind the game. Check the price in game before buying.

### What happens to my wishlist after an update?

- The wishlist stays in your browser. If a ship is no longer sold, it is removed. If your chosen place no longer sells it, the entry switches to the cheapest location.

### I don't see my data on another device.

- Wishlist, filters, your ships and loadouts live only in the browser where you created them. You take a loadout from **Components** with you as a link.

### What does "Load latest build (GitHub)" do?

- The button loads the data of the last daily build. If that fails, the built-in data stays active. The browser also uses loaded data the next time you open the page, as long as it is newer than the built-in data.
