# =============================================================================
# Autor:          Robert Seebauer
# Repository:     https://github.com/Jaegerfeld/StarCitizen-Schiffskauf-Planer
# KI-Unterstützung: Erstellt mit Unterstützung von Claude (Anthropic)
# Erstellt:       16.11.2026
# Geändert:       30.12.2026
# Lizenz:         BSD-3-Clause (siehe LICENSE)
#
# Fachliche Funktion:
#   Daten für den Reiter „Komponenten“: Steckplätze der Schiffe aus
#   komponenten_schiffe.py, alle passenden Komponenten (Typ und Größe) mit
#   wenigen Kennwerten und allen UEX-Kauforten. Quelle ist die Star-Citizen-
#   Wiki-API (Spieldaten des Live-Patches). Antwortet sie nicht, nimmt der Bau
#   dieselben Spieldaten aus dem Archiv dahinter (archiv.py, scunpacked-data),
#   erst danach den alten Zwischenspeicher. Kaufpreise und Läden holt er direkt
#   von UEX (items_prices_all, terminals); fällt UEX aus, die der Wiki-API.
#   Bewusst schlank gegenüber erkul: höchstens drei Kennwerte je Teil, Unter-
#   plätze in Türmen und Raketenracks je Art und Größe zusammengefasst.
#   Energiebilanz und Kennwerte aus dem Energienetz (resource_network), nicht
#   aus dem Feld coolant_segment_generation, das für alle Kühler gleich ist.
# =============================================================================
"""Component data for the "Komponenten" tab, built from the Star Citizen Wiki API.

``build()`` returns one JSON-ready dict for all ships in ``komponenten_schiffe.SHIPS``.
The catalog is shared across ships and keyed ``<Type>_<size>``; turret and module mounts
listed in a ship's ``extra`` get their own key ``<slug>:<port>``.
"""
from __future__ import annotations

import base64
import json
import pathlib
import time
import urllib.parse
import urllib.request

import archiv
from komponenten_schiffe import SHIPS

HERE = pathlib.Path(__file__).resolve().parent
#: Wiki API base; the API rejects requests without a User-Agent.
API = "https://api.star-citizen.wiki/api"
UA = {"User-Agent": "sc-tools-schiffskauf-planer (github.com/Jaegerfeld)"}
#: Ship pictures (cropped own side screenshots, see schiffsbilder.py in the author's working folder).
PICS = HERE / "bilder" / "komponenten"
SPECIAL = HERE / "sonderfassungen.json"
#: Effect of material quality on crafted parts, from the game data; built in the Bauplan-Planer repo
#: (werkzeuge/spieldaten/qualitaet_bauen.py) and copied here with every patch.
QUALITY = HERE / "qualitaet_spiel.json"
#: Local cache (gitignored): every API answer, read by ``--cache`` builds and when API and archive are down.
CACHE = HERE / "kp_cache"
#: Slug -> (class name, Wiki name) of every ship, for the archive fallback (CI has no cache to look them up).
ARCHIVE_SHIPS: dict = json.loads((HERE / "archiv_schiffe.json").read_text(encoding="utf-8"))
#: UEX API (item prices and terminals, the same data the Wiki API imports).
UEX = "https://api.uexcorp.space/2.0"

#: Component types and their card labels (DE, EN).
TYPES = {
    "WeaponGun": ("Waffe", "Weapon"),
    "MissileLauncher": ("Raketen", "Missiles"),
    "Shield": ("Schild", "Shield"),
    "PowerPlant": ("Kraftwerk", "Power plant"),
    "Cooler": ("Kühler", "Cooler"),
    "QuantumDrive": ("Quantum-Antrieb", "Quantum drive"),
    "Radar": ("Radar", "Radar"),
    "Turret": ("Turm", "Turret"),
    "Mount": ("Turm/Modul", "Turret/module"),
    "Missile": ("Rakete", "Missile"),
    "WeaponMining": ("Bergbaulaser", "Mining laser"),
    "SalvageHead": ("Bergungskopf", "Salvage head"),
    "TractorBeam": ("Traktorstrahl", "Tractor beam"),
    "MiningModifier": ("Bergbaumodul", "Mining module"),
    "SalvageModifier": ("Bergungsmodul", "Salvage module"),
    "FlightController": ("Flight Blade", "Flight blade"),
    "Paints": ("Lackierung", "Livery"),
}
#: Blade types: plug-in modules without a place on the hull. Each sits in its own port and fits
#: only the ships whose port asks for its tag (``required_tags``). They get a card in the blade
#: bar below the top view, without a line. A new kind of blade (AI, turret, scanning …) needs an
#: entry here and in TYPES, plus its key values in stats().
BLADES = {"FlightController"}
#: Types whose parts may be bound to one ship: such a part and its port name each other's tag
#: (``required_tags``), so it is offered only there. See fits().
BOUND = {"MissileLauncher"}
#: Types that slots() detects on its own; the others only via ``extra`` or as sub-mounts.
AUTO = {"WeaponGun", "MissileLauncher", "Shield", "PowerPlant", "Cooler", "QuantumDrive", "Radar",
        "WeaponMining", "SalvageHead", "TractorBeam"}
#: Parts that only carry an internal name in the game data.
NAMES = {"afe85dfc-155c-40f0-87f5-8c26cc41fc37": "Rotodome (Hornet Tracker Mk II)",
         "4455fed7-094e-4844-a97e-f2f890e2369f": "Perseus Torpedo Rack (L)",
         "6c32193d-15e0-486f-a833-1db0b1f93d05": "Perseus Torpedo Rack (R)"}
#: Short labels for the missile seeker types.
SEEK = {"Infrared": "IR", "Electromagnetic": "EM", "CrossSection": "CS"}


#: Set after the first failed request of a build: the API is down, so the rest is read from the cache.
API_DOWN: Exception | None = None
#: Cache files read in place of the API during this build (for the summary in ``build``).
STALE: list[pathlib.Path] = []
#: Requests of this build answered by the API and by the archive.
COUNT = {"api": 0, "archiv": 0}
#: UEX purchase offers by item UUID (``uuid``) and, for rows without one, by item name (``name``); None if UEX failed.
UEX_SHOPS: dict | None = None


def get(path: str, name: str, use_cache: bool) -> dict:
    """Fetch one API resource, optionally from the local cache (valid one day).

    Every successful answer is kept in ``CACHE``. If the API cannot be reached or answers
    with something that is not JSON, the archive behind it answers (:mod:`archiv`); if that
    fails too, the last kept answer is used, however old. Archive answers are never cached.

    Args:
        path: Path below ``API`` including the query string.
        name: Cache file name without extension.
        use_cache: Read a cached copy if it is younger than one day.

    Returns:
        The decoded JSON response.

    Raises:
        OSError, ValueError: If API and archive fail and there is no kept answer for this request.
    """
    global API_DOWN
    f = CACHE / f"{name.replace(':', '_')}.json"
    if use_cache and f.exists() and time.time() - f.stat().st_mtime < 86400:
        return json.loads(f.read_text(encoding="utf-8"))
    try:
        if API_DOWN:
            raise API_DOWN
        req = urllib.request.Request(f"{API}/{path}", headers=UA)
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.load(r)
    except (OSError, ValueError) as e:
        if API_DOWN is None:
            API_DOWN = e
            print(f"  Warnung: Wiki-API nicht erreichbar ({e}), weiche auf das Archiv scunpacked-data aus.")
        try:
            data = archiv.answer(path, ARCHIVE_SHIPS)
            COUNT["archiv"] += 1
            return data
        except (OSError, ValueError, KeyError) as a:
            print(f"  Warnung: Archiv liefert {path} nicht ({a!r}), nehme den letzten Zwischenspeicher.")
        if not f.exists():
            raise
        STALE.append(f)
        return json.loads(f.read_text(encoding="utf-8"))
    COUNT["api"] += 1
    CACHE.mkdir(exist_ok=True)
    f.write_text(json.dumps(data), encoding="utf-8")
    return data


def ptypes(p: dict) -> set:
    """Compatible item types of a port."""
    return {(x.get("type") if isinstance(x, dict) else x) for x in (p.get("compatible_types") or [])}


def side_of(port: str) -> str:
    """L, R or C from the port name (the data names left and right ports explicitly)."""
    p = port.lower()
    return "L" if "left" in p else "R" if "right" in p else "C"


def subgroups(ports: list | None) -> dict:
    """Sub-mounts of a turret or rack, grouped by kind and size.

    One choice in the page applies to all ``n`` mounts of a group until the player splits it;
    mining modules are always shown one by one (both in komponenten_seite.py). Salvage modules are the exception: a salvage head
    usually carries two different ones (e.g. Cinch and Abrade), so each port is a group of
    its own (``SalvageModifier_1_1``, ``_1_2``) that shares the catalog ``cat``.

    Args:
        ports: Ports of the turret or rack (item data or vehicle data).

    Returns:
        ``{"WeaponGun_3": {"k", "type", "size", "n", "def", "cat"}}``; ``def`` is the
        fitted part if the data names one (only vehicle data does).
    """
    groups: dict = {}
    nsal = 0
    for p in ports or []:
        ts, size = ptypes(p), (p.get("sizes") or {}).get("max")
        smin = (p.get("sizes") or {}).get("min")
        typ = next((x for x in ("WeaponGun", "Missile", "MiningModifier", "SalvageModifier") if x in ts), None)
        if not typ or not size:
            continue
        k = f"{typ}_{size}"
        if typ == "SalvageModifier":
            nsal += 1
            k = f"{k}_{nsal}"
        g = groups.setdefault(k, {"k": k, "type": typ, "size": size, "n": 0, "def": None,
                                  "cat": f"{typ}_{size}"})
        if smin and smin < size:
            g["min"] = smin
        g["n"] += 1
        e = p.get("equipped_item") or {}
        if e.get("type") == typ and not g["def"]:
            g["def"] = e.get("uuid")
    return groups


def slots(vehicle: dict, show_fixed: bool = False) -> list[dict]:
    """Editable slots of the AUTO types, weapons inside gimbals included.

    Swappable gimbals or turrets themselves get no card; the weapon inside does.

    Args:
        vehicle: Vehicle record of the Wiki API.
        show_fixed: Also give built-in guns (not editable, but fitted) a card marked
            ``fixed``, e.g. the Perseus' S8 cannons and point defence.

    Returns:
        Slot dicts with id, port, type, size, side, default part and sub-mount defaults.
    """
    out, roots = [], []

    def walk(ports: list, parent: str | None = None, root: str | None = None) -> None:
        for p in ports:
            t = set() if "Turret" in ptypes(p) else ptypes(p) & AUTO
            # A rack that is built in (not editable) but whose missiles can be swapped gets a card
            # as well; the page then offers only the stock rack and the missiles inside.
            fixed = ("MissileLauncher" in t and not p.get("editable")
                     and any("Missile" in ptypes(c) and c.get("editable") for c in p.get("ports") or []))
            fixed = fixed or (show_fixed and "WeaponGun" in t and not p.get("editable")
                              and bool((p.get("equipped_item") or {}).get("uuid")))
            if t and (p.get("editable") or fixed) and (p.get("sizes") or {}).get("max"):
                # A port may accept several types (the Pisces' racks: MissileLauncher and WeaponGun);
                # the fitted part decides, else the first type in TYPES order.
                fit = (p.get("equipped_item") or {}).get("type")
                typ = fit if fit in t else sorted(t, key=list(TYPES).index)[0]
                port = parent or p["name"]
                tags = [x.lower() for x in p.get("required_tags") or []]
                out.append({"id": f"{parent}/{p['name']}" if parent else p["name"], "port": port,
                            "type": typ, "size": p["sizes"]["max"], "side": side_of(port),
                            "default": (p.get("equipped_item") or {}).get("uuid"),
                            "subdef": {k: g["def"] for k, g in subgroups(p.get("ports")).items()
                                       if g["def"]},
                            **({"min": p["sizes"]["min"]} if not fixed and p["sizes"].get("min")
                               and p["sizes"]["min"] < p["sizes"]["max"] else {}),
                            **({"tags": tags} if typ in BOUND and not fixed and tags else {}),
                            **({"fixed": True} if fixed else {})})
                roots.append(root or p["name"])
            walk(p.get("ports") or [], p["name"], root or p["name"])

    walk(vehicle["ports"])
    # Equal turrets (e.g. the Perseus' top and bottom turret) repeat their inner port names. Such
    # ids get the top-level port in front, and that port becomes the mount position; ids without
    # a clash stay as they are, so stored loadouts of the other ships keep working.
    ids = [s["id"] for s in out]
    for s, root in zip(out, roots, strict=True):
        if ids.count(s["id"]) > 1:
            s["id"], s["side"], s["port"] = f"{root}/{s['id']}", side_of(s["port"]), root
    return out


def built_in_power(vehicle: dict) -> dict | None:
    """Name and output of the power plant of a ship whose only plant is built in (Aegis Reclaimer).

    It gets no card, because nothing else fits, but counts in the power balance. Ships with a
    swappable plant next to a built-in one (Starfarer) are left out: the game does not simply
    add the two (data: 23 and 24 segments fitted, 30 generated).
    """
    plants = [p for p in vehicle["ports"] if "PowerPlant" in ptypes(p) and p.get("equipped_item")]
    if len(plants) != 1 or plants[0].get("editable"):
        return None
    it = plants[0]["equipped_item"]
    gen = ((it.get("resource_network") or {}).get("generation") or {}).get("power")
    return {"name": it.get("name") or "", "power": gen} if gen else None


def _net(it: dict) -> tuple[float | None, float | None, dict]:
    """Power draw, generated amount and signature in the item's first (online) state."""
    st = ((it.get("resource_network") or {}).get("states") or [{}])[0]
    use = gen = None
    for d in st.get("deltas") or []:
        if d.get("type") in ("Consumption", "Conversion") and d.get("resource") == "Power":
            use = d.get("rate")
        if d.get("type") == "Generation" and d.get("resource") == "Power":
            gen = d.get("rate")
        if d.get("type") == "Conversion" and d.get("generated_rate") is not None:
            gen = d.get("generated_rate")
    return use, gen, st.get("signature") or {}


def _mounts_text(it: dict) -> str | None:
    """Weapon and rack mounts of a turret as text, e.g. ``2 × S3 + 1 × Rack S4``."""
    ports = it.get("ports") or []
    guns = [(p.get("sizes") or {}).get("max") for p in ports if "WeaponGun" in ptypes(p)]
    racks = [(p.get("sizes") or {}).get("max") for p in ports if "MissileLauncher" in ptypes(p)]
    parts = [f"{len(guns)} × S{max(guns)}"] if guns else []
    if racks:
        parts.append(f"{len(racks)} × Rack S{max(racks)}")
    return " + ".join(parts) or None


def _weapon(it: dict, use: float | None) -> dict:
    """Damage per second, alpha damage (one shot), range and power draw of a gun.

    ``damages`` holds the damage of one projectile; scatter guns fire several pellets per shot
    (``pellets_per_shot`` of the first fire mode), so alpha and DPS count all of them.
    """
    w = it.get("vehicle_weapon") or {}
    pellets = ((w.get("modes") or [{}])[0] or {}).get("pellets_per_shot") or 1
    dmg = sum(d.get("damage") or 0 for d in (w.get("damages") or [])) * pellets or w.get("damage_per_shot") or 0
    rpm = w.get("rpm") or 0
    return {"dps": round(dmg * rpm / 60) if dmg and rpm else None,
            "alpha": round(dmg, 1) if dmg else None, "range": w.get("range"), "pwr": use}


def _rack(it: dict) -> dict:
    """Missile count and size of a rack."""
    sizes = [s for s in ((p.get("sizes") or {}).get("max") for p in it.get("ports") or []) if s]
    return {"missiles": f"{len(sizes)} × S{max(sizes)}" if sizes else None}


def _mining(it: dict, use: float | None) -> dict:
    """Laser power, range and the laser's effect on resistance, instability and charge window (percent)."""
    ml = it.get("mining_laser") or {}
    mods = {m.get("name"): m.get("value") for m in ml.get("modifiers") or []}
    return {"mpow": (ml.get("laser_power") or {}).get("max"), "range": (it.get("vehicle_weapon") or {}).get("range"),
            "resist": mods.get("resistance"), "inst": mods.get("laser_instability"),
            "win": mods.get("optimal_charge_window_size"), "pwr": use}


def _module(it: dict) -> dict:
    """Mining module: change of laser power (percent), resistance, and charges/duration of active ones."""
    mm = it.get("mining_modifier") or {}
    pm, mp = mm.get("power_modifier"), mm.get("modifier_map") or {}
    active = mm.get("type") == "Active"
    return {"mpm": round(pm * 100) if isinstance(pm, (int, float)) else None,
            "resist": mp.get("resistance") if isinstance(mp, dict) else None,
            "muses": mm.get("charges") if active else None, "mdur": mm.get("duration") if active else None}


def _salvage_mod(it: dict) -> dict:
    """Salvage module: speed, radius and extraction efficiency in percent of the bare head."""
    s = (it.get("weapon_modifier") or {}).get("salvage") or {}
    pct = lambda v: round(v * 100) if isinstance(v, (int, float)) else None  # noqa: E731
    return {"sspd": pct(s.get("salvage_speed_multiplier")), "srad": pct(s.get("radius_multiplier")),
            "seff": pct(s.get("extraction_efficiency"))}


def _blade(it: dict) -> dict:
    """Key values of a flight blade: speeds (m/s) and turn rates (°/s), plain and boosted."""
    fc = it.get("flight_controller") or {}
    return {"scm": fc.get("scm_speed"), "boost": fc.get("boost_speed_forward"), "nav": fc.get("max_speed"),
            "pitch": fc.get("pitch"), "yaw": fc.get("yaw"), "roll": fc.get("roll"),
            "pitchb": fc.get("pitch_boosted"), "yawb": fc.get("yaw_boosted"), "rollb": fc.get("roll_boosted")}


def _tractor(it: dict, use: float | None) -> dict:
    """Tractor beam: maximum pull force (N), range and full-strength distance (m)."""
    tb = it.get("tractor_beam") or {}
    rg = tb.get("range") or {}
    return {"tforce": (tb.get("force") or {}).get("max"), "range": rg.get("max"),
            "tfull": rg.get("full_strength_distance"), "pwr": use}


def stats(it: dict) -> dict:
    """At most three key values per type, always the same ones, plus power draw (pwr).

    Args:
        it: Item record of the Wiki API.

    Returns:
        Key values by short name (see STAT in the page).
    """
    t = it.get("type")
    use, gen, sig = _net(it)
    sh = it.get("shield") or {}
    jump = (it.get("quantum_drive") or {}).get("standard_jump") or {}
    mis = it.get("missile") or {}
    table = {
        "Cooler": lambda: {"cool": gen, "pwr": use, "ir": sig.get("ir")},
        "PowerPlant": lambda: {"power": gen, "em": sig.get("em"),
                               "dur": (it.get("durability") or {}).get("health")},
        "Shield": lambda: {"hp": sh.get("max_health"), "regen": sh.get("regen_rate"), "pwr": use},
        "QuantumDrive": lambda: {
            "qspeed": round(jump["drive_speed"] / 1e6, 1) if jump.get("drive_speed") else None,
            "spool": jump.get("spool_up_time"), "pwr": use},
        "WeaponGun": lambda: _weapon(it, use),
        "MissileLauncher": lambda: _rack(it),
        "Radar": lambda: {"pwr": use, "em": sig.get("em")},
        "Missile": lambda: {"mdmg": mis.get("damage_total"),
                            "seek": SEEK.get(mis.get("signal_type"), mis.get("signal_type")),
                            "mspeed": mis.get("speed")},
        "Turret": lambda: {"guns": _mounts_text(it)},
        "WeaponMining": lambda: _mining(it, use),
        "MiningModifier": lambda: _module(it),
        "SalvageModifier": lambda: _salvage_mod(it),
        "SalvageHead": lambda: {"range": (it.get("vehicle_weapon") or {}).get("range"), "pwr": use},
        "TractorBeam": lambda: _tractor(it, use),
        "FlightController": lambda: _blade(it),
    }
    return table[t]() if t in table else {}


def uex_load(use_cache: bool) -> dict | None:
    """Item purchase offers straight from UEX, by item UUID and by item name.

    UEX lists every price report with the terminal; the terminal gives the place (UEX
    ``displayname``) and the star system. Rows without an item UUID are kept by name, as the
    Wiki API matches them by name too.

    Args:
        use_cache: Read the cached copy if it is younger than one day.

    Returns:
        ``{"uuid": {uuid: [offer, ...]}, "name": {name: [...]}, "date": "YYYY-MM-DD"}``, or None
        if UEX cannot be reached and there is no cached copy (shops then come from the Wiki API).
    """
    f = CACHE / "uex_items_prices.json"
    try:
        if use_cache and f.exists() and time.time() - f.stat().st_mtime < 86400:
            raw = json.loads(f.read_text(encoding="utf-8"))
        else:
            raw = {}
            for ep in ("items_prices_all", "terminals"):
                req = urllib.request.Request(f"{UEX}/{ep}", headers=UA)
                with urllib.request.urlopen(req, timeout=120) as r:
                    raw[ep] = json.load(r)["data"]
            if len(raw["items_prices_all"]) < 1000 or not raw["terminals"]:
                raise ValueError("UEX: zu wenige Preise oder keine Terminals")
            CACHE.mkdir(exist_ok=True)
            f.write_text(json.dumps(raw), encoding="utf-8")
    except (OSError, ValueError, KeyError) as e:
        if not f.exists():
            print(f"  Warnung: UEX-Preise nicht erreichbar ({e!r}), nehme die Preise der Wiki-API.")
            return None
        print(f"  Warnung: UEX-Preise nicht erreichbar ({e!r}), nehme den letzten Zwischenspeicher.")
        raw = json.loads(f.read_text(encoding="utf-8"))
    term = {t["id"]: t for t in raw["terminals"]}
    out: dict = {"uuid": {}, "name": {}}
    newest = 0
    for p in raw["items_prices_all"]:
        t = term.get(p.get("id_terminal")) or {}
        name, price = t.get("name") or p.get("terminal_name"), p.get("price_buy") or 0
        if not (price > 0 and name):
            continue
        when = p.get("date_modified") or 0
        newest = max(newest, when)
        offer = {"price": price, "shop": name, "place": t.get("displayname") or name.rsplit(" - ", 1)[-1],
                 "sys": t.get("star_system_name"), "date": time.strftime("%Y-%m-%d", time.gmtime(when)) if when else ""}
        uid = (p.get("item_uuid") or "").lower()
        key, val = ("uuid", uid) if uid else ("name", p.get("item_name") or "")
        out[key].setdefault(val, []).append(offer)
    out["date"] = time.strftime("%Y-%m-%d", time.gmtime(newest)) if newest else None
    return out


def _cheapest(offers) -> list[dict]:
    """One offer per shop (its lowest price), cheapest first (ties alphabetical)."""
    out: dict[str, dict] = {}
    for o in offers:
        if o["shop"] not in out or o["price"] < out[o["shop"]]["price"]:
            out[o["shop"]] = o
    return sorted(out.values(), key=lambda s: (s["price"], s["shop"]))


def shops(it: dict) -> list[dict]:
    """All UEX purchase offers of an item, cheapest first (ties alphabetical).

    Straight from UEX (:func:`uex_load`) when that worked in this build, otherwise from the
    ``uex_prices`` the Wiki API attaches to its item records.

    Args:
        it: Item record of the Wiki API or the archive.

    Returns:
        Offers with price, shop, place of the shop (station, city or outpost), star system
        and date of the last price report.
    """
    if UEX_SHOPS is not None:
        offers = UEX_SHOPS["uuid"].get((it.get("uuid") or "").lower()) or UEX_SHOPS["name"].get(it.get("name") or "")
        return _cheapest(offers or [])
    offers = []
    for p in (it.get("uex_prices") or {}).get("purchase") or []:
        loc = p.get("starmap_location") or {}
        name = p.get("terminal_name")
        if (p.get("price_buy") or 0) > 0 and name:
            offers.append({"price": p["price_buy"], "shop": name, "place": loc.get("name") or name.rsplit(" - ", 1)[-1],
                           "sys": loc.get("star_system_name"), "date": (p.get("date_updated") or "")[:10]})
    return _cheapest(offers)


def entry(it: dict) -> dict:
    """Compact catalog entry of an item as used by the page."""
    man = it.get("manufacturer")
    sh = shops(it)
    # "k" is the class name of the game: the inventory of the cargo ledger names its items by it.
    return {"uuid": it["uuid"], "k": it.get("class_name") or "", "size": it.get("size"), "name": NAMES.get(it["uuid"], it["name"]),
            "grade": it.get("grade"), "cls": it.get("class"),
            "maker": man.get("name") if isinstance(man, dict) else man,
            "loot": bool(it.get("is_lootable")), "craft": bool(it.get("is_craftable")),
            "stats": stats(it), "buy": sh[0] if sh else None, "shops": sh,
            "sub": (list(subgroups(it.get("ports")).values())
                    if it.get("type") in ("Turret", "MissileLauncher", "WeaponMining", "SalvageHead") else [])}


def fits(it: dict, tags: list[str]) -> bool:
    """Whether a part of a BOUND type fits a port that asks for ``tags`` (lower case, may be empty).

    Both sides count: a rack made for one ship asks for that ship's tag (the Cyclone MT's MSD-322),
    and a port made for its own rack takes only racks that carry its tag (the Guardian MX).
    """
    own = {t.lower().lstrip("$") for t in it.get("tags") or []}
    need = {t.lower() for t in it.get("required_tags") or []}
    return need <= set(tags) and set(tags) <= own


def candidates(typ: str, size: int, use_cache: bool, tags: list[str] | None = None) -> list[dict]:
    """All items of one type and size (placeholders dropped), for BOUND types only those that fit ``tags``."""
    q = urllib.parse.urlencode({"filter[type]": typ, "filter[size]": size, "limit": 200})
    data = get(f"items?{q}", f"items_{typ}_{size}", use_cache)["data"]
    return [entry(it) for it in data
            if not (it.get("name", "").startswith("<=") or "PLACEHOLDER" in it.get("name", ""))
            and (typ not in BOUND or fits(it, tags or []))]


def add_sizes(s: dict, cat: dict, use_cache: bool) -> None:
    """Load the candidates of a slot or sub-mount for every size the port accepts.

    A port may take smaller parts as well (the Hornet's nose turret: S2 to S3). The page then
    reads several catalogs: ``cats`` names them, largest size first. Sizes without any part are
    left out, and ``min`` is only an input here (removed afterwards). So is ``tags``: a port that
    asks for a tag gets a catalog of its own (``cat``), with the parts bound to it.

    Args:
        s: Slot or sub-mount group with ``type``, ``size`` and perhaps ``min``; changed in place.
        cat: Catalog by ``<type>_<size>``; missing sizes are added.
        use_cache: Passed on to ``get``.
    """
    keys, tags = [], s.pop("tags", None) or []
    for size in range(s["size"], (s.pop("min", None) or s["size"]) - 1, -1):
        # The size stays the last part of the key, the page reads the smallest size from it.
        key = "_".join([s["type"], *tags, str(size)])
        if key not in cat:
            found = candidates(s["type"], size, use_cache, tags)
            if not found and size != s["size"]:
                continue
            cat[key] = found
        if cat[key] or size == s["size"]:
            keys.append(key)
    if len(keys) > 1:
        s["cats"] = keys
    elif tags:
        s["cat"] = keys[0]


def blade_slots(vehicle: dict) -> list[dict]:
    """Blade ports of a ship (see BLADES); the catalog key carries the tag the port asks for."""
    out = []

    def walk(ports: list) -> None:
        for p in ports or []:
            t = ptypes(p) & BLADES
            tags = p.get("required_tags") or p.get("port_tags") or []
            uuid = (p.get("equipped_item") or {}).get("uuid")
            if t and uuid:
                # Not editable (or no tag to match): the stock blade is built in, its card only informs.
                fixed = not (p.get("editable") and tags)
                typ = sorted(t)[0]
                out.append({"id": p["name"], "port": p["name"], "type": typ,
                            "size": (p.get("sizes") or {}).get("max") or 1, "side": "C", "blade": True,
                            "default": uuid, "cat": f"blade:{typ}:{'' if fixed else tags[0]}",
                            **({"fixed": True} if fixed else {})})
            walk(p.get("ports"))

    walk(vehicle["ports"])
    return out


def blade_catalog(typ: str, use_cache: bool) -> dict[str, list[dict]]:
    """All items of a blade type, by the tag that says which ships they fit."""
    out: dict[str, list[dict]] = {}
    page, last = 1, 1
    while page <= last:
        q = urllib.parse.urlencode({"filter[type]": typ, "limit": 200, "page": page})
        d = get(f"items?{q}", f"items_{typ}_p{page}", use_cache)
        last = (d.get("meta") or {}).get("last_page") or 1
        for it in d["data"]:
            if it.get("name", "").startswith("<=") or "PLACEHOLDER" in it.get("name", ""):
                continue
            for tag in it.get("tags") or []:
                out.setdefault(tag, []).append(entry(it))
        page += 1
    return out


def paint_slot(slug: str, vehicle: dict) -> tuple[dict | None, set]:
    """Livery port of a ship and the tags a livery may ask for.

    Args:
        slug: Slug of the ship (part of the catalog key).
        vehicle: Vehicle record of the Wiki API.

    Returns:
        ``(slot or None, tags)``: the tags of the port plus the ship's own class name (a few
        liveries fit one variant only and ask for its class name as well).
    """
    for p in vehicle["ports"]:
        if "Paints" in {c.get("type") for c in p.get("compatible_types") or []}:
            tags = {t.lower() for t in (p.get("required_tags") or []) + (p.get("port_tags") or [])}
            if not tags:
                return None, set()
            return ({"id": p["name"], "port": p["name"], "type": "Paints", "size": 1, "side": "C", "blade": True,
                     "default": (p.get("equipped_item") or {}).get("uuid"), "cat": f"paint:{slug}"},
                    tags | {(vehicle.get("class_name") or "").lower()})
    return None, set()


def paints(use_cache: bool) -> list[tuple[set, dict]]:
    """All liveries of the game with the tags they ask for, sorted by name.

    Returns:
        ``(required tags in lower case, catalog entry)`` per livery; liveries without a tag or a display name are left out.
    """
    out, page, last = [], 1, 1
    while page <= last:
        q = urllib.parse.urlencode({"filter[type]": "Paints", "limit": 200, "page": page})
        d = get(f"items?{q}", f"items_Paints_p{page}", use_cache)
        last = (d.get("meta") or {}).get("last_page") or 1
        for it in d["data"]:
            tags = {t.lower() for t in it.get("required_tags") or []}
            name = it.get("name") or ""
            # "paint_..." is an internal name: the game has no display name for it (yet).
            if not tags or name.startswith("<=") or "PLACEHOLDER" in name or name.lower().startswith("paint_"):
                continue
            # Grade and class mean nothing on a livery.
            out.append((tags, {**entry(it), "grade": None, "cls": None, "stats": {}}))
        page += 1
    return sorted(out, key=lambda x: x[1]["name"].lower())


def add_paint(slug: str, vehicle: dict, liveries: list, sl: list, cat: dict) -> None:
    """Add the livery slot of a ship and the liveries that fit it (nothing without a fitting one)."""
    s, tags = paint_slot(slug, vehicle)
    fit = [e for need, e in liveries if need <= tags]
    if s and fit:
        sl.append(s)
        cat[s["cat"]] = fit


def info(v: dict) -> dict:
    """Technical data of a ship and its description (DE, EN) for the head of the tab.

    Speeds and turn rates are those of the stock flight blade; the page takes them from the
    fitted blade when there is one. Door count: ports of type Door (hatches, airlocks, ramps),
    not the seat accesses.
    """
    doors = 0

    def walk(ports: list) -> None:
        nonlocal doors
        for p in ports or []:
            doors += (p.get("type") or "") == "Door"
            walk(p.get("ports") or (p.get("equipped_item") or {}).get("ports"))

    walk(v.get("ports"))
    sz, sp, ag = v.get("sizes") or {}, v.get("speed") or {}, v.get("agility") or {}
    g = {t["type"].lower(): t.get("g") for t in (v.get("propulsion") or {}).get("thrusters") or []}
    d = v.get("description") or {}
    return {"len": sz.get("length"), "beam": sz.get("beam"), "height": sz.get("height"),
            "mass": round(v["mass_total"] / 1000, 1) if v.get("mass_total") else None,
            "scu": v.get("cargo_capacity"), "doors": doors,
            "scm": sp.get("scm"), "boost": sp.get("boost_forward"), "nav": sp.get("max"),
            "t_scm": sp.get("zero_to_scm"), "t_nav": sp.get("zero_to_max"),
            "pitch": ag.get("pitch"), "yaw": ag.get("yaw"), "roll": ag.get("roll"),
            "pitchb": ag.get("pitch_boosted"), "yawb": ag.get("yaw_boosted"), "rollb": ag.get("roll_boosted"),
            "g_main": g.get("main"), "g_man": g.get("maneuver"), "g_retro": g.get("retro"),
            "de": (d.get("de_DE") or "").strip(), "en": (d.get("en_EN") or "").strip()}


def extra_slot(slug: str, v: dict, port: str, typ: str, siblings: list[str],
               use_cache: bool) -> tuple[dict, list[dict]]:
    """A turret or module mount (e.g. the Hornet's nose and S5 centre slot).

    Candidates are turrets of the matching kind and size from the game data plus the stock
    parts of sibling variants at the same port; modules are hull-specific and only come
    from the siblings.

    Args:
        slug: Slug of the ship (catalog key prefix).
        v: Vehicle record of the ship.
        port: Port name of the mount.
        typ: Card type (``Turret`` or ``Mount``).
        siblings: Slugs of variants of the same hull.
        use_cache: Passed on to ``get``.

    Returns:
        The slot dict and its candidate entries.
    """
    p = next(x for x in v["ports"] if x["name"] == port)
    size = p["sizes"]["max"]
    subs = {s for c in p.get("compatible_types") or [] if isinstance(c, dict)
            and c.get("type") == "Turret" for s in c.get("sub_types") or []}
    found: dict = {}
    if subs:
        q = urllib.parse.urlencode({"filter[type]": "Turret", "filter[size]": size, "limit": 200})
        for it in get(f"items?{q}", f"items_Turret_{size}", use_cache)["data"]:
            if it.get("sub_type") in subs:
                found[it["uuid"]] = it
    stock = (p.get("equipped_item") or {}).get("uuid")
    uuids = [stock] if stock else []
    racks: dict = {}
    for sib in siblings:
        sv = get(f"v3/vehicles/{sib}", f"vehicle_{sib}", use_cache)["data"]
        sp = next((x for x in sv["ports"] if x["name"] == port), None)
        u = ((sp or {}).get("equipped_item") or {}).get("uuid")
        if u:
            uuids.append(u)
            # A turret can carry a missile rack (the F7C-M's ball turret). The item data leave that
            # port empty, only a ship that has the turret fitted names the rack and its missiles.
            for rp in sp.get("ports") or []:
                if "MissileLauncher" in ptypes(rp) and u not in racks:
                    racks[u] = [{**g, "def": None} for g in subgroups(rp.get("ports")).values()]
    for u in uuids:
        if u not in found:
            found[u] = get(f"items/{u}", f"item_{u}", use_cache)["data"]
    entries = [entry(it) for it in found.values()]
    for e in entries:
        e["sub"] += racks.get(e["uuid"], [])
    slot = {"id": port, "port": port, "type": typ, "size": size, "side": "C", "default": stock,
            "cat": f"{slug}:{port}",
            "subdef": {k: g["def"] for k, g in subgroups(p.get("ports")).items() if g["def"]}}
    return slot, entries


def special_editions(vehicles: list[dict]) -> list[dict]:
    """UEX vehicles plus the special editions UEX does not list (``sonderfassungen.json``).

    An edition is a copy of the ship it is built on, with its own id and name. If UEX lists it
    one day, its record is left out, so that the id in stored fleets stays valid.

    Args:
        vehicles: UEX ``vehicles`` records.
    """
    eds = json.loads(SPECIAL.read_text(encoding="utf-8"))["schiffe"]
    by = {v["id"]: v for v in vehicles}
    own = {e["name_full"].lower() for e in eds}
    return [v for v in vehicles if (v.get("name_full") or "").lower() not in own] + [
        {**by[e["basis"]], "id": e["id"], "name": e["name"], "name_full": e["name_full"]}
        for e in eds if e["basis"] in by]


def attach_uex(data: dict, vehicles: list[dict]) -> list[str]:
    """Add the UEX vehicle id and full name to every ship, matched by name.

    The UEX id is the model key of the shared fleet (flotte.py) that the cargo
    ledger of the Handels-Planer uses as well.

    Args:
        data: Result of :func:`build`; changed in place (``uex``, ``model`` per ship).
        vehicles: UEX ``vehicles`` records of this build.

    Returns:
        Names of ships without a UEX match (their ``uex`` is None).
    """
    # The wiki name is either UEX's short name ("Guardian MX") or its full name with maker ("MISC Hull B").
    vehicles = special_editions(vehicles)
    by = {}
    for v in vehicles:
        by.setdefault((v.get("name") or "").lower(), v)
    for v in vehicles:
        by.setdefault((v.get("name_full") or "").lower(), v)
    missing = []
    for s in data["ships"]:
        v = by.get(s["name"].lower())
        s["uex"] = v["id"] if v else None
        s["model"] = (v.get("name_full") or v.get("name")) if v else s["name"]
        if not v:
            missing.append(s["name"])
    return missing


def picture(slug: str, cfg: dict) -> tuple[str | None, str | None]:
    """Picture of a ship as data URI, and the model shown if it is another variant.

    Args:
        slug: Slug of the ship.
        cfg: Its entry in ``SHIPS`` (``img``: slug of the picture of another variant).

    Returns:
        ``(data URI or None, name of the pictured model or None)``.
    """
    key = cfg.get("img", slug)
    f = PICS / f"{key}.jpg"
    if not f.exists():
        return None, None
    uri = "data:image/jpeg;base64," + base64.b64encode(f.read_bytes()).decode("ascii")
    return uri, (SHIPS[key]["short"] if key != slug and key in SHIPS else None)


def quality(cat: dict, patch: str | None) -> dict | None:
    """Quality data for the parts of the catalog, or None without the file (the page then leaves quality out).

    Args:
        cat: Finished catalog.
        patch: Game version of the catalog; a mismatch only prints a note here, the page shows it as well.
    """
    if not QUALITY.exists():
        print(f"  Hinweis: {QUALITY.name} fehlt, der Komponenten-Planer rechnet ohne Qualität.")
        return None
    q = json.loads(QUALITY.read_text(encoding="utf-8"))
    if patch and not patch.startswith(q["patch"]):
        print(f"  Hinweis: Qualitätsdaten sind von {q['patch']}, die Komponenten von {patch}. Bitte neu bauen.")
    known = {it["uuid"] for c in cat.values() for it in c}
    return {"patch": q["patch"], "muster": q["muster"], "teile": {u: t[:2] for u, t in q["teile"].items() if u in known}}


def built_date() -> str:
    """Date for the tab's "Stand" line: today, the archive's date, or the oldest cached answer used.

    Returns:
        The date as ``DD.MM.YYYY``.
    """
    old = None
    if COUNT["archiv"] and archiv.STATE.get("date"):
        y, m, d = archiv.STATE["date"].split("-")
        old = f"{d}.{m}.{y}"
        print(f"  Warnung: {COUNT['archiv']} Abfragen aus dem Archiv scunpacked-data statt der Wiki-API "
              f"(Stand {old}, {archiv.STATE['version']}); deutsche Schiffsbeschreibungen fehlen dort.")
    if not STALE:
        return old or time.strftime("%d.%m.%Y")
    old = time.strftime("%d.%m.%Y", time.localtime(min(x.stat().st_mtime for x in STALE)))
    print(f"  Warnung: {len(STALE)} Abfragen aus dem Zwischenspeicher statt der Wiki-API, ältester Stand {old}.")
    return old


def build(use_cache: bool = False) -> dict:
    """Build the data of the components tab for all ships.

    Prices come straight from UEX. If the Wiki API stops answering in the middle of the
    build, the whole build runs again from the archive, so one build never mixes the sources.

    Args:
        use_cache: Use the local cache (development); CI always fetches fresh.

    Returns:
        ``{"ships": [...], "catalog": {...}, "types": TYPES, "patch": ..., "built": ...}``.

    Raises:
        OSError, ValueError: If the Wiki API, the archive and the cache all fail; the caller
            then builds the page without the tab (or with the published copy).
    """
    global UEX_SHOPS
    UEX_SHOPS = uex_load(use_cache)
    COUNT.update(api=0, archiv=0)
    STALE.clear()
    data = _build(use_cache)
    if API_DOWN is not None and COUNT["api"]:
        print(f"  Hinweis: Die Wiki-API fiel nach {COUNT['api']} Antworten aus, baue alles noch einmal aus dem Archiv.")
        COUNT.update(api=0, archiv=0)
        STALE.clear()
        data = _build(False)  # not the cache either: it holds the API answers of the first pass
    return data


def _build(use_cache: bool) -> dict:
    """One pass of :func:`build` with the sources as they answer."""
    ships, cat, patch, blades = [], {}, None, {}
    liveries = paints(use_cache)
    for slug, cfg in SHIPS.items():
        v = get(f"v3/vehicles/{slug}", f"vehicle_{slug}", use_cache)["data"]
        if not v.get("ports"):
            # A new ship the Wiki lists without mounts yet (M60 at the start of 5.0): leave it out until the
            # Wiki has them; the daily build picks it up then.
            print(f"  Hinweis: {cfg['short']} hat im Wiki noch keine Steckplätze, bleibt vorerst draußen.")
            continue
        patch = patch or v.get("version")
        sl = slots(v, cfg.get("show_fixed", False))
        for s in sl:
            if s.get("fixed") and s["default"]:
                # Built-in rack or gun: its own catalog holds only the stock part.
                s["cat"] = f"{slug}:{s['id']}"
                cat[s["cat"]] = [entry(get(f"items/{s['default']}", f"item_{s['default']}", use_cache)["data"])]
                continue
            add_sizes(s, cat, use_cache)
            if (s["type"] == "MissileLauncher" and s["default"]
                    and not any(it["uuid"] == s["default"] for k in s.get("cats") or [s.get("cat") or f"{s['type']}_{s['size']}"]
                                for it in cat[k])):
                # The rack in the F7C-M's ball turret: in no item list, bound to this turret. Nothing
                # else fits, so it counts as built in and only its missiles can be swapped.
                s["fixed"], s["cat"] = True, f"{slug}:{s['id']}"
                cat[s["cat"]] = [entry(get(f"items/{s['default']}", f"item_{s['default']}", use_cache)["data"])]
        for s in blade_slots(v):
            typ, tag = s["cat"].split(":")[1:]
            if typ not in blades:
                blades[typ] = blade_catalog(typ, use_cache)
            c = [] if s.get("fixed") else blades[typ].get(tag, [])
            stock = next((it for it in c if it["uuid"] == s["default"]), None) or entry(
                get(f"items/{s['default']}", f"item_{s['default']}", use_cache)["data"])
            # The game data carry some blades twice (same name, same values); keep one, the stock one first.
            seen, keep = set(), []
            for it in [stock, *c]:
                key = (it["name"], tuple(sorted(it["stats"].items())))
                if key not in seen:
                    seen.add(key)
                    keep.append(it)
            if s.get("fixed"):
                s["cat"] = f"{slug}:{s['id']}"
            cat[s["cat"]] = keep
            sl.append(s)
        add_paint(slug, v, liveries, sl, cat)
        for port, typ in cfg.get("extra", {}).items():
            s, c = extra_slot(slug, v, port, typ, cfg.get("siblings", []), use_cache)
            sl.append(s)
            cat[s["cat"]] = c
        sil = cfg["sil"]()
        img, img_of = picture(slug, cfg)
        ships.append({"img": img, "imgOf": img_of, "slug": slug, "short": cfg["short"], "name": v["name"],
                      "maker": (v.get("manufacturer") or {}).get("name") or "", "sil": sil,
                      "role": v.get("role"), "career": v.get("career"), "size": v.get("size_class"),
                      "anch": cfg["anch"], "panch": cfg["panch"], "slots": sl, "info": info(v),
                      **({"plant": plant} if (plant := built_in_power(v)) else {})})
    # Catalogs of the sub-mounts (weapons in turrets, missiles in racks).
    for c in list(cat.values()):
        for it in c:
            for g in it["sub"]:
                add_sizes(g, cat, use_cache)
    return {"ships": ships, "catalog": cat, "types": TYPES, "patch": patch, "q": quality(cat, patch),
            "built": built_date(), "src": "archiv" if COUNT["archiv"] else "cache" if STALE else "wiki",
            "prices": "uex" if UEX_SHOPS is not None else "wiki"}
