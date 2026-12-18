# Class progression data from the 1981 B/X class tables (pages 10–11 of the B/X Rules Omnibus),
# saving throw tables (page 55) and Character Attacks matrix (page 57).

def band(level, bands):
    for top, value in bands:
        if level <= top:
            return value
    return bands[-1][1]

SAVES = {
    "fighter": [(3, [12, 13, 14, 15, 16]), (6, [10, 11, 12, 13, 14]), (9, [8, 9, 10, 10, 12]),
                (12, [6, 7, 8, 8, 10]), (15, [4, 5, 6, 5, 8]), (99, [2, 3, 4, 3, 6])],
    "cleric": [(4, [11, 12, 14, 16, 15]), (8, [9, 10, 12, 14, 12]), (12, [6, 7, 9, 11, 9]),
               (16, [3, 5, 7, 8, 7]), (99, [2, 2, 4, 6, 5])],
    "magic-user": [(5, [13, 14, 13, 16, 15]), (10, [11, 12, 11, 14, 12]), (15, [8, 9, 8, 11, 8]),
                   (99, [4, 5, 4, 7, 3])],
    "thief": [(4, [13, 14, 13, 16, 15]), (8, [12, 13, 11, 14, 13]), (12, [10, 11, 9, 12, 10]),
              (16, [8, 9, 7, 10, 8]), (99, [5, 6, 5, 8, 5])],
    "dwarf": [(3, [8, 9, 10, 13, 12]), (6, [6, 7, 8, 10, 10]), (9, [4, 5, 6, 7, 8]), (12, [2, 3, 4, 4, 6])],
    "elf": [(3, [12, 13, 13, 15, 15]), (6, [10, 11, 11, 13, 12]), (9, [8, 9, 9, 10, 10]), (10, [6, 7, 8, 8, 8])],
}
SAVES["halfling"] = SAVES["dwarf"]
NORMAL_MAN_SAVES = [14, 15, 16, 17, 18]

THAC0 = {
    "fighter": [(3, 19), (6, 17), (9, 14), (12, 12), (15, 10), (18, 8), (99, 6)],
    "cleric": [(4, 19), (8, 17), (12, 14), (16, 12), (99, 10)],
    "magic-user": [(5, 19), (10, 17), (15, 14), (99, 12)],
}
THAC0["thief"] = THAC0["cleric"]
for k in ("dwarf", "elf", "halfling"):
    THAC0[k] = THAC0["fighter"]

# (title, xp, hit dice, spell slots by spell level)
CLASSES = {
    "Cleric": {
        "key": "cleric", "table": "cleric", "hitDie": "1d6", "maxSpellLevel": 5, "spellList": "Cleric",
        "prime": ["wis"], "req": {}, "demihuman": False,
        "languages": ["Common", "Alignment language"],
        "armour": ["leather", "chain", "plate", "shield"], "armourText": "Any armour and shields",
        "weapons": ["Blunt"], "weaponsText": "Blunt weapons only (no edged weapons): club, flail, mace, sling, staff, war hammer",
        "levels": [
            ("Acolyte", 0, "1d6", []), ("Adept", 1500, "2d6", [1]), ("Priest", 3000, "3d6", [2]),
            ("Vicar", 6000, "4d6", [2, 1]), ("Curate", 12000, "5d6", [2, 2]), ("Elder", 25000, "6d6", [2, 2, 1, 1]),
            ("Bishop", 50000, "7d6", [2, 2, 2, 1, 1]), ("Lama", 100000, "8d6", [3, 3, 2, 2, 1]),
            ("Matriarch/Patriarch", 200000, "9d6", [3, 3, 3, 2, 2]),
            ("Matriarch/Patriarch", 300000, "9d6+1", [4, 4, 3, 3, 2]),
            ("Matriarch/Patriarch", 400000, "9d6+2", [4, 4, 4, 3, 3]),
            ("Matriarch/Patriarch", 500000, "9d6+3", [5, 5, 4, 4, 3]),
            ("Matriarch/Patriarch", 600000, "9d6+4", [5, 5, 5, 4, 4]),
            ("Matriarch/Patriarch", 700000, "9d6+5", [6, 5, 5, 5, 4]),
        ],
    },
    "Dwarf": {
        "key": "dwarf", "table": "dwarf", "hitDie": "1d8", "maxSpellLevel": 1, "spellList": "",
        "prime": ["str"], "req": {"con": 9}, "demihuman": True,
        "languages": ["Common", "Dwarvish", "Alignment language", "Gnomish", "Kobold", "Goblin"],
        "armour": ["leather", "chain", "plate", "shield"], "armourText": "Any armour and shields",
        "weapons": [], "weaponsText": "Any small or normal-sized weapon; not long bows or two-handed swords",
        "levels": [
            ("Dwarven Veteran", 0, "1d8", []), ("Dwarven Warrior", 2200, "2d8", []),
            ("Dwarven Swordmaster", 4400, "3d8", []), ("Dwarven Hero", 8800, "4d8", []),
            ("Dwarven Swashbuckler", 17000, "5d8", []), ("Dwarven Myrmidon", 35000, "6d8", []),
            ("Dwarven Champion", 70000, "7d8", []), ("Dwarven Superhero", 140000, "8d8", []),
            ("Dwarven Lord/Lady", 270000, "9d8", []), ("Dwarven Lord/Lady", 400000, "9d8+3", []),
            ("Dwarven Lord/Lady", 530000, "9d8+6", []), ("Dwarven Lord/Lady", 660000, "9d8+9", []),
        ],
    },
    "Elf": {
        "key": "elf", "table": "elf", "hitDie": "1d6", "maxSpellLevel": 5, "spellList": "Magic-User",
        "prime": ["str", "int"], "req": {"int": 9}, "demihuman": True,
        "languages": ["Common", "Elvish", "Alignment language", "Orcish", "Hobgoblin", "Gnoll"],
        "armour": ["leather", "chain", "plate", "shield"], "armourText": "Any armour and shields",
        "weapons": [], "weaponsText": "Any weapon",
        "levels": [
            ("Medium/Veteran", 0, "1d6", [1]), ("Seer/Warrior", 4000, "2d6", [2]),
            ("Conjuror/Swordsman", 8000, "3d6", [2, 1]), ("Magician/Hero", 16000, "4d6", [2, 2]),
            ("Enchanter/Swashbuckler", 32000, "5d6", [2, 2, 1]), ("Warlock/Myrmidon", 64000, "6d6", [2, 2, 2]),
            ("Sorcerer/Champion", 120000, "7d6", [3, 2, 2, 1]), ("Necromancer/Superhero", 250000, "8d6", [3, 3, 2, 2]),
            ("Wizard/Lord", 400000, "9d6", [3, 3, 3, 2, 1]), ("Wizard/Lord", 600000, "9d6+2", [3, 3, 3, 3, 2]),
        ],
    },
    "Fighter": {
        "key": "fighter", "table": "fighter", "hitDie": "1d8", "maxSpellLevel": 1, "spellList": "",
        "prime": ["str"], "req": {}, "demihuman": False,
        "languages": ["Common", "Alignment language"],
        "armour": ["leather", "chain", "plate", "shield"], "armourText": "Any armour and shields",
        "weapons": [], "weaponsText": "Any weapon",
        "levels": [
            ("Veteran", 0, "1d8", []), ("Warrior", 2000, "2d8", []), ("Swordmaster", 4000, "3d8", []),
            ("Hero", 8000, "4d8", []), ("Swashbuckler", 16000, "5d8", []), ("Myrmidon", 32000, "6d8", []),
            ("Champion", 64000, "7d8", []), ("Superhero", 120000, "8d8", []), ("Lord/Lady", 240000, "9d8", []),
            ("Lord/Lady", 360000, "9d8+2", []), ("Lord/Lady", 480000, "9d8+4", []),
            ("Lord/Lady", 600000, "9d8+6", []), ("Lord/Lady", 720000, "9d8+8", []),
            ("Lord/Lady", 840000, "9d8+10", []),
        ],
    },
    "Halfling": {
        "key": "halfling", "table": "halfling", "hitDie": "1d6", "maxSpellLevel": 1, "spellList": "",
        "prime": ["str", "dex"], "req": {"dex": 9, "con": 9}, "demihuman": True,
        "languages": ["Common", "Halfling", "Alignment language"],
        "armour": ["leather", "chain", "plate", "shield"], "armourText": "Any armour cut down to size, and shields",
        "weapons": [], "weaponsText": "Any weapon cut down to size; not long bows or two-handed swords",
        "levels": [
            ("Halfling Veteran", 0, "1d6", []), ("Halfling Warrior", 2000, "2d6", []),
            ("Halfling Swordmaster", 4000, "3d6", []), ("Halfling Hero", 8000, "4d6", []),
            ("Halfling Swashbuckler", 16000, "5d6", []), ("Halfling Myrmidon", 32000, "6d6", []),
            ("Halfling Champion", 64000, "7d6", []), ("Halfling Sheriff", 120000, "8d6", []),
        ],
    },
    "Magic-User": {
        "key": "magic-user", "table": "magic-user", "hitDie": "1d4", "maxSpellLevel": 6, "spellList": "Magic-User",
        "prime": ["int"], "req": {}, "demihuman": False,
        "languages": ["Common", "Alignment language"],
        "armour": ["none"], "armourText": "None; no shields",
        "weapons": ["Dagger", "Staff"], "weaponsText": "Dagger or staff only",
        "levels": [
            ("Medium", 0, "1d4", [1]), ("Seer", 2500, "2d4", [2]), ("Conjuror", 5000, "3d4", [2, 1]),
            ("Magician", 10000, "4d4", [2, 2]), ("Enchanter", 20000, "5d4", [2, 2, 1]),
            ("Warlock", 40000, "6d4", [2, 2, 2]), ("Sorcerer", 80000, "7d4", [3, 2, 2, 1]),
            ("Necromancer", 150000, "8d4", [3, 3, 2, 2]), ("Wizard", 300000, "9d4", [3, 3, 3, 2, 1]),
            ("Wizard", 450000, "9d4+1", [3, 3, 3, 3, 2]), ("Wizard", 600000, "9d4+2", [4, 3, 3, 3, 2, 1]),
            ("Wizard", 750000, "9d4+3", [4, 4, 3, 3, 3, 2]), ("Wizard", 900000, "9d4+4", [4, 4, 4, 3, 3, 3]),
            ("Wizard", 1050000, "9d4+5", [4, 4, 4, 4, 3, 3]),
        ],
    },
    "Thief": {
        "key": "thief", "table": "thief", "hitDie": "1d4", "maxSpellLevel": 1, "spellList": "",
        "prime": ["dex"], "req": {}, "demihuman": False,
        "languages": ["Common", "Alignment language"],
        "armour": ["leather"], "armourText": "Leather armour only; no shields",
        "weapons": [], "weaponsText": "Any weapon",
        "stealth": ["Open Locks", "Find or Remove Traps", "Pick Pockets", "Move Silently",
                    "Climb Sheer Surfaces", "Hide in Shadows", "Hear Noise"],
        "levels": [
            ("Apprentice", 0, "1d4", []), ("Footpad", 1200, "2d4", []), ("Robber", 2400, "3d4", []),
            ("Burglar", 4800, "4d4", []), ("Cutpurse", 10000, "5d4", []), ("Sharper", 20000, "6d4", []),
            ("Pilferer", 40000, "7d4", []), ("Thief", 80000, "8d4", []), ("Master Thief", 160000, "9d4", []),
            ("Master Thief", 280000, "9d4+2", []), ("Master Thief", 400000, "9d4+4", []),
            ("Master Thief", 520000, "9d4+6", []), ("Master Thief", 640000, "9d4+8", []),
            ("Master Thief", 760000, "9d4+10", []),
        ],
    },
}

# Thieves' abilities, page 11: OL, F/RT, PP, MS, CS, HS, HN
THIEF_SKILLS = [
    (15, 10, 20, 20, 87, 10, "1-2"), (20, 15, 25, 25, 88, 15, "1-2"), (25, 20, 30, 30, 89, 20, "1-3"),
    (30, 25, 35, 35, 90, 25, "1-3"), (35, 30, 40, 40, 91, 30, "1-3"), (45, 40, 45, 45, 92, 35, "1-3"),
    (55, 50, 55, 55, 93, 45, "1-4"), (65, 60, 65, 65, 94, 55, "1-4"), (75, 70, 75, 75, 95, 65, "1-4"),
    (85, 80, 85, 85, 96, 75, "1-4"), (95, 90, 95, 95, 97, 85, "1-5"), (96, 95, 105, 96, 98, 90, "1-5"),
    (97, 97, 115, 98, 99, 95, "1-5"), (99, 99, 125, 99, 99, 99, "1-5"),
]

# Clerics vs. Undead, page 10
UNDEAD = [("sk", "Skeleton"), ("zo", "Zombie"), ("gh", "Ghoul"), ("wi", "Wight"), ("wr", "Wraith"),
          ("mu", "Mummy"), ("sp", "Spectre"), ("va", "Vampire")]
TURNING = [
    ["7", "9", "11", "-", "-", "-", "-", "-"],
    ["T", "7", "9", "11", "-", "-", "-", "-"],
    ["T", "T", "7", "9", "11", "-", "-", "-"],
    ["D", "T", "T", "7", "9", "11", "-", "-"],
    ["D", "D", "T", "T", "7", "9", "11", "-"],
    ["D", "D", "D", "T", "T", "7", "9", "11"],
    ["D", "D", "D", "D", "T", "T", "7", "9"],
    ["D", "D", "D", "D", "D", "T", "T", "7"],
    ["D", "D", "D", "D", "D", "D", "T", "T"],
    ["D", "D", "D", "D", "D", "D", "D", "T"],
] + [["D"] * 8] * 4
