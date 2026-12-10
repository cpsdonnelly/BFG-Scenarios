# BFG fan scenarios project

## What this project is

Ciarán (the owner) keeps a companion booklet for **Battlefleet Gothic: Extended Rules (BFG:XR)**, a fan ruleset. The booklet already has the official and XR scenarios: the Armada set, the Blue Book set, three from BFG Magazine 14, and XR's own matched-play set.

He now has a collection of fan-made scenario PDFs:

- BFG Magazine
- Warp Rift
- Fanatic
- Book of Nemesis
- Project Distant Darkness
- Starblade
- the Tournament Mission Pack
- Warp Storm, Planet Killer, Invasion
- Tactica Voidis (a 317-page compilation of most of the above plus the Armada and Blue Book scenarios; version 1.1)
- BFG Advanced Scenarios

This project has two phases:

1. **Audit** every zine, in two parts:
   - **a content index** of everything in every zine (scenarios, ship designs, fleet lists, campaigns, rules variants, tactics articles, Q&A, fiction), so Ciarán can see what is there;
   - **a detailed catalogue** of every scenario, so he can choose which ones he wants.
2. **Build** the chosen scenarios into a **separate fan-scenario supplement**, in the same format and style as the booklet's Scenarios section.

Scenarios are the current goal. The content index is so other material can be picked up later.

This repo is separate from Ciarán's BFG simulator project (`cpsdonnelly/bfg`). Never edit the simulator's code or `bfgxr/`. The only things this project adds there are the extracted scenario files and its own rows in the claims file (see "Working with the simulator project").

Do phase 1 completely before starting phase 2. Don't build any scenario until Ciarán has picked it.

## How to work (owner instruction, December 2026)

- **Report, do not ask.** Do not stop to ask for approval. Do the work, tell Ciarán what you did, and let him review it afterwards. The review files (`review/`) are where he reviews; changes that need his sign-off before they enter the supplement go there, so nothing reaches the supplement unreviewed.
- **Shelve what is unclear.** If something is unclear or a source does not settle it, say exactly what is unclear, record it (`missing_or_unclear` in the catalogue entry and the relevant review file), shelve it, and carry on with other work. Return to shelved items later. Never guess silently, and never block the whole task on one question.
- **Other bots work alongside you. Use the claim system.** Before starting any batch (an extraction bundle, or a catalogue batch such as "BFG Magazine 11-19"), fetch `docs/CLAIMS.md` in `cpsdonnelly/BFG` on every working branch, check nobody holds it, add your own row (one active, up to three next), push at once, then start. Never edit another session's row. Release the claim when the batch is merged. Also fetch `origin` here before each batch: another bot may have pushed catalogue files; merge rather than overwrite, and add a new `catalogue/data/<batch>.json` per batch so two bots do not edit the same file. As of 2026-12-10 the Scenario bundles table in `CLAIMS.md` was empty.

## Current focus (owner instruction, December 2026)

Look primarily at scenarios, and do not read the rules. For now:

- Index and catalogue scenarios first. Skip rules articles, tactics and fiction beyond a one-line index row.
- Do not do deep XR rules checks. Leave `xr_conflicts` as a short note of what is visible in the scenario itself plus "XR check deferred (owner instruction)". The detailed checks come back later.
- Note every ship, fleet vessel or character ship you meet in `catalogue/ships_to_revisit.md` and move on. Do not read or transcribe ship stats until the owner asks.

## Folder layout

```
CLAUDE.md                     this file
sources/                      the scenario PDFs (Ciarán adds them; one subfolder per publication)
reference/
  scenario_checklist.md       which listed scenarios the booklet already has (ticked) and which it lacks
  BFG_Scenario_Listing.pdf    the community listing the checklist was made from (titles, authors, "generic" flags)
  booklet_rules/              the booklet as Markdown, one file per section; the rules authority
    00_core-rules.md          core rules, sections 1-41
    01_...13_*.md             factions
    14_scenarios.md           the booklet's scenarios: the format to copy
    15_campaigns.md
    16-22_appendix-*.md
    media/                    the booklet's deployment diagrams
  booklet_source/BFGXR_XR_Companion.docx   the booklet itself (styles and template for phase 2)
catalogue/                    phase 1 output
review/                       review files for Ciarán (see "Review files")
```

## Standing rules (from Ciarán; follow all of them)

- **Never invent rules.** Every rule in a scenario comes from its source. If something is missing or unclear, say so in the review file; don't fill the gap.
- **Use the source's wording.** Copy rules text verbatim. Allowed without asking:
  - cutting flavour text;
  - fixing obvious typos;
  - British spelling (armour, defence, manoeuvre, behaviour, colour, centre);
  - swapping a page pointer for a section or scenario name.
- **Anything you write yourself that a person will read needs Ciarán's approval before it goes in the supplement.** That covers bridging sentences, adaptations to XR and summaries. Put each one in a review file. Your own wording in notes meant only for Claude Code is fine.
- **XR is the rules authority.** It takes priority over Remastered (another fan ruleset); note differences, don't silently merge them.
- **For Eldar, the booklet uses the fan Eldar MMS v2.0 rules,** which take priority over XR's Eldar.
- **Terminology:**
  - lances use FP (firepower), like macrobatteries; only ordnance uses S (strength);
  - "weapons batteries" in older sources are "macrobatteries" in the booklet.
- **Writing style for anything Ciarán reads:**
  - British English;
  - plain, natural prose;
  - no em dashes;
  - no "not X but Y" constructions;
  - no filler or hedging;
  - no "Clarification:" style labels in rule text.
- **Tables:** a single word must never wrap across lines in a table cell. Widen the column instead; multi-word phrases may wrap. Check the rendered output by eye, not by counting rows.
- **Review files are Markdown files, never zips.** Zips are only for Claude Code handoffs.
- **Never claim something is fixed or correct without looking at the rendered result.** Ciarán checks visually, and past "fixed" claims made from counts were often wrong.

## Phase 1: the audit

### About the source PDFs

The PDFs in `sources/` were compressed to fit upload limits; every page of every file was kept.

- **Scanned zines have an OCR text layer added** (Tesseract). This covers all of BFG Magazine, Fanatic Magazine, the 2002 Annual, Invasion, Warp Storm, Planet Killer, BFG Advanced Scenarios, Warp Rift 44 and 45, and a few Fanatic Online files.
  - OCR text is searchable but unreliable for numbers, ranges, tables and diagram labels. Check every such value against the page image (render the page with `pdftoppm` and look at it) before relying on it.
  - Mark OCR-sourced items in the catalogue.
- **Text PDFs keep their original text layer.** Only their images were recompressed.
- **Text PDFs can still contain pages with no text layer.** These are pages laid out as one picture: covers and art, but also some articles (e.g. Warp Rift 18 p.38, "Divine Intervention").
  - Their OCR text is in `ocr_pages/<publication>/<file>.pNNN.txt`, one file per page (NNN = PDF page number).
  - Never treat a page with no extracted text as blank. Check `ocr_pages/`, and look at the rendered page before deciding it holds nothing.
  - The same OCR caution applies: check numbers against the image.
- **Files over 24MB were split into parts** named `<file> (part N of M).pdf`. Treat the parts as one publication.

### Step 0: duplicate check (every publication, before reading it in full)

Many files reprint each other (Tactica Voidis reprints most of the library; the Annual reprints Warp Storm; Fanatic Online repeats Fanatic Magazine; the Advanced Scenarios revise the Tournament Pack). For every publication or issue, before the content index or catalogue work:

1. Read its contents page (or scan its headings) first.
2. Match each title against `catalogue/scenarios.json`, `catalogue/content_index.md`, `reference/scenario_checklist.md` and `reference/booklet_rules/14_scenarios.md`. For titles with no match, search the extracted text of the whole library (`grep -il` over `pdftotext` output) before calling them new; listing titles and OCR spellings often differ.
3. Skip what is a straight reprint and spend the time on the rest. Compare the text of a reprint only when the file says it was revised.
4. Record the result: an identical reprint gets one catalogue entry listing every source; a revised text gets its own entry that cross-references the other; a booklet scenario gets a short `in_booklet: yes` entry. Add the publication to the duplicate-check table in `catalogue/PROGRESS.md`.

### Step 1: content index (all zines)

Write `catalogue/content_index.md`, one table per publication (issue). Each row is one article:

- title;
- pages (PDF page numbers, and printed page numbers where visible);
- type: scenario, ship design / fleet list, campaign, rules variant or optional rule, tactics, Q&A/FAQ, battle report, fiction, other;
- one line saying what it is, with the factions involved.

Work publication by publication, and commit after each one so progress survives between sessions. Keep a `catalogue/PROGRESS.md` listing which files are done.

### Step 2: catalogue every scenario

Write one entry per scenario, including scenarios not on the community listing. Output both:

- `catalogue/scenarios.md`, for Ciarán to read: a table plus a short paragraph per scenario;
- `catalogue/scenarios.json`, for later use by the simulator.

Fields for each entry:

| Field | Content |
|---|---|
| `id` | short slug |
| `title`, `source`, `pages`, `author` | as printed |
| `in_booklet` | yes/no, from `reference/scenario_checklist.md`. Also flag near-duplicates, e.g. Warp Rift 32's "Fleet Engagement Variant", Warp Rift 23's "Surprise attack scenario" |
| `type` | battle, raid, narrative, campaign-linked, tournament/matched, small-game |
| `generic` | playable by most factions? The listing's flag is a hint only; check the text |
| `factions_required` | e.g. "Imperial vs Chaos", "any vs Eldar", "any" |
| `forces` | points or ship limits, attacker and defender |
| `special_rules` | short list of every special rule |
| `xr_dependencies` | XR or booklet rules it relies on (sections from `booklet_rules/`) |
| `xr_conflicts` | rules that contradict XR or the booklet's rulings, or that were written for older rules (original BFG 1.0/1.5, the Armada era), with what changes under XR |
| `missing_or_unclear` | anything the source doesn't settle |
| `diagram` | none / simple / complex; is a deployment map printed? |
| `ocr` | yes/no |
| `length` | rough page count of rules text |
| `notes` | anything else Ciarán should know to decide |

The `xr_conflicts` field matters most. Many magazine scenarios predate XR. Check each one against `booklet_rules/00_core-rules.md`, the faction files and `14_scenarios.md`, and quote the conflicting rule texts with section numbers.

### Step 3: hand the audit to Ciarán

Send the content index and the scenario catalogue as Markdown files. At the top, give a short ranked shortlist with a one-line reason for each. Ciarán picks. Stop and wait for his choice.

## Phase 2: the supplement (only for scenarios Ciarán picks)

Copy the booklet's scenario format exactly. See `reference/booklet_rules/14_scenarios.md`. For example, Cruiser Clash:

1. `## Title`
2. `*Source: <publication>, <page>.*`, with the author where known
3. one or two short intro paragraphs, only if they hold rules or set-up context; cut pure flavour
4. **Forces.**
5. **Battlezone.**
6. **Set-up.**
7. the deployment diagram (a picture of the map), then the caption *Deployment diagram*
8. **First Turn.**
9. **Special Rules.** (when it has any; run-in bold labels like **Name:** for individual rules)
10. **Game Length.**
11. **Victory Conditions.**

Variant scenarios go under `### <Title> (Variant Scenario)` after their parent.

**Deployment diagrams:** redraw them cleanly in the style of `booklet_rules/media/scenarios_*.png`, which are black and white. Draw only the dimension callouts the source prints, and keep the source's orientation. Mirroring errors were a recurring problem before, so check each one against the source page by eye.

**Output format:** build the supplement as a .docx using the booklet's styles, so it can sit alongside the booklet. Use `reference/booklet_source/BFGXR_XR_Companion.docx` as the style and template source. Render to PDF to check it:

```
soffice --headless --convert-to pdf
```

Then view the pages. Before building, ask Ciarán whether he wants landscape two-column like the booklet, or something else.

**Adapting to XR:** where a scenario's rule conflicts with XR, don't rewrite it silently. Either:

- keep the source rule and add a note after it ("XR differs: …", short, grey italic, as the booklet does), or
- propose an adaptation.

Each one is a review item.

## Review files

Every decision Ciarán needs to make goes in `review/<topic>_review.md`. Each item has this form:

```
**S1. <Scenario>: <short title>.** What: <exactly what you did or found, quoting the text>.
Why: <why it needs his decision: source contradicts itself / source silent and you filled
a gap / your own wording / conflicts with XR (quote both)>. Proposed: <your recommendation>.
Decision:
```

Ciarán always wants to know **what** he is reviewing and **why**. Group items by reason:

- source contradicts itself or looks like a typo;
- source is silent;
- your own wording;
- conflicts with XR.

Changes made under the standing rules (spelling, flavour cuts, pointer swaps) go in one closing list, not as separate items.

## Booklet rulings that affect scenarios

The rulings in `reference/booklet_rules/` stand. A few relevant ones (Ciarán has ruled on these):

- **Fleet commander re-rolls** are lost if the commander's ship suffers Bridge Smashed or is destroyed. The opponent then scores the commander's VPs.
- **Fleet-builder limits:** "(or portion thereof)" rounds up, and "for every full" rounds down.
- **Light cruisers** listed in a fleet list's Cruisers category count as cruisers for "per N cruisers" limits.
- **Ordnance moving through gas or dust clouds** tests as if moving through a blast marker.
- **A single escort may be taken** if the fleet has no other escorts; otherwise escorts form squadrons per the fleet list.
- **Fleet lists don't include defences;** defences are scenario dependent.
- **Sourcebook change logs** describe changes; they are not rules text.

## Working with the simulator project (agreed with Ciarán)

This repo does the `extract` stage of a three-stage pipeline (`extract`, `build`, `AI`). The
other two stages are done by sessions working in `cpsdonnelly/bfg`. Read
`docs/BRIEFING_SCENARIO_EXTRACTION.md` in that repo before the first extraction; it gives the
per-scenario file format (verbatim text, forces, set-up, first turn, special rules, game end,
victory conditions, unclear text).

- **Claims.** One claims file for every stage: `docs/CLAIMS.md` in `cpsdonnelly/bfg`, under
  "Scenario bundles". Fetch it from every working branch, add your row, push at once, then
  start. One active claim, at most three next. Never edit another session's row. Any bundle may
  be claimed.
- **Where files go.** Write extractions here first (`extracted/<bundle>/<scenario>.md`). When a
  bundle is finished, copy it to `scenarios/fanzine/<bundle>/` on your branch in
  `cpsdonnelly/bfg`, set the claim row to `build` / `unclaimed`, and tell Ciarán so he can ask
  for the pull request. Open a pull request only when Ciarán asks.
- **Which copy is authoritative.** Until the bundle merges into `cpsdonnelly/bfg`, the copy here
  is the master. After the merge, the copy in `cpsdonnelly/bfg` is the master and receives all
  fixes and owner rulings. Never edit both.
- **Scope.** Rules text, forces, set-up, special rules, victory conditions, ship stats. No art,
  no fluff, no whole articles. Non-profit; Battlefleet Gothic is no longer supported by GW.

  Why this is in scope (Ciarán's explanation): the project is a non-commercial hobby project
  for a game Games Workshop no longer supports, and it works from fan zines and magazines the
  community already shares. We extract only the game content (rules, forces, set-up, special
  rules, victory conditions, ship stats) and never the art, fluff or whole articles. Nothing
  extracted may be sold.
- **Collaborators** need Write access to both repos. Owner ruling: anyone with Write access may
  push and merge, including to `main`. Prefer a fast-forward push after each batch; never
  force-push or rewrite history on `main`.
- **Unclear text.** Never guess silently. Give your best reading, mark it, and list the question.
  Where a zine rule contradicts XR, keep the zine's text and add the question. Your own
  wording still goes in a review file for Ciarán before it is used anywhere.
