# BFG fan scenarios: working rules

This repo holds the printed sources for Battlefleet, the owner's fan game on Spawn (`@thepangaean/battlefleet`). `README.md` lists the folders. The cataloguing and extraction are finished; the scenarios are being built in the game. Work here now means adding a source, checking a printed page, or fixing an extract.

The current state of the whole project is in `HANDOFF.md` in https://github.com/cpsdonnelly/test. Dated files in `review/` and `catalogue/PROGRESS.md` are records, not instructions.

## Rules
- **Never invent rules.** Every rule comes from its source. If something is missing or unclear, say so and quote the line. Don't fill the gap.
- **Use the source's wording.** Allowed without asking: cutting flavour text, fixing obvious typos, British spelling, and swapping a page pointer for a section name.
- **XR is the rules authority**, ahead of Remastered. Eldar use the fan Eldar MMS v2.0. Where a magazine contradicts XR, keep the magazine's text and note the difference.
- Lances use FP (firepower), like macrobatteries; only ordnance uses S (strength). "Weapons batteries" in older sources are "macrobatteries".
- Rules rulings live in `docs/RULINGS.md` in cpsdonnelly/BFG and `audit/savi-guesses.md` in the game.
- The scenario text the game uses is `scenarios/fanzine/` in cpsdonnelly/BFG. If a text exists in both repos, fix it there.
- Extract rules, forces, set-up, special rules, victory conditions and ship stats. No art, fiction or whole articles.
- Writing for the owner: British English, plain prose, no em dashes, no hedging.
- Never force-push.

## Reading the PDFs
- Scanned magazines have OCR text that is unreliable for numbers, ranges, tables and diagram labels. Render the page (`pdftoppm`) and look at it before relying on any number.
- A page with no text may still hold rules. Check `ocr_pages/<publication>/<file>.pNNN.txt` (NNN = PDF page) and the picture.
- Large files are split into parts named `<file> (part N of M).pdf`. Tactica Voidis: PDF page = printed page + 1.
- Many publications reprint each other. Search the catalogue before calling a scenario new.
