# Booklet cross-check entries (2026-12-11)

## What was added

`catalogue/data/booklet_crosscheck.json` has 17 entries for booklet scenarios that had no catalogue entry marked as in the booklet. They close item T5 of `review/tactica_voidis_scan_2026-12-11.md`.

Each entry quotes the booklet's own Scenarios-section paragraphs (Forces, Battlezone, Set-up, First Turn, Special Rules, Game Length, Victory Conditions) under `special_rules` and `forces`. The wording is unchanged. Daemon Blockade is taken from the Daemon Blockade paragraphs inside the Blockade Run section. The main Blockade Run and Convoy entries stop before their variant paragraphs, and Cruiser Clash keeps its main Forces, not the alternative.

The entries are: Cruiser Clash, The Bait, Chance Encounter, The Raiders, Blockade Run, Daemon Blockade (variant), Convoy, Rearguard Attack, Navigate the Storm, Destroy the Docks, Exterminatus!, Alien Intervention, Surprise Attack, Planetary Assault, Escalating Engagement, Fleet Engagement and Macharia's End.

Not added: Above Belis Corona (a booklet variant of Destroy the Docks), Abaddon's 13th Black Crusade, Craftworld Assault, and the XR matched-play set. Pelucidar, Gauntlet and Parol's Bait already had entries.

## Items for Ciarán

**B1. Generic and factions fields.** What: every entry has `generic: yes`, and `factions_required` copies the start of the booklet's Forces text. I did not check each Forces paragraph for a faction limit. Why: the generic flag is a judgement, and the booklet does not give one for each scenario. Proposed: accept the flags after a quick read of the Forces lines, or tell me which ones to change. Decision:

**B2. Diagrams.** What: 16 of the 17 booklet sections have a deployment diagram. Each entry is marked `diagram: simple`, but the diagram images are not copied into the catalogue. Why: the diagrams are the booklet's own images, and the catalogue holds text only. Proposed: leave them as references to the booklet. Decision:

**B3. Author and page fields.** What: the booklet gives no author for these scenarios, so `author` reads "Not stated in the booklet". The `pages` field names the booklet section rather than a page number, because the booklet's Markdown has no page numbers. Why: the catalogue format asks for both. Proposed: keep as they are. Decision:

## Changes

- `catalogue/data/booklet_crosscheck.json`: new file, 17 entries.
- `catalogue/scenarios.json` and `catalogue/scenarios.md` rebuilt (233 entries in total).
