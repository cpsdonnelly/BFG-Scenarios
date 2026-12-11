# Source check, 2026-12-11

This check was asked for by the owner: confirm that each PDF in `sources/` is what its file name says, that split parts join up, and that the page references in the catalogue point at the right pages. It found two real catalogue errors, which are fixed, and one source-wording error, which is fixed. It did not finish the page-by-page pass, and the list of what is still open is in the table below.

**Method.** All 134 PDFs were opened. For each one I read the page count, the first pages of text, and any printed issue number or date. Six BFG Magazine covers (issues 4, 9, 11, 13, 14 and 15) had no text marker, so I rendered and read their covers. For each catalogue entry that has a "PDF p." reference, I searched the cited pages for the entry's title words, and where that failed I searched the whole file. The scripts are in the scratch folder and are not part of the repo.

**File identity.** Every file matches its name, with these notes.

Warp Rift 32 (`warprift32.pdf`) is Issue 32. Its cover says "ISSUE 32 May 2011", its contents page lists the Fleet Engagement Variant, Dry Dock: Black Ship Conversion, Battlefleet Limante part II and Contact!, and its articles match. The running heads on its pages say "Issue 30, December 2010", which looks like a leftover from the magazine's template. Two catalogue entries (Fleet Engagement Variant and Contact!) had cited Warp Rift 30 because of that running head. They now cite Warp Rift 32. The page numbers were already right (Fleet Engagement PDF pp.10-11, Contact! PDF p.20). The shelved item WR144 is resolved on this basis.

Fanatic Magazine 3 (`Fanatic Magazine 03 Doom of the Eldar.pdf`) holds the article "Craftworld Assault" at PDF pp.13-14. The catalogue had filed it under Fanatic Magazine 2, which is the first part of the Privateer article. The entry is corrected to Fanatic Magazine 3, and its id is now `fm03-craftworld-assault`. The content index already had this right.

Warp Rift 9, 10, 17 and 44 match their names (Warp Rift 9 and 10 print "Number Nine" and "Number Ten", Warp Rift 17 prints "Issue Seventeen", and Warp Rift 44 is dated June 2024). Warp Rift 1-8, 11-16, 18-31 and 33 print their own issue numbers on the cover.

The six BFG Magazine covers I rendered (4, 9, 11, 13, 14 and 15) read "Issue" with the matching number. The other issues print their numbers in text. Magazine 12 has two scans (`Battlefleet Gothic Magazine 12.pdf` and `Old Battlefleet Gothic Magazine 12.pdf`). Both say issue 12. I did not compare their text.

Every Fanatic Magazine and Fanatic Online file opens with the title its name gives. The Annual, Invasion, Imperium Tactica, Book of Nemesis, Starblade, Tournament Mission Pack, Advanced Scenarios, Project Distant Darkness (Main, Chapter I, Chapter II) and Planet Killer files match theirs. Tactica Voidis is one 317-page file with no text layer, checked earlier by its contents page.

**Split parts.** Only Warp Storm is split (`part 1 of 2` and `part 2 of 2`, 66 pages each). The text runs on across the boundary: part 1 ends in the Abaddon story, and part 2 opens in the middle of the Black Legion Terminators rule. The last page of part 2 is the publisher's back cover, listing "Hunter and Prey" and "Preview of Planet Killer", which matches the catalogue. Nothing is missing that I can see. This is a continuity check, not a page-by-page proof.

**Page references.** The title check covered 166 entries with a "PDF p." reference. After the corrections above, 28 still fail the strict test, and 3 (the Tactica Voidis entries) have no text layer. The table lists the 28. Some are likely OCR misreads or one-page offsets, and some are probably image-only pages. I checked a few by hand, and those results are noted here. The Tournament Mission Pack pages 9-11 have no text layer. I rendered them, and they hold A6 The Black Hole (p.9), B1 Sink the Bismark (p.10) and B2 Supply Run (p.11), which matches the catalogue. The rest of the table has not been read by eye.

**Source wording corrected.** The entries `wr-ork-twin-raids-1` and `wr-ork-twin-raids-2` said that the source names them "Ork Twin Raids One" and "Two". It does not. Warp Rift 29 calls them the first and second scenario of "The Spreading War pt.2, Fifth Entry", and prints no title. The names come from the Tactica Voidis contents page. The notes now say so. The titles stay, so the catalogue ids do not change.

**Index page counts.** The content index gives five Warp Rift files one page fewer than the file has: 20 (index 29, file 30), 22 (29, 30), 29 (27, 28), 30 (19, 20) and 32 (20, 21). In each case the extra final page has no text. It is probably a back cover, which the index left out. I have not checked the image of those pages.

**Shelved, for later.** Planetary Assault (Warp Rift 29): its pages hold "Third Scenario" and the "Black Star Express" heading, but the title "Planetary Assault" is not printed in the text I read. The name comes from the Tactica Voidis contents page. The Ork Twin Raids titles are shelved for the same reason. The BBGM question is shelved at the owner's request, since he says it is not important.

**Open page references.** These 28 need an eye check against the page image:

| Entry | Source | Cited PDF pages |
|---|---|---|
| inv-boarding-party | Battlefleet Gothic Invasion | 18-19 |
| inv-deadline | Battlefleet Gothic Invasion | 20-21 |
| ann-sm-scenarios | 2002 Annual | 74-75 |
| m01-raiders | BFG Magazine 1 | 30-31 |
| m01-pirates | BFG Magazine 1 | 32-33 |
| m01-corribra-3 | BFG Magazine 1 | 42 |
| m14-cerberus-3-hold-the-line | BFG Magazine 14 | 25-28 |
| m14-cerberus-4-apotheosis | BFG Magazine 14 | 29-33 |
| m18-elaysion-campaign | BFG Magazine 18 | 5 |
| m18-elaysion-battle-3-centris | BFG Magazine 18 | 10 |
| m19-evacuation-sylkell | BFG Magazine 19 | 14-15 |
| nem-ambush | Book of Nemesis | 58 |
| fo53-battle-over-kotol | Fanatic Online 53 | 1-5 |
| star-7-prophecy | Starblade | 28 |
| tp-a3-space-power | Tournament Mission Pack | 6 |
| tp-a6-black-hole | Tournament Mission Pack | 9 |
| tp-b1-sink-bismark | Tournament Mission Pack | 10 |
| tp-b2-supply-run | Tournament Mission Pack | 11 |
| wr-special-surprise-attack-limante | Warp Rift 23 | 13 |
| wr-pirate-hulks-scenario-2 | Warp Rift 28 | 19 |
| wr-planetary-assault-spreading-war | Warp Rift 29 | 21-22 |
| wr-ork-twin-raids-1 | Warp Rift 29 | 26-27 |
| wr-ork-twin-raids-2 | Warp Rift 29 | 27 |
| wr-solblade-let-them-burn | Warp Rift 40 | 16 |
| wr-solblade-kill-the-hive | Warp Rift 41 | 17 |
| wr-solblade-asteroids | Warp Rift 41 | 18 |
| wr-solblade-ahbtospars-folly | Warp Rift 42 | 10 |
| wr-fall-of-hyra | Warp Rift 45 | 40-41 |
