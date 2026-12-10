import sys, re
t = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\f')
for i, p in enumerate(t[:8], 1):
    m = re.search(r'(?i)issue \w+ ?-? ?contents|contents:?|in this issue', p)
    if m:
        s = ' '.join(p[m.start():].split())
        print(f"[contents p{i}] " + s[:1500])
        break
sc = []
for i, p in enumerate(t, 1):
    if re.search(r'(?i)\bbattle ?zone\b', p) or (re.search(r'(?i)victory conditions', p) and re.search(r'(?i)\bforces\b|set[- ]?up|deployment', p)):
        L = [l.strip() for l in p.splitlines() if l.strip()]
        sc.append(f"p{i}:" + ' // '.join(re.sub(r'\s{2,}', ' | ', l) for l in L[:2])[:100])
print("[scn] " + ' ;; '.join(sc))
