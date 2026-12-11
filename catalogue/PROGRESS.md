# Phase 1 progress

## Step 1: content index (`content_index.md`)

| Publication folder | Files | Indexed |
|---|---|---|
| Advanced_Tournament_Nemesis_Starblade | 4 | done |
| Annual_2002_Invasion | 3 | done |
| BFG_Magazine | 22 (19 issues, Old 12, Scenario Listing, xlsx index) | done |
| Fanatic_Magazine | 17 | done |
| Fanatic_Online | 34 | done |
| Project_Distant_Darkness | 3 | done |
| Warp_Rift | 50 | done |
| Warp_Storm_Planet_Killer | 3 (Warp Storm in two parts) | done |
| Tactica_Voidis | 1 (317 pages, image only; OCR of every page now in `ocr_pages/Tactica_Voidis/`) | contents page checked; pages not indexed yet (not done page by page; reprints matched by title) (see `duplicates_tactica_voidis.md`) |

## Step 0: duplicate check (see CLAUDE.md)

Contents-page check against the rest of the library, publication by publication.

| Publication | Duplicate check |
|---|---|
| Tactica Voidis | done: `catalogue/duplicates_tactica_voidis.md` (202 listed; 3 new, none else outside the library; text of reprints compared 2026-12-11 by OCR word, trigram and number overlap: every compared row is a reprint except the revised Pirate Hulks and the BBGM edits) |
| BFG Advanced Scenarios vs Tournament Pack | done in the catalogue (each Advanced scenario cross-references its Tournament Pack original) |
| 2002 Annual vs Warp Storm | done in the catalogue (Convoy Variants, Space Marine scenarios) |
| Fanatic Online 04 vs Fanatic Magazine 7 (Privateer) | noted in the content index |
| Booklet scenarios | flagged `in_booklet` in the catalogue and index |
| Fanatic Magazine 7 / Fanatic Online 04 (Privateer) | done 2026-12-10: same article in both files; compared by section, not word by word. Damocles Part II scenarios and Battle Over Kotol not found by title in the Tactica Voidis contents text |
| BFG Magazine 11-19 | done 2026-12-10: 'Old Battlefleet Gothic Magazine 12' is a second scan of issue 12 (same articles, checked page by page in the index); Tactica Voidis map used for every reprint; text not compared |
| Everything else (BFG Magazine, Warp Rift, Fanatic, Distant Darkness, Starblade, Nemesis, Invasion, Planet Killer) | not checked systematically; do it as each is catalogued, using the Tactica Voidis list as a map of what reprints what |

Tactica Voidis shows where to look: it reprints Armada, Blue Book, Advanced Scenarios, Tournament Pack, BFG Magazine 4-19, Book of Nemesis, Fanatic Online, Invasion, Planet Killer, Distant Darkness, Starblade, Warp Rift 5-50 and Warp Storm. Its three new scenarios are Points of Interest, Star Fort Assault and Patrol War (section "BFG BBGM", added in version 1.1).

## Step 2: scenario catalogue

Source of truth: `catalogue/data/*.json` (one file per publication) and `catalogue/shortlist.json`.
`python3 tools/build_scenarios.py` validates them and writes `scenarios.json` and `scenarios.md`.

| Publication | Entries | Done |
|---|---|---|
| BFG Advanced Scenarios | 6 | done |
| Tournament Mission Pack | 18 | done |
| Book of Nemesis | 13 | done |
| Starblade | 9 | done |
| 2002 Annual and Invasion | 11 | done |
| BFG Magazine 1-10 | 19 | done |
| BFG Magazine 11-19 | 21 (`data/bfg_mag_c.json`) | done 2026-12-10: all 13 checklist rows mapped; Magazine 11 and 15 have no scenarios; shelved items in `review/bfg_magazine_11-19_review.md` |
| Fanatic Magazine and Fanatic Online | 11 (`data/fanatic_batch.json`; Battle Over Kotol counted once) | done 2026-12-10 (Fanatic Magazine 1, 3, 7 and Online 26, 27, 28, 34, 53, 69); Magazines 3-6, 8-10 hold no scenarios by the index |
| Project Distant Darkness | 28 (`data/distant_darkness.json`: Main 9, Chapter I 12, Chapter II 7) | done 2026-12-11; all 16 Tactica Voidis rows are title duplicates (text not compared; no text layer), Chapter I not in Tactica Voidis; shelved items in `review/distant_darkness_review.md` (DD1-DD33) |
| Warp Storm and Planet Killer | 10 (`data/warp_storm_planet_killer.json`: Warp Storm 4, Planet Killer 1 6) | done 2026-12-11; Convoy Run Variants already in the Annual entry; shelved items in `review/warp_storm_planet_killer_review.md` (WSPK1-19) |
| Warp Rift | 55 (`data/warp_rift.json`) | done 2026-12-11; issues 5-50 as indexed; shelved items in `review/warp_rift_review.md`; Tactica Voidis rows checked for title only (text not compared) |
| Tactica Voidis (3 new scenarios) | 3 | done (tv-points-of-interest, tv-star-fort-assault, tv-patrol-war); rest of the book is reprints, see `duplicates_tactica_voidis.md` |
| Shortlist and review | 13 picks (`shortlist.json`) | done 2026-12-11; `review/shortlist_review.md`; render check of `scenarios.md` done (Chromium, 1120px, no single-word cell wraps); waiting for the owner's picks |

## Notes for later sessions

- Pages with no text layer are not blank: OCR is in `ocr_pages/<publication>/<file>.pNNN.txt` (399 pages). Check it and the rendered page. Audited against the content index: only Tournament Pack A6/B1/B2 (pp.9-11) hold scenario rules among them; Warp Rift 18 p.38 is the Divine Intervention ship sheet; Warp Rift 46 pp.39-78 are Imperial Navy fleet rules and profiles; the rest are covers, art, poems, templates and showcase pages.
- Page text for the PDFs with a text layer was extracted with `pdftotext -layout` into the scratchpad (regenerate if lost).
- Project Distant Darkness opponents in the index were inferred from faction mentions on each mission page; confirmed when catalogued (2026-12-11).
- Scenario entries were built from page images at 95-150 dpi where the source is OCR; the entry's `ocr_note` says so.

## Listed but found under another title (Warp Rift batch)

Titles that the index or duplicates table list differently from the catalogue entry. Each is a title match, not a text comparison.

| Listed as | Found as | Where |
|---|---|---|
| "The hunt for the Eldar" (audit A3) | The Asteroids and The Haven (linked pair) | Warp Rift 16, PDF p.47-49; the page sub-heading is "The hunt for the Eldar" |
| "Eldar Hunt: Asteroids" / "Eldar Hunt: The Haven" (duplicates rows 243-244) | Same pair | Warp Rift 16, not Warp Rift 36 (the duplicates row was corrected) |
| "Scenario: Rescue (Solblades)" | Ahbtospar's Folly (Solblades, scenario five) | Warp Rift 42, PDF p.10; the page header is "Scenario Five: Ahbtospar's Folly" |
| "The Fall of Hyra: a narrative one-day campaign" (index, campaign) | The Fall of Hyra (Badab Mahlstrom Komplex 2) | Warp Rift 45, PDF p.40-41; only the BFG scenario is catalogued |
| "Scenario: The Eisner Incident" (index) | The Eisner Incident (Event Horizon) | Warp Rift 43, PDF p.57-58; the page header is "Scenario: Event Horizon" |
| "Space Wolf Scenario I/II", "Looting the Hulk", "Down the Slot", "Ork Twin Raids" (Warp Rift 28-29 articles) | Catalogued as scenarios within those articles | Warp Rift 13, 28, 29 |

## Tactica Voidis BBGM section (Copilot, OCR pass)
- PDF p.72-93 OCRed to `ocr_pages/Tactica_Voidis/`. 11 BBGM entries in `catalogue/data/tactica_voidis_bbgm.json`, checked against the page images (PDF p.73-91) and corrected. BBGM = an unofficial fan compilation (Bear, Binexis, DarthGoogle, Mazilka). 

## Verbatim extraction batches (Copilot, 2026-12-11)
- 190 scenario files in `extracted/` (bundles S-WR1, S-WR2, S-WR3, S-DD, S-NS, S-TP, S-MA, S-MB, S-IW), copied to `scenarios/fanzine/<bundle>/` on `cpsdonnelly/BFG` branch `copilot/scenario-audit`. All claim rows released (build/unclaimed).
- Skipped as in the booklet: m14-pelucidar, fm03-craftworld-assault.
- Tournament Pack C1, C3, C6 checked against page images. Open questions are in `review/extraction_open_questions_2026-12-11.md`.

## Diagram extraction (Copilot, S-DG, 2026-12-11)
- 113 of the 190 extracted scenario files print a map or deployment diagram. Each has a cropped PNG in `extracted/<bundle>/diagrams/` and a `## Diagram` section (orientation, printed callouts, labelled objects, uncertainties). Several earlier "no diagram" notes were wrong and are corrected in Unclear text (nem-capture-hulk, nem-great-armada, nem-longest-travel, the-shattered-gate).
- Every file without a diagram was re-viewed page by page in a second pass; none has a map. The `diagram` field in `catalogue/data/*.json` was not updated and can disagree.
- Readings that differ from the rules text or earlier notes are in each file's Unclear text (for example m14-cerberus-3 "30cm" vs "50cm", the-eisner-incident horizon position, inv-chart asteroid row).
- Campaign sector maps (m18-elaysion-*) are not tabletop diagrams and say so.
- Shelved (owner, 2026-12-11): the 77 extracted scenarios with no printed diagram. Five were checked by the owner and have no map. They describe deployment by table edges only, so they probably rely on the base rules' standard deployment layout. Return to them later to decide how to handle the missing layout. `review/diagram_spot_check_2026-12-11.md` holds the checked five.
- Catalogue `diagram` field updated from "none" to "simple" for 25 entries whose extraction file has a Diagram section; catalogue rebuilt (233 entries).

## Ship stat extraction (Copilot, S-SH, 2026-12-11)
- Owner asked for ship stats on 2026-12-11, lifting the earlier deferral. Seven workers covered every row of `catalogue/ships_to_revisit.md`.
- 177 files in `extracted/ships/<source>/`: verbatim stat blocks, special rules and an Unclear text section. Most were checked against page images. Text-layer-only files (flagged in their Unclear text): WR6, WR9, WR11, WR18, WR19, WR21, WR22, WR30, Fanatic Online 27/28/34, Tournament Pack research platform, Starblade, Mag 4 transports, Mag 7, Mag 8.
- Ships with no printed profile have no file. Known gaps: Mag 8 Antioc 2/3, Mag 5 Cadian Line, Mag 1 Raiders, Tyranid, Eldar and Imperial class names in Distant Darkness, WR38 Ork Whaling Ship and Erzherzog, WR43 Larsik fleet, Warp Storm Emperor/Firestorm/Dauntless/Despoiler/Iconoclast/Repulsive.
- Folder names are mixed (`warp-rift-NN`, `warp_rift_10`, `distant_darkness`, `project-distant-darkness`); not renamed.
- Reprint differences are kept in both files (Mag 3 Vengeance Shields 2 vs Annual Shields 3; Distant Darkness Marauder 130 vs 150 pts).
