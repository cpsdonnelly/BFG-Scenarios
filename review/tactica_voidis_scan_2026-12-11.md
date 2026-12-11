# Tactica Voidis: scan of the text-image pages for uncatalogued scenarios (2026-12-11)

## What was checked

All 176 scenario headings on the Tactica Voidis pages with OCR (PDF p.13 to 310) were matched to a catalogue entry, a booklet scenario, or a duplicates-table row. The Tactica copies of Points of Interest, Star Fort Assault and Patrol War were already in the catalogue, and the BBGM batch covers 42 to 55.

Result: almost every heading is accounted for. Three scenarios were not in the catalogue as separate entries.

1. Scenario 164, "Pirate Hulks" (printed p.259, PDF p.260). This is a revised copy of Warp Rift 28's Scenario 2. It is now catalogued as `tv-pirate-hulks-revised`, with a cross-reference on `wr-pirate-hulks-scenario-2`.
2. Scenario 103, Medusa V (printed p.173, PDF p.174). This is the same scenario as Fanatic Online 69 (Planet Fall), which is already catalogued as `fo69-planet-fall`. The battlezone text is identical. The duplicates table row is updated.
3. Scenario 176, Battles in the Warp (printed p.273, PDF p.274). This is Warp Rift 30's article by Dan Lee, reprinted with about 96% word overlap (the duplicates table's re-measure; an earlier OCR estimate of 50% was low). It is not catalogued. Shelved (T4).

The headings, source lines and opening lines were read from OCR for every page. Rendered images were checked for Tactica PDF p.75 and p.84 and for Warp Rift 26 pages 33 to 35. Tactica PDF p.25 and p.260 have been read from OCR only (see T3).

## Items for Ciarán

**T1. Scenario 164: source attribution (resolved).** What: the first OCR read the source line as "Warp Rift #26". The page image shows "SOURCE | WARP RIFT #28", so Tactica agrees with the Warp Rift 28 citation. The earlier note that Tactica cited issue 26 was an OCR error. Why: none now. Decision: none needed.

**T2. Scenario 164: revised text.** What: Tactica adds an introduction ("A short mini-scenario to be played while waiting for, or between, games"), a worked example ("The first game used 9 fighters, 9 bombers and 3 Firestorms on each side"), and a victory paragraph about boarding ("You can also try taking the enemy hulk by boarding actions, adding assault boat counters and modifying hit and run attacks into some kind of boarding action"). Warp Rift 28 has no boarding victory text. The set-up, the hull values and the elite-squadron fighter rules match Warp Rift 28. The boarding rules are not defined in the scenario. Why: the wording was revised, and it is not clear whether the rules were. Proposed: keep both entries and do not merge them. Decision:

**T3. Scenario 164: image check (done).** What: the page image was checked. The source line reads Warp Rift #28, which corrects the OCR. The victory paragraph (boarding actions) is confirmed by the image and is recorded in T2. The Scenario Nine page (PDF p.25, The Bait) was also checked by image and matches the booklet's Forces (up to 750 points, pursuing up to 500, pursued up to 250 initially). Remaining OCR-only numbers are noted in the catalogue entry. Decision: none needed.

**T4. Battles in the Warp (Warp Rift 30 and Tactica 176).** What: Tactica's copy is a reprint, not a revision (about 96% word overlap). Also: the content index calls Warp Rift 30's article a "rules variant". Tactica prints it as Scenario 176 with a battlezone, set-up and victory section. Why: it is unclear whether a rules variant with a set-up belongs in the scenario catalogue. Proposed: catalogue it as a scenario with the type "small-game" once you confirm it counts. Decision:

**T5. Booklet originals with no catalogue entry.** What: the booklet has these scenarios, and the checklist marks them as in the booklet, but the catalogue has no `in_booklet: yes` entry for them: Rearguard Attack, Alien Intervention, Daemon Blockade, Navigate the Storm, Macharia's End, The Raiders, Cruiser Clash, Chance Encounter, Surprise Attack, Convoy, Blockade Run, The Bait, Planetary Assault, Exterminatus!, Fleet Engagement, and Above Belis Corona. Only Pelucidar is marked `yes`. Why: the standing rules ask for a short booklet entry for each booklet scenario, and that has not been done. Proposed: add short cross-check entries, which need no pick, in a later batch. Decision:

**T6. Ork raid pages (resolved by image check).** What: the four Tactica pages (PDF p.261, 262, 272 and 273) were checked by image. Each shows its own heading and the source line Warp Rift #28 or #29: "ORK CONVOY RAID" and "ORK STATION RAID" (Warp Rift 28), "ORK TWIN RAIDS ONE" and "ORK TWIN RAIDS TWO" (Warp Rift 29). Tactica also prints "PLANETARY ASSAULT" (Warp Rift #29, OCR). So the titles are printed in Tactica, though the Warp Rift 29 text itself says "First and Second Scenario". The four Warp Rift entries have notes saying so. Decision: none needed.

**T7. Warp Rift 27, page 31 ("Jump Gate Anomaly").** What: this page has no text layer, and its OCR shows a title and a map label only. It is outside the Tactica scan. Why: it may be a scenario that is not in the catalogue. Proposed: check it in the Warp Rift 27 pass. Decision:

## Closing list of changes

- `catalogue/data/tactica_voidis_scan.json`: new entry `tv-pirate-hulks-revised`.
- `catalogue/data/warp_rift.json`: a cross-reference added to the notes of `wr-pirate-hulks-scenario-2`.
- `catalogue/duplicates_tactica_voidis.md`: three rows updated (Planet Fall, Pirate Hulks, and the Medusa V row, which records the battlezone check).
- `catalogue/scenarios.json` and `catalogue/scenarios.md` rebuilt (216 entries).
