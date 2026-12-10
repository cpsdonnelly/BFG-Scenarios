import sys, re
# usage: locate.py file.txt "Title 1" "Title 2" ...  -> first PDF page (after p2) whose top text contains the title
t = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\f')
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
pages = [norm(' '.join(p.split())[:400]) for p in t]
full = [norm(p) for p in t]
for title in sys.argv[2:]:
    key = norm(title)[:22]
    hit = next((i + 1 for i, p in enumerate(pages) if i >= 3 and key in p), None)
    if hit is None:
        hit = next((f"{i + 1}?" for i, p in enumerate(full) if i >= 3 and key in p), '-')
    print(f"{hit}\t{title}")
