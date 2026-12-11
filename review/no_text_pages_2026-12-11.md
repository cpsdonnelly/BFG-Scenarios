# Pages with no text layer, 2026-12-11

The owner asked whether the pages with no text layer are art only, in which case they are not a problem. For most of them they are, but not all.

**Result.** 448 pages in 50 PDFs have no text layer. Each was OCR'd with tesseract 5.3 at 200 dpi, and the OCR text is in `ocr_pages/`. Of the 448, 283 pages carry 40 or more OCR words, which means they hold text drawn as an image. The other 165 pages carry fewer than 40 words, and a sample of them is art: photographs, captioned painting shots, and foldable templates. The 40-word threshold was checked against the 15 to 39 word band, and those pages were art or templates with OCR noise.

**Where the text pages are.** Tactica Voidis has 229 text pages, so most of the problem is that book. Warp Rift 46 has 40 (pages 39-78 are the Imperial Navy fleet rules and ship profiles, which the index already lists as image-only and fleet-list material, not scenarios). The other text-image pages are scattered across the Tournament Mission Pack, the Fanatic FAQ, Book of Nemesis, Warp Rift 34, 18, 19 and 29.

**What this changes.** Art pages are not a problem. The text pages are, for two reasons. First, the Tactica Voidis duplicate check was done by title only, so any scenario printed on a text-image page that carries no title on the contents page would have been missed. Second, the OCR was run with default settings and has not been checked page by page. Spot checks read cleanly (Tactica Voidis p.92 holds Scenario 55, Patrol War, which matches the catalogue entry), but other pages may have OCR errors in numbers and tables.

**Next steps, not yet started.** Read the Tactica Voidis text pages for scenario headings the catalogue does not yet hold, and check the OCR of any page a catalogue entry cites. Another session has also OCR'd Tactica Voidis pages 72-93 and catalogued eleven BBGM entries. Those entries and the three Tactica Voidis entries catalogued earlier overlap in page range, so they need reconciling before any further work.

**Per-file counts** (text pages, art pages):

| File | Text pages | Art or blank pages |
|---|---|---|
| Tactica_Voidis/Battlefleet Gothic - Tactica Voidis.pdf | 229 | 20 |
| Warp_Rift/WarpRift46.pdf | 40 | 1 |
| Fanatic_Online/03bfgqaa FAQ2004 [outdated].pdf | 5 | 0 |
| Advanced_Tournament_Nemesis_Starblade/BFG Tournament Mission Pack.pdf | 3 | 1 |
| Warp_Rift/WarpRift34.pdf | 2 | 2 |
| Advanced_Tournament_Nemesis_Starblade/Book of Nemesis.pdf | 1 | 2 |
| Warp_Rift/warprift18.pdf | 1 | 1 |
| Warp_Rift/warprift19.pdf | 1 | 0 |
| Warp_Rift/warprift29.pdf | 1 | 2 |
