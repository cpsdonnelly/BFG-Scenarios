# Handoff for the next Claude (read this, then CLAUDE.md and README.md)

## Where things stand
Source check (owner, 2026-12-11): finished. See `review/source_check_2026-12-11.md`. Every PDF checked for identity; Warp Storm parts join; all 28 open page references now match their pages; the Fleet Engagement Variant and Contact! entries are Warp Rift 32; Craftworld Assault is Fanatic Magazine 3; the Ork raid titles come from the Tactica Voidis contents. Still open: the three Tactica Voidis entries with no text layer, the five Warp Rift index page counts one lower than the files (each file's last page has no text), and the shelved title and spelling items (Planetary Assault, Ork raids, Hyra/Hydra). The BBGM question is shelved at the owner's request.
Phase 1 (audit) is done, apart from the open decisions listed at the end. Phase 2 has not started and must not start until the owner (Ciaran) picks scenarios.
- Step 1, `catalogue/content_index.md`: done for all 8 publications and audited against `ocr_pages/`.
- Step 2, scenario catalogue: 204 entries written across every publication in the list (`catalogue/data/*.json`). Warp Rift (55 entries) was the last batch, completed 2026-12-11. `catalogue/PROGRESS.md` has the per-publication status and the titles that were listed but found under another name.
- Step 3 done (2026-12-11): `catalogue/shortlist.json` holds 13 ranked picks with one-line reasons; `review/shortlist_review.md` gives the owner the S1 table to pick from, plus the excluded Remastered-sourced items (Norduun, Srinagar) and the Haven MMS 1.6 question. The render check of `catalogue/scenarios.md` is done (see below). Work now waits for the owner's picks; phase 2 must not start before them.
- Render check (2026-12-11): `scenarios.md` rendered in Chromium at 1120px and checked by script and by eye. No single-word table cell wraps: summary-table ids use non-breaking hyphens (U+2011) for display only, so search the JSON id, not the rendered one. Re-run at about 900px if it is read on a narrow screen.
- Warp Rift source of truth: `catalogue/data/warp_rift.json` and `review/warp_rift_review.md` are now edited directly. The generator scripts (`wr05.py`, `merge.py`, `review.py`) were kept only in a scratch folder and are not in the repo; do not rerun them, or the edits and group headings will be lost.
- Every scenario in `reference/scenario_checklist.md` must map to an entry or be reported "listed but not found". Listing titles often differ from printed titles.

## How the catalogue is built
- Source of truth: `catalogue/data/*.json`, one file per publication group. Add a new file per batch.
- `python3 tools/build_scenarios.py` validates (required fields, no em dash, non-empty `xr_conflicts`, enums) and writes `catalogue/scenarios.json` and `scenarios.md`.
- `tools/gen/*.py` are the scripts that generated the JSON so far (`common.py` has the helpers). `tools/pagetools/` has `pages.py` (render page pairs for viewing), `wr.py`, `locate.py`, `starts.py`, `firsts.py`, `brief.py`. Edit the JSON directly for fixes, or rerun a generator, not both.
- Extracted text: regenerate with `pdftotext -layout` into a scratch dir. Pages with no text layer are in `ocr_pages/<publication>/<file>.pNNN.txt`. View the page image for every number, range and table.
- `xr_text` is rendered as a quote only if 30 characters or more.
- Never write "none" for `xr_conflicts` without recording what was checked. Frequent XR conflict: attack rating (XR rolls N D6 and takes the best; many zines roll one die plus the rating).

## Counting rules
Identical reprints get one entry listing every source. Revised texts get separate entries that cross-reference. Booklet scenarios get short `in_booklet: yes` entries. Campaign-linked, 40K-linked and solitaire missions get entries with a flag.

## Review file items so far (to write up)
Source contradicts itself: TP B2 mislabelled "Disgraced Ship" heading; TP B6 7/4/1 points vs the pack framework; TP A2 Protect the Planet with no planet placed; Defensive Ring VP wording. Source silent: Ambassador battleship profile; Execution Hour sub-plot effects; missing table, planet and rift sizes; First Blood and Auxiliary Fleet undefined. Decisions: keep the tournament framework outside a tournament?; Boarding Party and Deadline need a 40K game; boarding a rift, wreck or moon. Plus XR conflicts and a closing list of spelling and pointer changes.

## Repos and git
- `cpsdonnelly/BFG-Scenarios` (this repo, `/home/user/bfg-scenarios`): working branch `claude/blissful-meitner-4kdr30`. Owner ruling: anyone may push and merge, including to `main`. After each batch push the branch and `git push origin HEAD:main` when it fast-forwards; never force-push `main`.
- `cpsdonnelly/BFG` (simulator, `/home/user/BFG`, branch `claude/blissful-meitner-4kdr30`, in sync with main). Never edit its code or `bfgxr/`. It holds `docs/CLAIMS.md` and `docs/BRIEFING_SCENARIO_EXTRACTION.md`. Extraction (after picks) means: claim a bundle row in CLAIMS.md first, write `extracted/<bundle>/<scenario>.md` here, copy finished bundles to `scenarios/fanzine/<bundle>/` in BFG. This repo is the master until the bundle merges, then BFG is. Open pull requests only when asked.
- Shallow-clone quirk: the stop hook may report phantom "unpushed commits". Fix with `git fetch origin +refs/heads/<branch>:refs/remotes/origin/<branch>`.
- Commit trailers: `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` and `Claude-Session: https://claude.ai/code/session_01Bm5rcrQ1dgTbFjrP2TC4De`. No model names elsewhere.
- GitHub MCP is retired: use git and `gh api` only.

## Owner's standing rules (full list in CLAUDE.md)
Never invent rules. Source wording verbatim (allowed: cut flavour, fix typos, British spelling, swap page pointers). Any wording you write for a reader goes to a review file. XR beats Remastered; Eldar use MMS v2.0. British English, no em dashes, no "not X but Y", no hedging. No single word wrapping in table cells. Look at rendered output before claiming anything is fixed (`scenarios.md` tables have not been render-checked yet). Scope: rules, forces, set-up, special rules, victory conditions, ship stats only; no art or fluff. Do not add caveats about publishers' ownership; the owner ruled on that.

## Tactica Voidis and duplicate checks (added later)
- `sources/Tactica_Voidis/` is an 81 MB, 317-page compilation (v1.1, living document) that reprints most of the library. Only its contents pages have text; the rest is images, and no OCR exists yet (tesseract was not installed in the session that added it). `catalogue/duplicates_tactica_voidis.md` maps every listed title to its other source (built by `tools/dupcheck/build_tv_crossref.py` from `tools/dupcheck/tactica_voidis_toc.json`).
- Three scenarios exist nowhere else: Points of Interest, Star Fort Assault, Patrol War (the BFG BBGM section). Ask the owner what BBGM stands for and whether to catalogue them. Six Ork raid titles (Pirate Hulks, Ork Convoy Raid, Ork Station Raid, Ork Twin Raids One and Two, Planetary Assault) were not found by title in the library text; look at Warp Rift 28 and 29 pages.
- Standing task: run the duplicate check (CLAUDE.md, Step 0) on every publication before cataloguing it. Reprints compared by title only so far; compare text where the Tactica Voidis copy might be an edited version ("Minor edits to wording", change log 1.01).

## Owner instructions added late in the last session (also in CLAUDE.md)
- Working style: report what you did and let the owner review; do not stop to ask for approval. Shelve anything unclear (record it, move on, return later). Other bots are working in parallel: claim each batch in `docs/CLAIMS.md` in `cpsdonnelly/BFG` before starting, fetch `origin` here first, and put each batch in its own `catalogue/data/<batch>.json`. Full text in CLAUDE.md, "How to work".
- Scenarios first. Do not read the rules. Skip rules articles, tactics and fiction beyond a one-line index row. No deep XR checks for now: write `xr_conflicts` as what is visible in the scenario plus "XR check deferred (owner instruction)" (the validator needs the list non-empty). Earlier entries keep the XR checks already done; do not strip them unless asked.
- Ships: note them in `catalogue/ships_to_revisit.md` and move on. Do not read ship stats until asked. The file is seeded with 108 ship-design articles and the scenario profile gaps.
- Anyone with Write access may push and merge to `main` (fast-forward, never force). Push both: `git push origin HEAD HEAD:main`. The stop hook may warn of an unpushed commit; it is a stale tracking ref in this clone, fix with `git fetch origin +refs/heads/<branch>:refs/remotes/origin/<branch>`.
- Open question for the owner: what "BBGM" stands for. Warp Rift 49's editorial calls it "Battlefleet Gothic BBGM - fan edits to try and achieve a better competitive balance". The nine Blue Book scenarios in that Tactica Voidis section may be edited versions of the booklet's; compare them with `reference/booklet_rules/14_scenarios.md` when rules checks come back.
- Tactica Voidis: only its three new scenarios are catalogued. Six Ork raid titles (Pirate Hulks, Ork Convoy Raid, Ork Station Raid, Ork Twin Raids One and Two, Planetary Assault) were not found by title; look in Warp Rift 28 and 29 page images (The Spreading War). OCR for that book does not exist (tesseract was not installed); read page images.

## Status at the end of text extraction (2026-12-11)
This section supersedes the older "Where things stand" and "Tactica Voidis" notes above where they conflict.

- Text extraction is finished for the bundles in `extracted/` (`bfg_magazine_a`, `bfg_magazine_b`, `distant_darkness`, `invasion_storm_tv`, `nemesis_starblade`, `tournament_advanced`, `warp_rift_a`, `warp_rift_b`, `warp_rift_shortlist`). The bundle claims are released in `docs/CLAIMS.md` on `cpsdonnelly/BFG`.
- Tactica Voidis is OCR'd for every page with no text layer (`ocr_pages/Tactica_Voidis/`). It is reconciled against the catalogue and the booklet: 233 catalogue entries in total, including 17 booklet cross-check entries (`catalogue/data/booklet_crosscheck.json`) and `tv-pirate-hulks-revised`.
- Page-image checks done in this pass: Tactica pages 25, 75, 84, 260, 261, 262, 269, 272, 273; Warp Rift 20, 22, 27 (p.31), 29, 30, 32 (last pages, all art or adverts). Reviews: `review/tactica_voidis_scan_2026-12-11.md`, `review/booklet_crosscheck_2026-12-11.md`, `review/warp_rift_page_checks_2026-12-11.md`.

## Maps and diagrams: next stage
Each catalogue entry has a `diagram` field: `complex` (26 entries), `simple` (97), `none` (110). Start with the 26 complex ones; the list is in the catalogue JSON (`diagram == "complex"`). Booklet diagrams are in `reference/booklet_rules/media/`. Source maps are on the PDF pages named in each entry's `pages` field. Any drawn map is a redraw: check dimensions and orientation against the image, and record each redraw as a review item (`review/`) before it goes into the supplement. Do not start phase 2 (the supplement) until the owner picks scenarios.

## Open decisions for the owner (all shelved, none blocks the map stage)
- `review/booklet_crosscheck_2026-12-11.md` B1: generic and faction flags on the 17 booklet entries (set to `yes` by default, not checked against each Forces text).
- `review/tactica_voidis_scan_2026-12-11.md` T2: whether Tactica's boarding victory paragraph on Pirate Hulks is a revision to keep.
- T4: whether a rules variant (Battles in the Warp, WR30) counts as a scenario. It is a 96% reprint, so only its status is open.
- Earlier shelved items: BBGM meaning; "Hyra" against "Hydra"; the Haven pair (MMS 1.6 against v2.0); Norduun and Srinagar (Remastered); Kor Caste against the booklet's Tau Orbital City; Solblade, Event Horizon and Ork ship profiles (`catalogue/ships_to_revisit.md`); 20 Distant Darkness summaries (audit A5); and the Warp Rift review file (`review/warp_rift_review.md`).

## Claims and branches
- Before any batch: fetch every branch of `cpsdonnelly/BFG` and read `docs/CLAIMS.md`. Other sessions claim scenario bundles there (the `S-*` rows).
- `cpsdonnelly/BFG-Scenarios`: work on `claude/blissful-meitner-4kdr30`, then fast-forward `main`. Nothing is unpushed as of this handoff.
