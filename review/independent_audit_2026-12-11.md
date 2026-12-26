# Independent audit of BFG-Scenarios (2026-12-11)

Auditor: Copilot session, branch `copilot/scenario-audit` (claim in `cpsdonnelly/BFG` `docs/CLAIMS.md`). Scope: documents, catalogue data, build tooling, checklist coverage. No catalogue entries were changed and no source PDFs were re-read, so nothing here duplicates the Claude Warp Rift batch.

Read: `CLAUDE.md`, `README.md`, `catalogue/HANDOFF.md (since removed; see git history)`, `catalogue/PROGRESS.md`, the review files (headers and samples), `reference/scenario_checklist.md`, `tools/build_scenarios.py`. Checked: all `catalogue/data/*.json` with a script (198 entries at commit 84e2fe5).

## What is sound

- `python3 tools/build_scenarios.py` passes. `scenarios.json` and `scenarios.md` are in sync with `catalogue/data/` (rebuild produced no diff).
- No duplicate ids or titles. Every entry has non-empty `forces`, `pages`, `missing_or_unclear` and `xr_conflicts`.
- 119 entries record "XR check deferred" as instructed; earlier entries keep their full XR checks.
- Checklist coverage: of 132 "not in booklet" rows, all but a handful map to entries (see A3).

## Findings

**A1. Stale status in `catalogue/HANDOFF.md (since removed; see git history)`.** It says 79 entries and lists BFG Magazine 11-19, Fanatic, Distant Darkness, Warp Storm/Planet Killer and Warp Rift as not catalogued. All but Warp Rift are done (198 entries; Warp Rift has 49 and is in progress). `PROGRESS.md` is also behind for Warp Rift ("17 entries so far"). Anyone starting from HANDOFF would repeat finished work. Proposed: the Claude session that owns Warp Rift updates both files at the end of its batch (not edited here, to avoid a merge clash).

**A2. `tools/gen/common.py` hard-codes `OUT = "/home/user/bfg-scenarios/catalogue/data"`.** The generators only run on the original machine. Low risk because the JSON is now the source of truth, but the README implies they can be rerun. Proposed: derive the path from `__file__` if the generators are kept.

**A3. Checklist rows with no direct title match** (matched by hand to the entries or the index):
- Title spelling differences only: "Defence of Maccrage" = `m10-macragge`; "Another Day, A Plan", "Distant Sun" and the other Distant Darkness rows are the `dd-*` entries; Solblades 1-6 are `wr-solblade-*`; Privateer Scenarios are `privateer-s*`; "An Unexpected Adventure" is `adv-unexpected-encounter`; Corribra Sector is `m01-corribra-*` and the Planet Killer entries.
- Not scenarios: WR27 "The Spreading War pt.1", WR28 "Drifting Hulks", WR29 "pt.2" are articles whose scenarios are catalogued as `wr-spreading-war-*`, `wr-looting-hulk-*`, `wr-down-the-slot-*`. WR30 "Battles in the Warp" is a rules variant (index row only).
- To confirm: WR16 "The hunt for the Eldar" against `wr-haven-asteroids` and `wr-haven` (the source article is "A Linked Pair of Scenarios to Introduce the Haven"; the listing title looks like a different name for the same pair).
- Pending in the Claude Warp Rift batch, so not touched: WR45 "The Fall of Hydra" (entry added at 84e2fe5 as "The Fall of Hyra", a spelling to confirm against the page), WR47 "The Shattered Gate", WR48 "Battle of Srinagar".
Proposed: when the Warp Rift batch finishes, add a "listed but not found / found under another title" table to `PROGRESS.md`, as HANDOFF requires.

**A4. Rule-style slip in `dd-ch2-ever`.** Text matches the banned "not X but Y" check only because the source summary says "no defeat for the Tau if the rescue does not happen but the game ends by a destroyed ship"; it is a victory-condition sentence, not a style break. No change needed. The validator checks em dashes only; adding "not ... but" and "Clarification:" checks would catch real slips earlier. Proposed: optional.

**A5. 20 Distant Darkness entries have no `summary`, so `scenarios.md` shows an empty line under the header.** The renderer handles it, but the owner reads that file. Proposed: add a one-line summary to each (own wording, so it needs a review item), or have the renderer print "(no summary)".

**A6. `shortlist.json` and the Step 3 review file do not exist yet.** Correct per plan (they are last). `scenarios.md` shows "(Not yet written.)". Not actionable until Warp Rift finishes.

**A7. `scenarios.md` is about 650 KB and the tables have not been render-checked** (CLAUDE.md: single words must not wrap in table cells; check by eye). Proposed: render-check once the catalogue is complete, not before, since Warp Rift is still adding rows. Not claimed.

**A8. Duplicate-check text comparison is still title-only for Tactica Voidis reprints** (it has no text layer and no OCR). PROGRESS records this. Where Tactica Voidis may be a revised version, a text comparison needs OCR first (tesseract is now an available install). Deferred; listed here so it is not lost.

**A9. Process note.** `HANDOFF.md` names a Claude branch and session URL. The simulator repo also has `copilot/independent-project-audit` holding a "To do 18" claim from an unreachable Copilot session; it is not in the Scenario bundles table and is not related to this repo, so it was ignored.

## Claims made by this session (cpsdonnelly/BFG, `docs/CLAIMS.md`, branch `copilot/scenario-audit`)

| Item | Status |
|---|---|
| Independent audit of BFG-Scenarios (this file) | done once merged |
| Checklist coverage check (A3) | done above; the three pending Warp Rift rows stay with the Claude batch |

Left alone on purpose: Warp Rift cataloguing (Claude holds it, active), the shortlist, and the render check.

## Resolution (same day)

- A1, A3: already fixed by the Claude session (HANDOFF, PROGRESS, "Listed but found under another title" table).
- A2: `tools/gen/common.py` now derives the output path from `__file__`.
- A4: the validator also rejects "Clarification:" labels (the "not ... but" check was left out: it matches legitimate source quotes).
- A5: `scenarios.md` prints "(No summary written; ...)" when an entry has no summary. Writing the summaries stays open (own wording needs review).
- A6: shortlist now exists (13 entries). A7, A8: still open, as planned.

Decision:
