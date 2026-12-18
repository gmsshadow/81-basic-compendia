# 81 Basic Compendia for Old-School Essentials (Foundry VTT)

A content module for the **Old-School Essentials** game system (`ose`, version 3.7.0 or later) on
Foundry VTT V13–V14. It adds 1981 *Basic and Expert* (B/X) content so the OSE system can run
B/X as written. No separate game system is needed: OSE is a restatement of B/X, and its core rules
(saves, THAC0, initiative, encumbrance, morale) already match.

## Install

1. In Foundry's *Add-on Modules* tab choose *Install Module* and paste this manifest URL:
   `https://raw.githubusercontent.com/gmsshadow/81-basic-compendia/refs/heads/main/module.json`
   (or unzip a release zip into `Data/modules/` so the path is `Data/modules/81-basic-compendia/module.json`).
2. Install the **Old-School Essentials** system (3.7.0+) from Foundry's system browser.
3. Restart Foundry, open an OSE world, and enable **81 Basic Compendia** in *Manage Modules*.
4. Open the *81 Basic Rules Guide* compendium first: it lists the recommended system settings.

## Compendia

| Pack | Contents |
| --- | --- |
| 81 Basic Rules Guide | Setup, recommended settings, rule differences from OSE, quick reference tables |
| 81 Basic Classes | Cleric, Dwarf, Elf, Fighter, Halfling, Magic-User, Thief, with B/X XP, HD, saves, THAC0, titles, spell slots, thief skills and turning tables |
| 81 Basic Class Abilities | 28 abilities, linked to the classes (thief skills read their chance from the class table) |
| 81 Basic Spells | 34 cleric and 72 magic-user/elf spells, plus 8 NPC-only higher level spells |
| 81 Basic Equipment | Weapons (variable damage, ranges, weights), armour and adventuring gear at B/X prices |
| 81 Basic Monsters | 281 monster actors (including dragon age, elemental and roc variants) with stats, saves, THAC0, XP, treasure type and attacks |
| 81 Basic Tables | Reaction, retainer offer, gem value, jewellery value and rest healing tables |

Monster and spell entries carry full game statistics and short original summaries. Each monster names the
page of the *B/X Rules Omnibus* where its full description is found.

## Building

- `src/packs/` holds the JSON source of every compendium; `packs/` holds the compiled LevelDB packs.
- `tools/build.py` regenerates `src/packs/` from `tools/data_classes.py`, `tools/data_spells.py` and
  `data/monsters-raw.json` (monster stat blocks extracted from the B/X Rules Omnibus).
- `npm install`, then `npm run all` (build + compile) or `npm run compile` after editing JSON by hand.
- The manifest URL installs straight from `main` (the download is the branch archive). Raise `version` in
  `module.json` when you change anything, so Foundry offers the update. Publishing a GitHub release also builds a
  standalone zip via `.github/workflows/release.yml`.

## Notice

Fan-made content for personal use. Dungeons & Dragons is a trademark of Wizards of the Coast.
Old-School Essentials is a trademark of Necrotic Gnome; this module is not affiliated with or endorsed by
either. It requires the Old-School Essentials system and does not include any of its content.
