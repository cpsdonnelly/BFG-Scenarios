"""Cross-reference the Tactica Voidis contents page against the rest of the library.
Reads tactica_voidis_toc.json, writes catalogue/duplicates_tactica_voidis.md."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
toc = json.load(open(root / 'tools/dupcheck/tactica_voidis_toc.json'))
cat = {e['id']: e for e in json.load(open(root / 'catalogue/scenarios.json'))}

BK = 'In the booklet'
adv_ids = ['adv-road-to-hell','adv-unexpected-encounter','adv-brace-for-impact','adv-capture-station','adv-black-hole','adv-wrecks-o-plenty']
tp_ids = [k for k in cat if k.startswith('tp-')]
mag = {  # title -> (issue, catalogue id or None)
 'Treasure Fleet':('Mag 4','m04-treasure-fleet'),'Evacuation':('Mag 4','m04-evacuation'),'Cadian Line':('Mag 5','m05-cadian-line'),
 'Ahriman’s Arrival':('Mag 6','m06-ahriman'),'Rath’s Last Stand':('Mag 7','m07-rath-last-stand'),
 'Reconnaissance Run':('Mag 8','m08-antioc-1'),'Desperate Search':('Mag 8','m08-antioc-2'),'Critical Intercept':('Mag 8','m08-antioc-3'),
 'Carrier Clash':('Mag 8','m08-antioc-4'),'Execution Hour':('Mag 8','m08-execution-hour'),'The Siege':('Mag 9','m09-siege'),
 'The Defence of Macragge':('Mag 10','m10-macragge'),'The Battle of Numitor':('Mag 12',None),'The Battle of the Cold Passage':('Mag 13',None),
 'They Come Only to Murder':('Mag 13',None),'Into the Nebula':('Mag 13',None),'The Gauntlet':('Mag 14',BK),'Parol’s Bait':('Mag 14',BK),
 'Pelucidar':('Mag 14',BK),'Warp Space':('Mag 14',None),'Hold the Line':('Mag 14',None),'Apotheosis':('Mag 14',None),
 'The Crown Belt':('Mag 16',None),'Bairsten Prime':('Mag 16',None),'Laurentix':('Mag 16',None),'Belis Corona':('Mag 16',None),
 'Cruiser Crash at Hydrass':('Mag 19',None),'Evacuation of Sy’lkell':('Mag 19',None)}
nem = {e['title'].split(' (')[0]: k for k, e in cat.items() if k.startswith('nem-')}
star = [k for k in cat if k.startswith('star-')]
inv = {'The Chart':'inv-chart','Conquest':'inv-conquest','Breakthrough':'inv-breakthrough','Head of the Snake':'inv-head-snake',
       'Retrieval':'inv-retrieval','Defensive Ring':'inv-defensive-ring','Port Maw':'inv-port-maw'}
wr = {  # Warp Rift title -> where found (title located in the issue's text layer; catalogue pending)
 'Forcing the Mobeel Narrows':'WR 5','Siege of Fularis':'WR 5','Choir of a Thousand Voices':'WR 9','Assassination':'WR 10',
 'Eliarenath’s Gift':'WR 11','Space Wolf: Wolf Hunt':'WR 13','Space Wolf: Hunter Hunted':'WR 13','Who Goes There?':'WR 14',
 'Cat and Mouse':'WR 15','The Solar Collectors':'WR 15','Eldar Hunt: Asteroids':'WR 36','Eldar Hunt: The Haven':'WR 36',
 'Convoy Battle':'WR 19','Fall of Ar’cianr':'WR 20','Unknown Weapons':'WR 20','Fannon’s Patrol':'WR 21','Minor Engagement':'WR 22',
 'Surprise Attack (Limante)':'WR 23','Falling Down':'WR 24','Darkening Technology Raid':'WR 25','Looting the Hulk: Race for the Hulk':'WR 28',
 'Looting the Hulk: The Perimeter':'WR 28','Imperial Counter-Strike':'WR 28','Death and Glory!':'WR 28','Rear Guard Action':'WR 28',
 'Down the Slot':'WR 29','Wrecking Yard':'WR 29','Take the Stations!':'WR 29','Battles in the Warp':'WR 30','Engagement Variant':'WR 32',
 'Contact!':'WR 32','Hammer Needs Anvil':'WR 34','Diversions':'WR 34','Commerce Raiders':'WR 38','The Master Node':'WR 40','Let Them Burn!':'WR 40',
 'Kill the Hive':'WR 41','Asteroids?':'WR 41','Ahbtospar’s Folly':'WR 42','Do Not Falter!':'WR 42','The Trap':'WR 42','The Eisner Incident':'WR 43',
 'Engagement at Norduun':'WR 44','The Fall of Hydra':'WR 45','The Shattered Gate':'WR 47','Battle of Srinagar':'WR 48','Scavengers Assemble':'WR 50'}
wr_unlocated = {'Pirate Hulks','Ork Convoy Raid','Ork Station Raid','Ork Twin Raids One','Ork Twin Raids Two','Planetary Assault'}
new = {'Points of Interest','Star Fort Assault','Patrol War'}
pk = {'The Blockade','The Baiting Violator','The Eldar Enter the War','Escalation','The Liberation of Phillipa II','Space Hulk Convoy'}
fo = {'The Port Maw Blockade':'Fanatic Online 28pmb','The Fate of the Abhorrence':'Fanatic Online 34fota','Surprise at Lachlon II':'Fanatic Online 27salii',
      'Reunion at Daemon Run':'Fanatic Online 26radr','The Wolf Packs':'Fanatic Magazine 7 Privateer / Fanatic Online 04 (Scenario I)',
      'Tau Space, Tau Trade':'Fanatic Magazine 7 Privateer / Fanatic Online 04','Planet Fall':'Fanatic Online 69pf'}
ws = {'The Battle of Callavell':'Warp Storm','Convoy Variants':'Warp Storm and 2002 Annual (ann-convoy-variants)','Hunter, Prey':'Warp Storm','Torpedo Run':'Warp Storm'}

DISP = {'BFG ADVANCED SCENARIOS':'BFG Advanced Scenarios','BFG BBGM':'BFG BBGM','BFG MAGAZINE':'BFG Magazine','PROJECT DISTANT DARKNESS':'Project Distant Darkness','BATTLEFLEET GOTHIC':'Battlefleet Gothic (Blue Book)'}
rows, counts = [], {}
def add(t, status, where):
    rows.append((DISP.get(t['section'], t['section'].title()), t['page'], t['title'], status, where)); counts[status] = counts.get(status, 0) + 1
ai = ti = 0
for t in toc:
    s, n = t['section'], t['title']
    if not n: continue
    n = n.replace(' ...', '') + ('.' if n.startswith('Cruiser Clash Alt') else ''); t['title'] = n
    if s == 'ARMADA': add(t, 'In booklet', 'Armada scenario; see reference/scenario_checklist.md')
    elif s == 'BATTLEFLEET GOTHIC': add(t, 'In booklet', 'Booklet: Cruiser Clash - Alternatives' if n == 'Cruiser Clash Alt.' else 'Blue Book scenario in the booklet')
    elif s == 'BFG ADVANCED SCENARIOS':
        if ai < 6: add(t, 'Duplicate', f'BFG Advanced Scenarios: {adv_ids[ai]}'); ai += 1
        else: add(t, 'Duplicate', f'Tournament Mission Pack: {tp_ids[ti]}'); ti += 1
    elif s == 'BFG BBGM':
        if n in new: add(t, 'NEW', 'In no other file in the library (page checked by eye)')
        elif n in ('Defensive Ring','Retrieval'): add(t, 'Duplicate (text not compared)', f'Invasion: {inv[n]}')
        else: add(t, 'Likely booklet original (text not compared)', 'Blue Book scenario of the same name; the BBGM text may differ')
    elif s == 'BFG MAGAZINE':
        i, c = mag[n]
        add(t, 'In booklet' if c == BK else 'Duplicate (text not compared)', f'BFG Magazine {i[4:]}' + (f': {c}' if c and c != BK else '' if not c else ''))
    elif s == 'BOOK OF NEMESIS': add(t, 'Duplicate (text not compared)', f'Book of Nemesis: {nem[n]}')
    elif s == 'FANATIC ONLINE': add(t, 'Duplicate (text not compared)', fo[n])
    elif s == 'INVASION': add(t, 'Duplicate (text not compared)', f'Invasion: {inv[n]}')
    elif s == 'PLANET KILLER': add(t, 'Duplicate (title found in Planet Killer 1)', 'Planet Killer 1 (Fanatic Press); catalogue pending')
    elif s == 'PROJECT DISTANT DARKNESS': add(t, 'Duplicate (text not compared)', 'Project Distant Darkness (Main, Ch. I or Ch. II); catalogue pending')
    elif s == 'STARBLADE': add(t, 'Duplicate (text not compared)', 'Starblade' + (' (the poem is part of the same file)' if n == 'Starblade' else ''))
    elif s == 'WARP RIFT' and n in ('The Gauntlet','Parol’s Bait','Defence of Pelucidar'): add(t, 'In booklet', 'Mag 14 scenario, already in the booklet (listed again in the Warp Rift block)')
    elif s == 'WARP RIFT':
        if n in wr_unlocated: add(t, 'Probably duplicate (title not found in library text)', 'Most likely Warp Rift 28 or 29 (The Spreading War); verify against the page images')
        else: add(t, 'Duplicate (title found in issue; text not compared)', wr[n])
    elif s == 'WARP STORM': add(t, 'Duplicate (text not compared)', ws[n])

out = ['# Tactica Voidis: cross-reference against the rest of the library', '',
 'Source: `sources/Tactica_Voidis/Battlefleet Gothic - Tactica Voidis.pdf` (317 PDF pages; printed page = PDF page - 1).',
 'A compilation, "a living document" (change log: version 1.1 and 1.01, both dated 03.12.26), assembled from the files already in `sources/`. Only the contents pages (PDF 9-10) have a text layer; every other page is an image with no OCR yet. Scenarios are renumbered and reformatted into one layout (Forces, Battlezone, Set-up, First Turn, Special Rules, Game Length, Victory Conditions).',
 'Version 1.1 added the BFG BBGM section (scenarios 42-55, printed pages 70-91).', '',
 '"Text not compared" means the match is by title and, where stated, by finding the title in the original file. Wording may have been edited ("Minor edits to wording" in 1.01), so compare text before treating the Tactica Voidis copy as identical.', '',
 '## Summary', '', '| Status | Entries |', '|---|---|']
out += [f'| {k} | {v} |' for k, v in sorted(counts.items(), key=lambda x: -x[1])]
out += ['', f'{sum(counts.values())} listed scenarios in all. Three have no other source in the library. Six more (the Ork raid scenarios) could not be placed by title and need a look at Warp Rift 28 and 29.', '',
 '## Not found elsewhere', '',
 'Points of Interest (printed p.74, scenario 43, both fleets up to 750 points, Contact Markers and a 2D6 table), Star Fort Assault (p.83, scenario 50, Ramilies star fort, 1000 points) and Patrol War (p.91, scenario 55, main and reserve divisions). All three carry "SOURCE | BFG BBGM, AUTHOR | BBGM TEAM" and the Generic tab. The expansion of "BBGM" is not stated on the pages read; ask Ciarán.', '',
 '## Full list', '', '| Section | Printed page | Title | Status | Also in |', '|---|---|---|---|---|']
out += [f'| {a} | {b} | {c} | {d} | {e} |' for a, b, c, d, e in rows]
(root / 'catalogue/duplicates_tactica_voidis.md').write_text('\n'.join(out) + '\n')
print(counts)
