# =============================================================================
# Autor:          Robert Seebauer
# Repository:     https://github.com/Jaegerfeld/StarCitizen-Schiffskauf-Planer
# KI-Unterstützung: Erstellt mit Unterstützung von Claude (Anthropic)
# Erstellt:       30.12.2026
# Geändert:       30.12.2026
# Lizenz:         BSD-3-Clause (siehe LICENSE); relevant() ist ein Nachbau aus
#                 StarCitizenWiki/API, MIT-Lizenz, (c) StarCitizenWiki
#
# Fachliche Funktion:
#   Rückfall für den Reiter „Komponenten“, wenn die Star-Citizen-Wiki-API nicht
#   antwortet: Die Wiki-API füllt sich selbst aus dem öffentlichen Archiv
#   StarCitizenWiki/scunpacked-data auf GitHub (Spieldaten je Patch). Dieses
#   Modul lädt die nötigen Archivdateien einmal je Bau (items.json, blueprints.json,
#   ships/<klasse>.json), bringt sie in die Form der API-Antworten, die
#   komponenten.py liest, und beantwortet damit dieselben Abfragen. Kaufpreise
#   stehen nicht im Archiv, sie kommen direkt von UEX (komponenten.uex_shops).
#   Abweichungen zur API laut Probe vom 30.12.2026: keine deutschen
#   Schiffsbeschreibungen, sonst 2.105 von 2.110 Teilen gleich.
# =============================================================================
"""Fallback source for the components tab: the public game data archive behind the Wiki API.

The Star Citizen Wiki API imports its game data from ``StarCitizenWiki/scunpacked-data``.
:func:`answer` reads the same archive and returns records shaped like the API answers that
``komponenten.py`` reads, so the planner code stays the same and only the source changes.
"""
from __future__ import annotations

import json
import os
import re
import urllib.parse
import urllib.request

REPO = "StarCitizenWiki/scunpacked-data"
RAW = "https://raw.githubusercontent.com/" + REPO
UA = {"User-Agent": "sc-tools-schiffskauf-planer (github.com/Jaegerfeld)"}
GRADE = {1: "A", 2: "B", 3: "C", 4: "D", 5: "E"}

#: Loaded archive of this build: ``sha``, ``version``, ``date``, ``items`` (by UUID), ``raw`` (class names).
STATE: dict = {}

# Port of ItemRelevanceChecker::isPlayerRelevant (StarCitizenWiki/API, MIT licence, (c) StarCitizenWiki):
# templates, test items and NPC variants are not items a player can buy or fit.
_PRE = ("invisible_", "mannequin_", "nodraw_", "vanduul_", "volume_", "customizer_", "med_body", "med_skeleton",
        "test_")
_SUF = ("_vncl", "_lowpoly", "_securitynetwork", "_securitynetwork_weak", "_dummy", "_active", "_debug", "_invis",
        "_ai_exclusive", "_ai", "_dna", "_nodna", "_hair_extension", "_tow", "_gungame", "_gungame_rotated",
        "_ea_elim", "_turret", "_atls", "_fps_balance", "_fakehologram", "_test", "_placeholder")


def relevant(name: str | None, cls: str | None) -> bool:
    """Is an item one a player can have (the Wiki API leaves the others out of its lists)?"""
    if not name or name == cls:
        return False
    n = name.lower()
    if (n in ("test string", "door control", "door") or "- name" in n or "placeholder" in n
            or name.startswith(("PH - ", "[PH]", "ELD - ", "Treat Injuries", "@item"))):
        return False
    if not cls:
        return True
    c = cls.lower()
    if "_TEMPLATE" in cls or c.endswith(("_template", "_temp", "_templ")) or c.startswith("controlpanel_"):
        return False
    return not (c.startswith(_PRE) or c.endswith(_SUF))


def _fetch(url: str, timeout: int = 300):
    """GET a JSON document (a token in ``GITHUB_TOKEN`` lifts GitHub's limit for anonymous calls)."""
    head = dict(UA)
    if url.startswith("https://api.github.com/") and os.environ.get("GITHUB_TOKEN"):
        head["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=timeout) as r:
        return json.load(r)


def _tags(v) -> list[str]:
    if not v:
        return []
    return v.split() if isinstance(v, str) else list(v)


def _ctypes(ct) -> list[dict]:
    return [{"type": c.get("Type"), "sub_types": c.get("SubTypes") or []} for c in ct or []]


def _net(rn: dict | None) -> dict | None:
    if not rn:
        return None
    states = []
    for s in rn.get("States") or []:
        sig = s.get("Signature") or {}
        states.append({"name": s.get("Name"), "signature": {"em": sig.get("EM"), "ir": sig.get("IR")},
                       "deltas": [{"type": d.get("Type"), "resource": d.get("Resource"), "rate": d.get("Rate"),
                                   "generated_resource": d.get("GeneratedResource"),
                                   "generated_rate": d.get("GeneratedRate")} for d in s.get("Deltas") or []]})
    gen = rn.get("Generation") or {}
    return {"states": states, "generation": {"power": gen.get("Power"), "coolant": gen.get("Coolant")}}


def _item_ports(ports) -> list[dict] | None:
    if not ports:
        return None
    return [{"name": p.get("PortName"), "sizes": {"min": p.get("MinSize"), "max": p.get("MaxSize")},
             "compatible_types": _ctypes(p.get("CompatibleTypes")),
             "required_tags": p.get("RequiredTags") or [], "tags": p.get("Tags") or [],
             "editable": not p.get("Uneditable"), "flags": p.get("Flags") or [], "ports": None} for p in ports]


def _weapon(w: dict | None) -> dict | None:
    """Gun data like the API: ``damages`` per projectile, ``pellets_per_shot`` in the first fire mode."""
    if not w:
        return None
    m = (w.get("Modes") or [{}])[0]
    pel = m.get("PelletsPerShot") or 1
    dmg = [{"name": k[5:].lower(), "damage": round(v / pel, 2)} for k, v in m.items()
           if k.startswith("Alpha") and k != "Alpha" and v]
    return {"range": w.get("EffectiveRange"), "rpm": m.get("RoundsPerMinute") or w.get("RateOfFire"),
            "damage_per_shot": m.get("Alpha"), "damages": dmg, "modes": [{"pellets_per_shot": pel}]}


def _loot(x: dict) -> bool:
    """Like the API (computeIsLootable): tag CanGenerateAsLoot, unless CannotGenerateAsLoot."""
    names = {t.get("name") for t in x.get("entity_tag_map") or [] if isinstance(t, dict)}
    return "CanGenerateAsLoot" in names and "CannotGenerateAsLoot" not in names


def _extras(s: dict, out: dict) -> None:
    """Type-specific blocks of an item (shield, quantum drive, missile, mining, salvage, tractor, blade)."""
    if (sh := s.get("Shield")):
        out["shield"] = {"max_health": sh.get("MaxShieldHealth"), "regen_rate": sh.get("MaxShieldRegen")}
    if (q := s.get("QuantumDrive")):
        j = q.get("StandardJump") or {}
        out["quantum_drive"] = {"standard_jump": {"drive_speed": j.get("DriveSpeed"), "spool_up_time": j.get("SpoolUpTime")}}
    if (mi := s.get("Missile")):
        out["missile"] = {"damage_total": mi.get("DamageTotal"),
                          "signal_type": (mi.get("Targeting") or {}).get("TrackingSignalType"),
                          "speed": (mi.get("GCS") or {}).get("LinearSpeed")}
    if (ml := s.get("MiningLaser")):
        mo = ml.get("Modifiers") or {}
        names = {"Resistance": "resistance", "Instability": "laser_instability",
                 "OptimalChargeWindow": "optimal_charge_window_size"}
        out["mining_laser"] = {"laser_power": {"max": ml.get("PowerTransfer"), "min": ml.get("MinPowerTransfer")},
                               "modifiers": [{"name": names[k], "value": v} for k, v in mo.items() if k in names]}
    if (mm := s.get("MiningModule")):
        mo = mm.get("Modifiers") or {}
        out["mining_modifier"] = {"type": mm.get("Type"), "charges": mm.get("Charges"), "duration": mm.get("Lifetime"),
                                  "power_modifier": mo.get("DamageMultiplierChange"),
                                  "modifier_map": {"resistance": mo.get("Resistance")}}
    if (sm := s.get("SalvageModifier")):
        out["weapon_modifier"] = {"salvage": {"salvage_speed_multiplier": sm.get("SalvageSpeedMultiplier"),
                                              "radius_multiplier": sm.get("RadiusMultiplier"),
                                              "extraction_efficiency": sm.get("ExtractionEfficiency")}}
    if (tb := s.get("TractorBeam")):
        out["tractor_beam"] = {"force": {"max": tb.get("MaxForce")},
                               "range": {"max": tb.get("MaxDistance"), "full_strength_distance": tb.get("FullStrengthDistance")}}
    if (ifcs := s.get("Ifcs")):
        out["flight_controller"] = {"scm_speed": ifcs.get("ScmSpeed"), "boost_speed_forward": ifcs.get("BoostSpeedForward"),
                                    "max_speed": ifcs.get("MaxSpeed"), "pitch": ifcs.get("Pitch"), "yaw": ifcs.get("Yaw"),
                                    "roll": ifcs.get("Roll"), "pitch_boosted": ifcs.get("PitchBoosted"),
                                    "yaw_boosted": ifcs.get("YawBoosted"), "roll_boosted": ifcs.get("RollBoosted")}


def item(x: dict, craft: set) -> dict:
    """One entry of ``items.json`` as an API item record (without prices)."""
    s = x.get("stdItem") or {}
    man = s.get("Manufacturer") or {}
    mname = man.get("Name")
    ship = str(x.get("classification") or "").startswith("Ship.")
    out = {"uuid": s.get("UUID"), "class_name": x.get("className"),
           "name": s.get("Name") or x.get("name") or (x.get("className") or "").lower(),
           "type": x.get("type"), "sub_type": x.get("subType"), "size": x.get("size"),
           "grade": GRADE.get(x.get("grade")) if ship else None, "class": (s.get("DescriptionData") or {}).get("Class"),
           "manufacturer": {"name": "Unknown" if mname == "Unknown Manufacturer" else mname, "code": man.get("Code")},
           "tags": _tags(s.get("Tags") or x.get("tags")), "required_tags": _tags(s.get("RequiredTags")),
           "is_lootable": _loot(x), "is_craftable": s.get("UUID") in craft,
           "resource_network": _net(s.get("ResourceNetwork")),
           "durability": {"health": (s.get("Durability") or {}).get("Health")},
           "ports": _item_ports(s.get("Ports")), "vehicle_weapon": _weapon(s.get("Weapon"))}
    _extras(s, out)
    return out


def load() -> dict:
    """Load the archive once per build: newest commit, items and blueprints.

    Raises:
        OSError, ValueError: If GitHub cannot be reached or the files are not in the expected shape.
    """
    if "error" in STATE:
        raise STATE["error"]  # failed once in this build: do not download again for every request
    if STATE:
        return STATE
    try:
        return _load()
    except (OSError, ValueError) as e:
        STATE["error"] = e
        raise


def _load() -> dict:
    c = _fetch(f"https://api.github.com/repos/{REPO}/commits/master", 60)
    sha, msg = c["sha"], (c["commit"]["message"] or "").split()
    raw = _fetch(f"{RAW}/{sha}/items.json")
    bp = _fetch(f"{RAW}/{sha}/blueprints.json")
    if not isinstance(raw, list) or len(raw) < 1000 or not isinstance(bp, list):
        raise ValueError("Archiv: items.json oder blueprints.json hat nicht die erwartete Form")
    craft = {(b.get("Output") or {}).get("UUID") for b in bp}
    items = {x["stdItem"]["UUID"]: item(x, craft) for x in raw if (x.get("stdItem") or {}).get("UUID")}
    if len(items) < 1000:
        raise ValueError(f"Archiv: nur {len(items)} Teile mit UUID")
    STATE.update(sha=sha, version=msg[0] if msg else None, date=c["commit"]["committer"]["date"][:10], items=items)
    return STATE


def _port(e: dict, items: dict) -> dict:
    it = items.get(e.get("UUID")) if e.get("UUID") else None
    return {"name": e.get("HardpointName"), "sizes": {"min": e.get("MinSize"), "max": e.get("MaxSize")},
            "editable": e.get("Editable"), "editable_children": e.get("EditableChildren"),
            "compatible_types": _ctypes(e.get("CompatibleTypes")),
            "required_tags": e.get("RequiredTags"), "port_tags": e.get("PortTags"),
            "type": (e.get("Type") or "").split(".")[0], "equipped_item": it,
            "ports": [_port(c, items) for c in e.get("Loadout") or []] or None}


def _text(t: str | None) -> str:
    """Ship description without the header lines the archive puts in front ("Manufacturer: …", "Focus: …")."""
    lines = (t or "").replace("\r\n", "\n").split("\n")
    i = 0
    while i < len(lines) and re.match(r"^[A-Z][A-Za-z ]{1,30}:\s", lines[i]):
        i += 1
    if i and i < len(lines) and not lines[i].strip():
        return "\n".join(lines[i + 1:]).strip()
    return (t or "").strip()


def vehicle(cls: str, name: str) -> dict:
    """A ship file of the archive as API vehicle record.

    Args:
        cls: Class name of the ship (file ``ships/<class in lower case>.json``).
        name: Name the Wiki API uses for it (the archive puts the maker in front).
    """
    st = load()
    d = _fetch(f"{RAW}/{st['sha']}/ships/{cls.lower()}.json")
    if not d.get("Loadout"):
        raise ValueError(f"Archiv: {cls} ohne Steckplätze")
    fc = d.get("FlightCharacteristics") or {}
    ifcs, tm, ag = fc.get("IFCS") or {}, fc.get("Timing") or {}, d.get("Agility") or {}
    return {"name": name, "class_name": d.get("ClassName"), "version": st["version"],
            "manufacturer": {"name": (d.get("Manufacturer") or {}).get("Name")},
            "role": d.get("Role"), "career": d.get("Career"), "size_class": d.get("Size"),
            "sizes": {"length": d.get("Length"), "beam": d.get("Width"), "height": d.get("Height")},
            "mass_total": d.get("MassTotal"), "cargo_capacity": d.get("Cargo"),
            "speed": {"scm": ifcs.get("ScmSpeed"), "boost_forward": ifcs.get("BoostSpeedForward"),
                      "max": ifcs.get("MaxSpeed"), "zero_to_scm": tm.get("ZeroToScm"), "zero_to_max": tm.get("ZeroToMax")},
            "agility": {"pitch": ag.get("Pitch"), "yaw": ag.get("Yaw"), "roll": ag.get("Roll"),
                        "pitch_boosted": ag.get("PitchBoosted"), "yaw_boosted": ag.get("YawBoosted"),
                        "roll_boosted": ag.get("RollBoosted")},
            "propulsion": {"thrusters": [{"type": t.get("Type"), "g": t.get("G")}
                                         for t in (d.get("Propulsion") or {}).get("Thrusters") or []]},
            "description": {"en_EN": _text(d.get("Description"))},
            "ports": [_port(e, st["items"]) for e in d.get("Loadout") or []]}


def answer(path: str, ships: dict[str, tuple[str, str]]) -> dict:
    """Answer one Wiki API request of ``komponenten.py`` from the archive.

    Args:
        path: API path with query string, e.g. ``items?filter[type]=Shield&filter[size]=1&limit=200``.
        ships: Slug -> (class name, Wiki name) of every ship the planner asks for.

    Raises:
        OSError, ValueError, KeyError: If the archive is unreachable, the request unknown or the
            item or ship missing in the archive.
    """
    items = load()["items"]
    base, _, qs = path.partition("?")
    if base.startswith("v3/vehicles/"):
        cls, name = ships[base.split("/", 2)[2]]
        return {"data": vehicle(cls, name)}
    if base.startswith("items/"):
        return {"data": items[base.split("/", 1)[1]]}
    if base != "items":
        raise ValueError(f"Archiv kennt die Abfrage {path} nicht")
    q = dict(urllib.parse.parse_qsl(qs))
    typ, size, page = q.get("filter[type]"), q.get("filter[size]"), int(q.get("page", 1))
    data = [] if page > 1 else [it for it in items.values() if it["type"] == typ
                                and (size is None or it["size"] == int(size))
                                and relevant(it["name"], it["class_name"])]
    return {"data": data, "meta": {"last_page": 1}}
