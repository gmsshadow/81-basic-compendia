"""Builds the JSON sources for the 81 Basic Compendia module (system: ose).

Usage: python3 tools/build.py   (writes src/packs/; then run `npm run compile` to build packs/)
"""
import hashlib, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import data_classes as DC
import data_spells as DS

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "src", "packs")
MOD = "81-basic-compendia"
CORE = "14.370"
SYSV = "3.7.0"
A = "systems/ose/assets/default"

def gid(*parts):
    h = hashlib.sha1(("81-basic:" + ":".join(parts)).encode()).digest()
    alpha = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    return "".join(alpha[b % 62] for b in h[:16])

def stats():
    return {"coreVersion": CORE, "systemId": "ose", "systemVersion": SYSV, "createdTime": None,
            "modifiedTime": None, "lastModifiedBy": None, "compendiumSource": None,
            "duplicateSource": None, "exportSource": None}

def uuid(pack, doctype, _id):
    return f"Compendium.{MOD}.{pack}.{doctype}.{_id}"

def tag(v):
    return {"title": v, "value": v, "label": v}

packs = {}
def add(pack, doc, coll="items"):
    doc.setdefault("flags", {})
    doc.setdefault("ownership", {"default": 0})
    doc.setdefault("folder", None)
    doc["_stats"] = stats()
    doc["_key"] = f"!{coll}!{doc['_id']}"
    packs.setdefault(pack, []).append(doc)
    return doc

def item(name, type_, system, img, pack, sort=0, key=None):
    _id = gid(pack, key or name)
    return {"_id": _id, "name": name, "type": type_, "img": img, "system": system, "effects": [],
            "sort": sort}

P = lambda *paras: "".join(f"<p>{x}</p>" for x in paras)

# ---------------------------------------------------------------- abilities
ABIL = "bx-abilities"
abilities = {}  # key -> (doc, level, target)

def ability(key, name, cls, desc, roll="", rollType="result", rollTarget=0, save="", targetFrom="",
            exploration="", blind=False, level=1):
    sys_ = {"save": save, "pattern": "white", "requirements": cls, "roll": roll, "rollType": rollType,
            "rollTarget": rollTarget, "targetFrom": targetFrom, "noTableLink": False,
            "exploration": exploration, "blindroll": blind, "description": desc, "tags": []}
    d = item(name, "ability", sys_, f"{A}/ability.png", ABIL, key=key)
    add(ABIL, d)
    abilities[key] = (d, level, targetFrom)
    return d

# Cleric
ability("cleric-turn", "Turn Undead", "Cleric", P(
    "When undead are within 60′, the cleric may try to Turn them instead of attacking. Find the cleric's level and the undead type on the <em>Clerics vs. Undead</em> table on the class.",
    "<strong>–</strong>: no effect. <strong>Number</strong>: roll 2d6 and turn on that number or more. <strong>T</strong>: turned automatically. <strong>D</strong>: destroyed (dispelled) automatically.",
    "On a success, roll 2d6 for the total Hit Dice affected, weakest first; at least one creature is always affected. Turned undead will not touch the cleric and flee if they can."),
    roll="2d6", rollType="above", rollTarget=7)
ability("cleric-spells", "Divine Spells", "Cleric", P(
    "From 2nd level a cleric prays for spells from the clerical list each day. Any spell of a level the cleric can cast may be chosen after rest and prayer; no spell book is needed."))
ability("cleric-weapons", "Weapon Restriction", "Cleric", P(
    "Clerics may not use edged or pointed weapons (including arrows). Club, flail, mace, sling, staff and war hammer are allowed."))
# Dwarf
ability("dwarf-infra", "Infravision", "Dwarf", P("Sees heat in the dark out to 60′."))
ability("dwarf-detect", "Detect Construction Tricks", "Dwarf", P(
    "When searching, a dwarf finds slanting passages, traps, shifting walls and new construction on a roll of 1–2 on 1d6."),
    roll="1d6", rollType="below", rollTarget=2, exploration="ft", blind=True)
ability("dwarf-weapons", "Weapon Restriction", "Dwarf", P(
    "Dwarves may use small and normal-sized weapons but not long bows or two-handed swords."))
# Elf
ability("elf-infra", "Infravision", "Elf", P("Sees heat in the dark out to 60′."))
ability("elf-secret", "Detect Secret Doors", "Elf", P(
    "When searching, an elf finds secret or hidden doors on a roll of 1–2 on 1d6."),
    roll="1d6", rollType="below", rollTarget=2, exploration="sd", blind=True)
ability("elf-ghoul", "Immune to Ghoul Paralysis", "Elf", P("Elves cannot be paralysed by the touch of ghouls."))
ability("elf-spells", "Arcane Spells", "Elf", P(
    "Elves memorise and cast spells from the magic-user and elf list, using a spell book, exactly as magic-users do."))
# Halfling
ability("halfling-missile", "Missile Attack Bonus", "Halfling", P(
    "+1 to hit with all missile weapons, in addition to Dexterity adjustments."))
ability("halfling-ac", "Defensive Bonus", "Halfling", P(
    "−2 bonus to Armour Class (that is, 2 points better) when attacked by creatures larger than man-sized."))
ability("halfling-init", "Initiative Bonus", "Halfling", P(
    "+1 to individual initiative (an optional rule), in addition to Dexterity adjustments."))
ability("halfling-hide-out", "Hiding (Outdoors)", "Halfling", P(
    "In woods or undergrowth a halfling can vanish from sight, with only a 10% chance of being detected."),
    roll="1d100", rollType="below", rollTarget=90, blind=True)
ability("halfling-hide-in", "Hiding (Dungeons)", "Halfling", P(
    "In dungeons, a halfling with cover such as shadows who stays still and quiet goes unseen on 1–2 on 1d6."),
    roll="1d6", rollType="below", rollTarget=2, blind=True)
ability("halfling-weapons", "Weapon Restriction", "Halfling", P(
    "Halflings use weapons and armour cut down to their size; they cannot use long bows or two-handed swords."))
# Magic-user
ability("mu-spells", "Arcane Spells", "Magic-User", P(
    "Magic-users memorise spells from their spell book each day. A 1st level magic-user's book holds one first level spell; new spells are gained from a teacher or by research as the magic-user rises in level."))
ability("mu-items", "Magical Research", "Magic-User", P(
    "Magic-users may research new spells. From 9th level (Wizard) they may also make magic items."), level=9)
# Thief
for key, name, col, roll, desc in [
    ("ol", "Open Locks", "skills.ol", "1d100", "Opens a lock with tools. Only one try per lock until the thief gains a level."),
    ("tr", "Find or Remove Traps", "skills.tr", "1d100", "Roll once to find a trap and, if found, once to remove it. One try each per trap."),
    ("pp", "Pick Pockets", "skills.pp", "1d100", "−5% for each level of the victim above 5th. A roll over twice the chance means the attempt is noticed."),
    ("ms", "Move Silently", "skills.ms", "1d100", "The thief always believes the attempt succeeded; the referee rolls."),
    ("cs", "Climb Sheer Surfaces", "skills.cs", "1d100", "Roll once per 100′ climbed. A failure means a fall from halfway, taking 1d6 per 10′."),
    ("hs", "Hide in Shadows", "skills.hs", "1d100", "Only while motionless. The thief always believes the attempt succeeded; the referee rolls."),
    ("hn", "Hear Noise", "skills.hn", "1d6", "Listen at a door or for approaching creatures; impossible during combat."),
]:
    ability(f"thief-{key}", name, "Thief", P(desc), roll=roll, rollType="below", rollTarget=0,
            targetFrom=col, blind=key in ("ms", "hs", "tr"))
ability("thief-backstab", "Back-stab", "Thief", P(
    "Attacking an unaware victim from behind, the thief gains +4 to hit and deals double damage."))
ability("thief-read", "Read Languages", "Thief", P(
    "From 4th level, an 80% chance to read normal languages, codes, dead languages and treasure maps (not magic). A failed attempt cannot be retried until the thief gains a level."),
    roll="1d100", rollType="below", rollTarget=80, level=4)
ability("thief-scrolls", "Read Magic-User Scrolls", "Thief", P(
    "From 10th level a thief can cast spells from magic-user or elf scrolls, with a 10% chance of the spell backfiring."),
    roll="1d100", rollType="below", rollTarget=10, level=10)

CLASS_ABILITIES = {
    "Cleric": ["cleric-turn", "cleric-spells", "cleric-weapons"],
    "Dwarf": ["dwarf-infra", "dwarf-detect", "dwarf-weapons"],
    "Elf": ["elf-infra", "elf-secret", "elf-ghoul", "elf-spells"],
    "Fighter": [],
    "Halfling": ["halfling-missile", "halfling-ac", "halfling-init", "halfling-hide-out", "halfling-hide-in", "halfling-weapons"],
    "Magic-User": ["mu-spells", "mu-items"],
    "Thief": ["thief-ol", "thief-tr", "thief-pp", "thief-ms", "thief-cs", "thief-hs", "thief-hn",
              "thief-backstab", "thief-read", "thief-scrolls"],
}

# ---------------------------------------------------------------- classes
CLS = "bx-classes"
SAVE_KEYS = ["death", "wand", "paralysis", "breath", "spell"]

def prime_reqs(abilities_):
    if len(abilities_) == 1:
        a = abilities_[0]
        return [{"ability": a, "minScore": m, "percentage": p, "concatLogic": "and", "group": ""}
                for m, p in [(3, -20), (6, -10), (9, 0), (13, 5), (16, 10)]]
    if set(abilities_) == {"str", "int"}:  # Elf: STR 13 & INT 13 = 5%; STR 13 & INT 16 = 10%
        return [{"ability": "str", "minScore": 13, "percentage": 5, "concatLogic": "and", "group": ""},
                {"ability": "int", "minScore": 13, "percentage": 5, "concatLogic": "and", "group": ""},
                {"ability": "str", "minScore": 13, "percentage": 10, "concatLogic": "and", "group": ""},
                {"ability": "int", "minScore": 16, "percentage": 10, "concatLogic": "and", "group": ""}]
    # Halfling: STR or DEX 13 = 5%; both 13 = 10%
    return [{"ability": "str", "minScore": 13, "percentage": 5, "concatLogic": "or", "group": ""},
            {"ability": "dex", "minScore": 13, "percentage": 5, "concatLogic": "or", "group": ""},
            {"ability": "str", "minScore": 13, "percentage": 10, "concatLogic": "and", "group": ""},
            {"ability": "dex", "minScore": 13, "percentage": 10, "concatLogic": "and", "group": ""}]

CLASS_DESC = {
    "Cleric": "Humans devoted to a deity, trained to fight and to cast divine spells (from 2nd level). Clerics can Turn undead.",
    "Dwarf": "Stout demi-human warriors, resistant to magic, with infravision and a knack for spotting stonework tricks.",
    "Elf": "Demi-humans who both fight and cast magic-user spells. Elves see in the dark, find secret doors and shrug off ghoul paralysis.",
    "Fighter": "Humans trained in battle, with the most hit points and the widest choice of arms and armour.",
    "Halfling": "Small demi-humans with excellent saves, deadly aim with missiles and an uncanny talent for hiding.",
    "Magic-User": "Humans who study arcane magic. Weak at first, they become the most powerful characters of all.",
    "Thief": "Humans skilled in stealth, locks and traps, who can back-stab unwary foes and later read languages and scrolls.",
}

for ci, (name, c) in enumerate(DC.CLASSES.items()):
    levels = []
    for lvl, (title, xp, hd, slots) in enumerate(c["levels"], start=1):
        sv = DC.band(lvl, DC.SAVES[c["table"]])
        th = DC.band(lvl, DC.THAC0[c["table"]])
        levels.append({"xp": xp, "hd": hd, "hdcon": "+" not in hd, "thac0": th, "bba": 19 - th,
                       "saves": dict(zip(SAVE_KEYS, sv)),
                       "spellSlots": {str(i + 1): n for i, n in enumerate(slots) if n}})
    tables = []
    if name == "Thief":
        cols = [("ol", "Open Locks"), ("tr", "Find/Remove Traps"), ("pp", "Pick Pockets"),
                ("ms", "Move Silently"), ("cs", "Climb Sheer Surfaces"), ("hs", "Hide in Shadows"),
                ("hn", "Hear Noise")]
        tables.append({"key": "skills", "label": "Thieves' Abilities",
                       "columns": [{"key": k, "name": n} for k, n in cols],
                       "legend": [{"value": "#", "text": "Percentage chance (Hear Noise: range on 1d6)"}],
                       "rows": [dict(zip([k for k, _ in cols], r)) for r in DC.THIEF_SKILLS]})
    if name == "Cleric":
        tables.append({"key": "turning", "label": "Clerics vs. Undead",
                       "columns": [{"key": k, "name": n} for k, n in DC.UNDEAD],
                       "legend": [{"value": "-", "text": "Cannot Turn"},
                                  {"value": "#", "text": "Turned on this number or more on 2d6"},
                                  {"value": "T", "text": "Turned automatically"},
                                  {"value": "D", "text": "Destroyed (dispelled) automatically"}],
                       "rows": [dict(zip([k for k, _ in DC.UNDEAD], r)) for r in DC.TURNING]})
    links = []
    for key in CLASS_ABILITIES[name]:
        d, lvl, target = abilities[key]
        e = {"uuid": uuid(ABIL, "Item", d["_id"]), "level": lvl}
        if target:
            e["target"] = target
        links.append(e)
    reqs = {s: {"min": c["req"].get(s), "max": None} for s in ["str", "int", "wis", "dex", "con", "cha"]}
    req_text = ", ".join(f"{k.upper()} {v}" for k, v in c["req"].items()) or "None"
    prime_text = " and ".join(x.upper() for x in c["prime"])
    desc = (P(CLASS_DESC[name]) +
            f"<p><strong>Prime requisite:</strong> {prime_text}<br><strong>Requirements:</strong> {req_text}<br>"
            f"<strong>Hit dice:</strong> {c['hitDie']}<br><strong>Maximum level:</strong> {len(levels)}<br>"
            f"<strong>Armour:</strong> {c['armourText']}<br><strong>Weapons:</strong> {c['weaponsText']}<br>"
            f"<strong>Languages:</strong> {', '.join(c['languages'])}</p>")
    system = {
        "key": c["key"], "description": desc, "requirements": reqs, "requirementsText": "",
        "primeReqs": prime_reqs(c["prime"]), "maxLevel": len(levels), "hitDie": c["hitDie"],
        "advancedHitDie": "", "spellList": c["spellList"], "maxSpellLevel": c["maxSpellLevel"],
        "languages": c["languages"], "titles": [l[0] for l in c["levels"]], "levels": levels,
        "tables": tables, "abilities": links, "armour": c["armour"], "armourText": c["armourText"],
        "weapons": c["weapons"], "weaponsText": c["weaponsText"], "stealthSkills": c.get("stealth", []),
        "demihuman": c["demihuman"], "level": 1, "xp": 0, "xpBonusOverride": None,
    }
    d = item(name, "class", system, "icons/sundries/books/book-embossed-gold-red.webp", CLS, sort=ci * 1000)
    add(CLS, d)

# ---------------------------------------------------------------- spells
SPL = "bx-spells"
def spell(name, lvl, cls, rng, dur, save, roll, rev, summary, npc=False):
    desc = P(summary)
    if rev:
        desc += P(f"<strong>Reversible:</strong> {rev}.")
    if npc:
        desc += P("<em>For NPCs above 14th level only.</em>")
    sys_ = {"save": save, "lvl": lvl, "class": cls, "castAs": "", "duration": dur, "range": rng,
            "roll": roll, "memorized": 0, "cast": 0, "description": desc, "tags": []}
    nm = name + (f" / {rev}" if rev else "")
    d = item(nm, "spell", sys_, f"{A}/spell.png", SPL, sort=lvl * 100, key=f"{cls}:{name}")
    add(SPL, d)
for s in DS.CLERIC:
    spell(s[0], s[1], "Cleric", *s[2:])
for s in DS.MAGIC_USER:
    spell(s[0], s[1], "Magic-User", *s[2:])
for s in DS.HIGH_LEVEL:
    spell(s[0], s[1], s[2], *s[3:], npc=True)

# ---------------------------------------------------------------- equipment
EQ = "bx-equipment"
def weapon(name, cost, wt, dmg, melee=True, missile=False, rng=(0, 0, 0), tags=(), slow=False, desc=""):
    sys_ = {"damage": dmg, "description": P(desc) if desc else "", "tags": [tag(t) for t in tags],
            "equipped": False, "save": "", "range": dict(zip(["short", "medium", "long"], rng)),
            "bonus": 0, "pattern": "transparent", "missile": missile, "melee": melee, "slow": slow,
            "counter": {"value": 0, "max": 0}, "cost": cost, "containerId": "",
            "quantity": {"value": 1, "max": 0}, "weight": wt, "itemslots": 2 if "Two-handed" in tags else 1}
    add(EQ, item(name, "weapon", sys_, f"{A}/weapon.png", EQ))

TWO = "Two-handed weapon: no shield, and the wielder always loses initiative."
weapon("Battle Axe", 7, 50, "1d8", tags=["Two-handed", "Slow"], slow=True, desc=TWO)
weapon("Club", 3, 50, "1d4", tags=["Blunt"])
weapon("Crossbow", 30, 50, "1d6", melee=False, missile=True, rng=(80, 160, 240), tags=["Two-handed"],
       desc="Fires quarrels (case of 30, 10 gp). Weight includes 30 quarrels.")
weapon("Dagger", 3, 10, "1d4", missile=True, rng=(10, 20, 30), desc="May be thrown.")
weapon("Flail", 7, 50, "1d8", tags=["Two-handed", "Slow", "Blunt"], slow=True, desc=TWO)
weapon("Hand Axe", 4, 30, "1d6", missile=True, rng=(10, 20, 30), desc="May be thrown.")
weapon("Javelin", 1, 10, "1d4", missile=True, rng=(30, 60, 90), desc="Light throwing spear.")
weapon("Lance", 5, 0, "1d6", desc="Mounted on open ground, a charge from over 20 yards deals double damage on a hit; otherwise used as a spear.")
weapon("Long Bow", 40, 30, "1d6", melee=False, missile=True, rng=(70, 140, 210), tags=["Two-handed"],
       desc="Fires arrows (quiver of 20, 5 gp). Weight includes 20 arrows.")
weapon("Mace", 5, 30, "1d6", tags=["Blunt"])
weapon("Pole Arm", 7, 150, "1d10", tags=["Two-handed", "Slow"], slow=True, desc=TWO)
weapon("Short Bow", 25, 30, "1d6", melee=False, missile=True, rng=(50, 100, 150), tags=["Two-handed"],
       desc="Fires arrows (quiver of 20, 5 gp). Weight includes 20 arrows.")
weapon("Short Sword", 7, 30, "1d6")
weapon("Silver Dagger", 30, 10, "1d4", missile=True, rng=(10, 20, 30), desc="Harms creatures hurt only by silver. May be thrown.")
weapon("Sling", 2, 20, "1d4", melee=False, missile=True, rng=(40, 80, 160), tags=["Blunt"],
       desc="Comes with 30 sling stones.")
weapon("Spear", 3, 30, "1d6", missile=True, rng=(20, 40, 60), desc="May be thrown.")
weapon("Staff", 2, 40, "1d4", tags=["Two-handed", "Slow", "Blunt"], slow=True, desc=TWO)
weapon("Sword", 10, 60, "1d8", desc="A normal sword.")
weapon("Two-handed Sword", 15, 150, "1d10", tags=["Two-handed", "Slow"], slow=True, desc=TWO)
weapon("Torch (as weapon)", 0, 0, "1d4", desc="A lit torch used as a club.")
weapon("Oil, Burning (thrown)", 2, 0, "1d8", melee=False, missile=True, rng=(10, 30, 50),
       desc="A lit flask of oil: 1d8 fire damage on a hit, and again the next round. A pool burns for 1 turn.")
weapon("Holy Water (thrown)", 25, 0, "1d8", melee=False, missile=True, rng=(10, 30, 50),
       desc="Harms undead only: 1d8 damage on a hit, and again the next round.")

def armour(name, ac, cost, wt, type_, desc=""):
    sys_ = {"type": type_, "ac": {"value": ac}, "aac": {"value": 19 - ac}, "description": P(desc) if desc else "",
            "tags": [], "equipped": False, "cost": cost, "containerId": "", "quantity": {"value": 1, "max": 0},
            "weight": wt, "itemslots": 2 if type_ == "heavy" else 1}
    add(EQ, item(name, "armor", sys_, f"{A}/armor.png", EQ))
armour("Leather Armour", 7, 20, 200, "light")
armour("Chain Mail", 5, 40, 400, "heavy")
armour("Plate Mail", 3, 60, 500, "heavy")
armour("Shield", 1, 10, 100, "shield", "Improves Armour Class by 1.")
armour("Barding", 5, 150, 0, "heavy", "Armour for a horse (AC 5).")

def gear(name, cost, desc="", qty=1, container=False, cap=0):
    if container:
        sys_ = {"description": P(desc) if desc else "", "tags": [], "cost": cost, "containerId": "",
                "quantity": {"value": 1, "max": 0}, "weight": 0, "itemslots": 1, "itemIds": []}
        add(EQ, item(name, "container", sys_, f"{A}/bag.png", EQ))
        return
    sys_ = {"treasure": False, "description": P(desc) if desc else "", "tags": [], "equipped": False,
            "cost": cost, "containerId": "", "quantity": {"value": qty, "max": 0}, "weight": 0, "itemslots": 1}
    add(EQ, item(name, "item", sys_, f"{A}/item.png", EQ))
gear("Backpack", 5, "Holds 400 coins of weight.", container=True)
gear("Sack, Large", 2, "Holds 600 coins of weight.", container=True)
gear("Sack, Small", 1, "Holds 200 coins of weight.", container=True)
gear("Saddle Bags", 0, "Hold 300 coins of weight.", container=True)
gear("Quiver of 20 Arrows", 5, qty=20)
gear("Case of 30 Quarrels", 10, qty=30)
gear("Silver-tipped Arrow", 5, "Harms creatures hurt only by silver.")
gear("Crowbar", 10)
gear("Flask of Oil", 2, "Fuels a lantern for 4 hours, or can be thrown as a fire weapon.")
gear("Garlic", 5, "Repels vampires.")
gear("Grappling Hook", 25)
gear("Hammer (small)", 2)
gear("Holy Symbol", 25, "Clerics need one to cast spells and Turn undead.")
gear("Holy Water (vial)", 25, "Harms undead; see the thrown weapon entry.")
gear("Iron Spikes (12)", 1, qty=12)
gear("Lantern", 10, "Lights a 30′ radius; burns one flask of oil every 4 hours.")
gear("Mirror (hand-size, steel)", 5)
gear("Rations, Iron (1 week)", 15, "Preserved food for one person for a week.")
gear("Rations, Standard (1 week)", 5, "Unpreserved food for one person for a week.")
gear("Rope (50′)", 1)
gear("Stakes (3) and Mallet", 3)
gear("Thieves' Tools", 25, "Needed to open locks and remove traps.")
gear("Tinder Box", 3, "Flint and steel.")
gear("Torches (6)", 1, "Each lights a 30′ radius for 1 hour.", qty=6)
gear("Water/Wine Skin", 1)
gear("Wine (1 quart)", 1)
gear("Wolfsbane (1 bunch)", 10, "Can drive off a lycanthrope struck with it.")
gear("Wooden Pole (10′)", 1)

# ---------------------------------------------------------------- monsters
MON = "bx-monsters"
raw = json.load(open(os.path.join(ROOT, "data", "monsters-raw.json")))

def dice(rng):
    """'2-12' -> '2d6'."""
    m = re.match(r"^\s*(\d+)\s*[-–]\s*(\d+)\s*$", rng or "")
    if not m:
        m1 = re.match(r"^\s*(\d+)\s*$", rng or "")
        if m1 and int(m1.group(1)) > 0:
            return m1.group(1)
        m2 = re.search(r"(\d+)\s*[-–]\s*(\d+)", rng or "")
        return dice(m2.group(0)) if m2 and m2.group(0) != (rng or "").strip() else None
    lo, hi = int(m.group(1)), int(m.group(2))
    if lo == 1:
        return f"1d{hi}"
    if (hi - lo + 1) in (3, 4, 6, 8, 10, 12, 20):
        return f"1d{hi - lo + 1}+{lo - 1}"
    if hi % lo == 0 and hi // lo in (2, 3, 4, 6, 8, 10, 12, 20):
        return f"{lo}d{hi // lo}"
    for k in range(1, lo + 1):
        span = hi - lo
        if span > 0 and span % k == 0 and (span // k + 1) in (2, 3, 4, 6, 8, 10, 12, 20):
            die = span // k + 1
            mod = lo - k
            return f"{k}d{die}" + (f"+{mod}" if mod else "")
    return f"1d{hi - lo + 1}+{lo - 1}"

def parse_hd(s):
    s0 = s or ""
    stars = s0.split("(")[0].count("*")
    t = s0.replace("*", "").strip()
    if t.startswith("½") or "hit point" in t or " hp" in t:
        return {"n": 0.5, "plus": 0, "minus": False, "stars": stars, "hd": "1d4", "text": s0}
    m = re.match(r"^(\d+)\s*([+-]\s*\d+)?", t)
    if not m:
        return None
    n = int(m.group(1)); mod = m.group(2).replace(" ", "") if m.group(2) else ""
    if mod.startswith("-") and int(mod[1:]) >= n and not (n == 1 and mod == "-1"):
        mod = ""  # a range of Hit Dice such as 3-7: use the lowest
    plus = int(mod) if mod else 0
    return {"n": n, "plus": plus, "minus": plus < 0, "stars": stars,
            "hd": f"{n}d8" + (mod if mod else ""), "text": s0}

def monster_thac0(h):
    v = h["n"] + (0.5 if h["plus"] > 0 else 0)
    if h["n"] < 1 or h["minus"]:
        v = min(v, 1)
    for top, th in [(1, 19), (2, 18), (3, 17), (4, 16), (5, 15), (6, 14), (7, 13), (9, 12), (11, 11),
                    (13, 10), (15, 9), (17, 8), (19, 7), (21, 6)]:
        if v <= top:
            return th
    return 5

XP_TABLE = [(1, 10, 3), (1.5, 15, 4), (2, 20, 5), (2.5, 25, 10), (3, 35, 15), (3.5, 50, 25), (4, 75, 50),
            (4.5, 125, 75), (5, 175, 125), (5.5, 225, 175), (6, 275, 225), (6.5, 350, 300), (7, 450, 400),
            (7.5, 550, 475), (8, 650, 550), (8.5, 775, 625), (10.5, 900, 700), (12.5, 1100, 800),
            (16.5, 1350, 950), (20.5, 2000, 1150)]
def monster_xp(h):
    if h["n"] < 1 or (h["n"] == 1 and h["minus"]):
        base, bonus = 5, 1
    elif h["n"] >= 21:
        extra = (h["n"] - 21) * 250
        base, bonus = 2500 + extra, 2000 + extra
    else:
        v = h["n"] + (0.5 if h["plus"] > 0 else 0)
        base, bonus = next((b, s) for top, b, s in XP_TABLE if v <= top)
    return base + bonus * h["stars"]

SAVE_CLASS = {"fighter": "fighter", "cleric": "cleric", "magic-user": "magic-user", "thief": "thief",
              "dwarf": "dwarf", "elf": "elf", "halfling": "halfling"}
def monster_saves(s, h):
    t = (s or "").strip().lower()
    if t.startswith("normal man") or not t or t in ("n/a", "variable"):
        if t in ("n/a", "variable") and h:
            lvl = max(1, round(h["n"]))
            return dict(zip(SAVE_KEYS, DC.band(lvl, DC.SAVES["fighter"])))
        return dict(zip(SAVE_KEYS, DC.NORMAL_MAN_SAVES))
    m = re.match(r"^([a-z\-]+)\s+(\d+|equal)", t)
    cls = SAVE_CLASS.get(m.group(1) if m else "", "fighter")
    lvl = int(m.group(2)) if m and m.group(2).isdigit() else max(1, round(h["n"]) if h else 1)
    return dict(zip(SAVE_KEYS, DC.band(lvl, DC.SAVES[cls])))

def first_int(s, default):
    m = re.search(r"-?\d+", s or "")
    return int(m.group(0)) if m else default

def appearing(s):
    s = (s or "").strip()
    m = re.match(r"^(.*?)\s*\((.*)\)\s*$", s)
    d_part, w_part = (m.group(1), m.group(2)) if m else (s, "")
    def split(p):
        bits = [b.strip() for b in re.split(r",\s*(?!\d{3})", p)]
        return bits[0], [b for b in bits[1:] if b]
    d_num, d_tr = split(d_part)
    w_num, w_tr = split(w_part)
    tr = []
    for t in d_tr + w_tr:
        if t not in tr:
            tr.append(t)
    def roll(x):
        if not x or x.strip() == "0":
            return ""
        r = dice(x.split()[0])
        return r or ""
    return roll(d_num), roll(w_num), ", ".join(tr)

def singular(word, count):
    w = word.strip()
    if count > 1 and w.endswith("s") and not w.endswith("ss"):
        w = w[:-1]
    return w[:1].upper() + w[1:]

def attack_items(att, dmg):
    att = (att or "").strip(); dmg = (dmg or "").strip()
    if att.lower() in ("nil", "none", "", "0"):
        return []
    alts_a = re.split(r"\s+or\s+", att)
    alts_d = re.split(r"\s+or\s+", dmg)
    out = []
    for ai, a in enumerate(alts_a):
        dd = alts_d[ai] if ai < len(alts_d) else ("" if ai > 0 else (alts_d[-1] if alts_d else ""))
        parts = [p.strip() for p in a.split("/") if p.strip()]
        parsed = []
        for p in parts:
            m = re.match(r"^(\d+)\s+(.+)$", p)
            parsed.append((int(m.group(1)), m.group(2)) if m else (1, p))
        dparts = [re.sub(r"\s*\(.*?\)|\s+each$", "", x).strip() for x in dd.split("/")]
        total = sum(c for c, _ in parsed)
        def conv(x):
            r = dice(x)
            return r if r else ""
        if len(dparts) == total and total > len(parsed):
            k = 0
            for c, nm in parsed:
                out.append((singular(nm, c), c, conv(dparts[k]), ai > 0)); k += c
        elif len(dparts) == len(parsed):
            for (c, nm), dp in zip(parsed, dparts):
                out.append((singular(nm, c), c, conv(dp), ai > 0))
        else:
            c, nm = parsed[0] if len(parsed) == 1 else (1, a)
            out.append((singular(nm, c) if len(parsed) == 1 else a[:1].upper() + a[1:], c, conv(dparts[0]) if dparts else "", ai > 0))
    return out

def weapon_doc(actor_id, name, count, dmg, idx, alt):
    name = name.strip()
    if name.startswith("+") or name.startswith("("):
        name = "Attack " + name
    name = name[:1].upper() + name[1:]
    _id = gid("mon-weapon", actor_id, str(idx), name)
    return {"_id": _id, "name": name, "type": "weapon", "img": f"{A}/weapon.png", "sort": 400000 + idx,
            "flags": {}, "effects": [], "folder": None, "ownership": {"default": 0}, "_stats": stats(),
            "_key": f"!actors.items!{actor_id}.{_id}",
            "system": {"description": "Alternative attack." if alt else "", "quantity": {"value": 1, "max": 0},
                       "weight": 0, "cost": 0, "containerId": "", "save": "", "equipped": False,
                       "range": {"short": 0, "medium": 0, "long": 0}, "pattern": "red" if alt else "green",
                       "damage": dmg or "", "bonus": 0, "tags": [], "slow": False, "missile": False, "melee": True,
                       "counter": {"value": count, "max": count}, "itemslots": 1}}

def clean(s):
    return re.sub(r"\s*\.\s\.\s\.\s*", "", s or "").strip(" .")

def monster(name, meta, F, page, note=""):
    hd_s = F.get("Hit Dice", "")
    h = parse_hd(hd_s) or {"n": 1, "plus": 0, "minus": False, "stars": 0, "hd": "1d8", "text": hd_s}
    ac_s = F.get("Armor Class", "9")
    ac = first_int(ac_s, 9)
    move = F.get("Move", "")
    mv = first_int(move, 0)
    mv_text = clean(move)
    for extra in ("Fly", "Swim"):
        if F.get(extra):
            mv_text += f" / {clean(F[extra])} {extra.lower()}ing" if extra == "Fly" else f" / {clean(F[extra])} swimming"
    for k, v in F.items():
        if k.startswith("Move") and k != "Move":
            mv = mv or first_int(v, 0)
            mv_text = (mv_text + " / " if mv_text else "") + f"{clean(v)} ({k[4:].strip(' ()/').lower() or 'move'})"
    morale_s = F.get("Morale", "")
    morale = first_int(morale_s, 12)
    d, w, tr = appearing(F.get("No. Appearing", ""))
    typ, _, align = meta.rpartition(",")
    align = align.strip() or meta
    typ = typ.strip()
    size = re.search(r"\(([^)]*)\)\s*$", hd_s)
    hp = max(1, int(h["n"] * 4.5) + h["plus"]) if h["n"] >= 1 else 2
    _id = gid(MON, name)
    xp = monster_xp(h)
    rows = [("Armour Class", ac_s), ("Hit Dice", hd_s), ("Move", mv_text), ("Attacks", clean(F.get("Attacks", ""))),
            ("Damage", F.get("Damage", "")), ("No. Appearing", F.get("No. Appearing", "")),
            ("Save As", F.get("Save As", "")), ("Morale", morale_s), ("Treasure Type", tr or "Nil"),
            ("Alignment", align), ("XP", str(xp))]
    if F.get("Spells"):
        rows.append(("Spells", F["Spells"]))
    table = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows if v)
    bio = (f"<p><em>{typ}</em></p><table>{table}</table>" + (P(note) if note else "") +
           P(f"Special abilities and full description: <strong>B/X Rules Omnibus, page {page}</strong>."))
    items = [weapon_doc(_id, n, c, dm, i, alt) for i, (n, c, dm, alt) in
             enumerate(attack_items(clean(F.get("Attacks", "")), F.get("Damage", "")))]
    spells = {"enabled": False}
    if F.get("Spells") and re.match(r"^[\d/]+$", F["Spells"]):
        spells = {"enabled": True}
        for i, n in enumerate(F["Spells"].split("/")):
            spells[str(i + 1)] = {"max": int(n)}
    doc = {
        "_id": _id, "name": name, "type": "monster", "img": "icons/svg/mystery-man.svg", "sort": 0,
        "system": {
            "retainer": {"enabled": False, "loyalty": 0, "wage": ""},
            "hp": {"hd": h["hd"], "value": hp, "max": hp},
            "ac": {"value": ac, "mod": 0}, "aac": {"value": 19 - ac, "mod": 0},
            "thac0": {"value": monster_thac0(h), "bba": 19 - monster_thac0(h), "mod": {"missile": 0, "melee": 0}},
            "saves": {k: {"value": v} for k, v in monster_saves(F.get("Save As", ""), h).items()},
            "movement": {"base": mv, "value": ""},
            "initiative": {"value": 0, "mod": 0}, "languages": {"value": []},
            "details": {"biography": bio, "alignment": align, "xp": xp, "specialAbilities": h["stars"],
                        "treasure": {"table": "", "type": tr}, "appearing": {"d": d, "w": w},
                        "morale": morale, "movement": mv_text},
            "attacks": clean(F.get("Attacks", "")), "spells": spells, "config": {},
        },
        "prototypeToken": {"name": name, "displayName": 20, "actorLink": False, "disposition": -1,
                           "displayBars": 20, "bar1": {"attribute": "hp"}, "lockRotation": True,
                           "texture": {"src": "icons/svg/mystery-man.svg", "fit": "contain"},
                           "width": 1, "height": 1},
        "items": items, "effects": [],
    }
    add(MON, doc, coll="actors")

def tidy_name(n):
    n = n.replace("*", "").replace("Doppleganger", "Doppelganger").replace("Wolly", "Woolly")
    n = re.sub(r"\s+,", ",", n).replace("  ", " ")
    return n.strip()

ELEM = [("Staff", "2", "8", "1-8", "Fighter 8"), ("Device", "0", "12", "2-16", "Fighter 12"),
        ("Conjured", "-2", "16", "3-24", "Fighter 16")]
seen = set()
for e in raw:
    base = tidy_name(e["name"])
    for sec in e["sections"]:
        F = {k: v for k, v in sec["fields"].items()}
        vars_ = [v for v in sec["variants"] if v != e["name"]]
        if base.startswith("Elemental"):
            for nm, ac, hd, dmg, sv in ELEM:
                G = {k: (v[0] if v else "") for k, v in F.items()}
                G.update({"Armor Class": ac, "Hit Dice": hd + "* (L)", "Damage": dmg, "Save As": sv,
                          "Morale": G.get("Morale") or "10"})
                if not G.get("Move"):
                    G["Move"] = G.get("Fly", "")
                monster(f"{base} ({nm})", e["meta"], G, e["page"],
                        "Elementals can be hit only by magic or magic weapons.")
            continue
        n = max(1, len(vars_))
        def pick(field, i):
            v = F.get(field, [])
            if field == "No. Appearing" and n > 1:
                joined = " ".join(v)
                parts = re.findall(r"\d[\d\-]*(?:,\s*[^()]+?)?\s*\([^)]*\)", joined)
                return parts[i] if i < len(parts) else (parts[-1] if parts else joined)
            if field == "Damage" and n > 1 and len(v) == 1 and " " in v[0] and "/" in v[0]:
                v = v[0].split()
            if not v:
                return ""
            if len(v) >= n:
                return v[i]
            return v[0] if len(v) == 1 else " ".join(v)
        for i in range(n):
            G = {k: pick(k, i) for k in F}
            if base == "Hawk, Giant":
                G["Morale"] = "8"
            nm = base if not vars_ else f"{base} ({vars_[i]})"
            if nm in seen:
                nm += " (2)"
            seen.add(nm)
            monster(nm, e["meta"], G, e["page"])

# ---------------------------------------------------------------- roll tables
TAB = "bx-tables"
def rolltable(name, formula, results, desc=""):
    _id = gid(TAB, name)
    res = []
    for i, (lo, hi, text) in enumerate(results):
        rid = gid(TAB, name, str(i))
        res.append({"_id": rid, "type": "text", "name": text, "img": "icons/svg/d20-black.svg",
                    "description": "", "weight": hi - lo + 1, "range": [lo, hi], "drawn": False,
                    "flags": {}, "_stats": stats(), "documentUuid": None,
                    "_key": f"!tables.results!{_id}.{rid}"})
    doc = {"_id": _id, "name": name, "img": "icons/svg/d20-grey.svg", "description": desc,
           "formula": formula, "replacement": True, "displayRoll": True, "sort": 0, "results": res}
    add(TAB, doc, coll="tables")

rolltable("Monster Reaction (2d6)", "2d6", [(2, 2, "Immediate attack"), (3, 5, "Hostile, possible attack"),
          (6, 8, "Uncertain, monster confused"), (9, 11, "No attack, monster leaves or considers offers"),
          (12, 12, "Enthusiastic friendship")],
          "Adjust by the Charisma of the character who speaks for the party.")
rolltable("Gem Values (d%)", "1d100", [(1, 20, "10 gp gem"), (21, 45, "50 gp gem"), (46, 75, "100 gp gem"),
          (76, 95, "500 gp gem"), (96, 100, "1,000 gp gem")])
rolltable("Jewellery Value", "3d6", [(3, 18, "Piece of jewellery worth 3d6 × 100 gp")],
          "Roll 3d6 and multiply by 100 for each piece's value in gp.")
rolltable("Retainer Reaction to Offer (2d6)", "2d6", [(2, 2, "Refuses, and spreads bad word: −1 to further offers in town"),
          (3, 5, "Refuses"), (6, 8, "Roll again"), (9, 11, "Accepts"), (12, 12, "Accepts, with +1 morale")],
          "Adjust by the hiring character's Charisma reaction adjustment.")
rolltable("Rest Healing (1d6)", "1d6", [(1, 2, "1 hp recovered"), (3, 4, "2 hp recovered"), (5, 6, "3 hp recovered")],
          "Each full day of complete rest.")

# ---------------------------------------------------------------- journal
JRN = "bx-rules"
def journal(name, pages):
    _id = gid(JRN, name)
    pg = []
    for i, (title, html) in enumerate(pages):
        pid = gid(JRN, name, title)
        pg.append({"_id": pid, "name": title, "type": "text", "title": {"show": True, "level": 1},
                   "text": {"format": 1, "content": html}, "sort": (i + 1) * 100000, "flags": {},
                   "ownership": {"default": -1}, "_stats": stats(), "image": {}, "video": {"controls": True, "volume": 0.5},
                   "src": None, "system": {}, "category": None,
                   "_key": f"!journal.pages!{_id}.{pid}"})
    add(JRN, {"_id": _id, "name": name, "pages": pg, "sort": 0, "categories": []}, coll="journal")

def tbl(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>"

setup = """
<p>This module adds 1981 <em>Basic and Expert</em> (B/X) content to the <strong>Old-School Essentials</strong> system. OSE is itself a restatement of B/X, so the system's core rules (saves, THAC0, initiative, encumbrance, morale) already match. This module supplies B/X classes, spells, equipment, monsters and tables.</p>
<h2>Recommended system settings</h2>
<ul>
<li><strong>Ascending AC:</strong> off. B/X uses descending Armour Class and the attack matrix, which equals THAC0.</li>
<li><strong>Initiative:</strong> Group (d6 per side). Individual initiative is the B/X optional rule.</li>
<li><strong>Encumbrance:</strong> Basic (armour-based movement) or Detailed (coin weights). Both match B/X; Detailed adds 80 coins for miscellaneous gear, exactly as B/X does.</li>
<li><strong>Morale:</strong> on if you use the optional B/X morale rule.</li>
<li><strong>Multiple classes:</strong> off. B/X has no multi-classing.</li>
<li><strong>Advanced hit dice:</strong> off.</li>
</ul>
<h2>Using the compendia</h2>
<ul>
<li><strong>B/X Classes:</strong> drag a class onto a character. Saves, THAC0, hit dice, spell slots, XP, titles and level-up come from the class's B/X tables. You'll be offered the class's abilities.</li>
<li><strong>B/X Class Abilities:</strong> thief skills read their chance from the class table at the thief's current level.</li>
<li><strong>B/X Spells:</strong> cleric and magic-user/elf lists, levels 1–6, plus the NPC-only higher level spells.</li>
<li><strong>B/X Equipment:</strong> B/X prices, weights in coins, variable weapon damage and missile ranges. Two-handed weapons are marked Slow, because in B/X their wielder always loses initiative.</li>
<li><strong>B/X Monsters:</strong> the monster list with stats, saves, THAC0 and XP calculated from the B/X tables. Each entry gives the page of the B/X Rules Omnibus for its full description.</li>
</ul>
"""

diffs = """
<p>Checked against the OSE system's built-in Classic Fantasy tables. Everything else matched.</p>
<ul>
<li><strong>Thief 5th level XP:</strong> 10,000 here (from the B/X Omnibus); OSE uses 9,600.</li>
<li><strong>Thief Hide in Shadows at 6th:</strong> 35% here; OSE uses 36%.</li>
<li><strong>Turning undead:</strong> indexed by undead type (Skeleton to Vampire) rather than by Hit Dice.</li>
<li><strong>Weapon qualities:</strong> OSE's Brace, Charge, Splash and Reload are not B/X rules and are not used. Two-handed weapons are marked Slow (always lose initiative), and clerics' weapons are marked Blunt.</li>
<li><strong>Weapon list:</strong> B/X has the flail (two-handed, 1d8) and lance, and no war hammer two-handed variants.</li>
<li><strong>Elf and halfling XP bonuses:</strong> elf 5% with STR 13 and INT 13, or 10% with STR 13 and INT 16; halfling 5% with STR or DEX 13, or 10% with both.</li>
<li><strong>Ability score adjustment:</strong> B/X lets a player lower some scores by 2 to raise a prime requisite by 1. Apply this by hand when creating a character.</li>
</ul>
"""

ATT_HEAD = ["Attacker"] + [str(x) for x in range(9, -4, -1)]
def matrix_row(label, thac0):
    return [label] + [str(min(20, max(2, thac0 - ac))) if thac0 - ac <= 20 else "20" for ac in range(9, -4, -1)]
att_rows = [matrix_row("Normal man", 20), matrix_row("F 1–3 · C/T 1–4 · MU 1–5", 19),
            matrix_row("F 4–6 · C/T 5–8 · MU 6–10", 17), matrix_row("F 7–9 · C/T 9–12 · MU 11–15", 14),
            matrix_row("F 10–12 · C/T 13–16 · MU 16+", 12), matrix_row("F 13–15 · C/T 17+", 10)]
xp_rows = [["Under 1", "5", "1"]] + [[l, str(b), str(s)] for l, b, s in [
    ("1", 10, 3), ("1+", 15, 4), ("2", 20, 5), ("2+", 25, 10), ("3", 35, 15), ("3+", 50, 25), ("4", 75, 50),
    ("4+", 125, 75), ("5", 175, 125), ("5+", 225, 175), ("6", 275, 225), ("6+", 350, 300), ("7", 450, 400),
    ("7+", 550, 475), ("8", 650, 550), ("8+", 775, 625), ("9 to 10+", 900, 700), ("11 to 12+", 1100, 800),
    ("13 to 16+", 1350, 950), ("17 to 20+", 2000, 1150), ("21+", 2500, 2000)]]
ref = ("<h2>Character attacks (roll needed to hit AC)</h2>" + tbl(ATT_HEAD, att_rows) +
       "<p>Dwarves, elves and halflings attack as fighters; thieves as clerics.</p>"
       "<h2>Ability score adjustments</h2>" +
       tbl(["Score", "Adjustment", "Dex initiative (optional)", "Cha reactions", "Max retainers", "Retainer morale"],
           [["3", "−3", "−2", "−2", "1", "4"], ["4–5", "−2", "−1", "−1", "2", "5"], ["6–8", "−1", "−1", "−1", "3", "6"],
            ["9–12", "0", "0", "0", "4", "7"], ["13–15", "+1", "+1", "+1", "5", "8"], ["16–17", "+2", "+1", "+1", "6", "9"],
            ["18", "+3", "+2", "+2", "7", "10"]]) +
       "<p>The adjustment column applies to Strength (melee hit, damage, opening doors), Dexterity (missile hit, AC, as a bonus to AC), Constitution (hit points per die) and Wisdom (saves against magic).</p>"
       "<h2>XP for monsters</h2>" + tbl(["Hit Dice", "Base XP", "Per asterisk"], xp_rows) +
       "<p>Above 21 HD, add 250 to both columns per extra Hit Die.</p>"
       "<h2>Encumbrance and movement</h2>" +
       tbl(["Load", "Normal (per turn)", "Encounter (per round)"],
           [["Up to 400 cn, or unarmoured", "120′", "40′"], ["401–600 cn, or leather armour", "90′", "30′"],
            ["601–800 cn, or metal armour", "60′", "20′"], ["801–1,600 cn, or metal armour and treasure", "30′", "10′"]]))
journal("81 Basic on Old-School Essentials", [("Setup and use", setup), ("Rule differences from OSE", diffs),
                                                 ("Quick reference", ref)])

# ---------------------------------------------------------------- write
if os.path.exists(OUT):
    shutil.rmtree(OUT)
for pack, docs in packs.items():
    os.makedirs(f"{OUT}/{pack}", exist_ok=True)
    for d in docs:
        fn = re.sub(r"[^A-Za-z0-9]+", "_", d["name"]).strip("_") + "_" + d["_id"] + ".json"
        json.dump(d, open(f"{OUT}/{pack}/{fn}", "w"), indent=2, ensure_ascii=False)
for pack, docs in packs.items():
    print(pack, len(docs))
