import sys,re
for fn in sys.argv[1:]:
    t=open(fn,encoding='utf-8',errors='replace').read().split('\f')
    out=[]
    for i,p in enumerate(t,1):
        s=' '.join(p.split())
        if not s: continue
        s=re.sub(r'This background image is by \S+','',s)
        scn='*' if (re.search(r'(?i)\bbattle ?zone\b',s) or (re.search(r'(?i)victory conditions',s) and re.search(r'(?i)\bforces\b|set[- ]?up|deployment',s))) else ''
        out.append(f"p{i}{scn}:{s[:70]}")
    print(f"## {fn} ({len(t)-1}p)\n"+'\n'.join(out))
